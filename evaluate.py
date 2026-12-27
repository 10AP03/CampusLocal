"""Paired benchmark: the only treatment is retrieval ranking, overlap -> BM25."""
import argparse,csv,json,statistics,time,threading,platform,re,sys
from pathlib import Path
import psutil
from rag import Index, answer, model_status, request, MODEL, ABSTAIN, ROOT

DIR=ROOT/"evaluation"
QUESTIONS=json.loads((DIR/"questions.json").read_text(encoding="utf-8"))
FIELDS=["method","id","type","question","expected","expected_pages","answer","cited_pages","retrieved_pages","status","seconds","peak_rss_mb","keyword_page_score","negative_false_answer","human_accuracy","human_hallucination","review_notes","raw_model_output"]
def normalize(x): return re.sub(r"[^a-z0-9+]+"," ",str(x).lower()).strip()
def contains(a,k): return bool(re.search(r"(?<![a-z0-9])"+re.escape(normalize(k))+r"(?:s)?(?![a-z0-9])",normalize(a)))
def score(q,a):
    if q["type"]=="unanswerable": return int(a["answer"]==ABSTAIN)
    # A provisional screen, not a semantic factuality verdict.
    return int(a["answer"]!=ABSTAIN and all(any(contains(a["answer"],k) for k in group) for group in q["keys"])
               and bool(set(q["pages"])&set(a["pages"])))
def memory_mb():
    # Sum RSS of Python benchmark and local Ollama processes, OS-reported; excludes GPU-only VRAM.
    total=0
    for p in psutil.process_iter(["pid","name","memory_info"]):
        try:
            if p.pid==psutil.Process().pid or "ollama" in (p.info["name"] or "").lower():
                total += p.info["memory_info"].rss
        except (psutil.Error,TypeError,AttributeError): pass
    return total/(1024**2)

def measure(idx,q,method):
    stop=threading.Event()
    samples=[memory_mb()]
    def sample():
        while not stop.wait(.2): samples.append(memory_mb())
    t=threading.Thread(target=sample,daemon=True); t.start()
    try: a=answer(idx,q["question"],method)
    finally: stop.set(); t.join(); samples.append(memory_mb())
    return a,round(max(samples),1)

def summary(rows):
    table=[]
    for method in ["overlap","bm25"]:
        r=[x for x in rows if x["method"]==method]
        if not r: continue
        positives=[x for x in r if x["type"]!="unanswerable"]
        negatives=[x for x in r if x["type"]=="unanswerable"]
        def metric(key): 
            values=[float(x[key]) for x in r if str(x.get(key,"")) in ("0","1")]
            return round(100*sum(values)/len(values),1) if len(values)==len(r)==25 else "PENDING REVIEW"
        table.append({"method":method,"completed":len(r),"provisional_accuracy_pct":round(100*sum(int(x["keyword_page_score"]) for x in r)/len(r),1),
            "human_accuracy_pct":metric("human_accuracy"),"avg_seconds":round(statistics.mean(float(x["seconds"]) for x in r),3),
            "avg_peak_rss_mb":round(statistics.mean(float(x["peak_rss_mb"]) for x in r),1),
            "max_peak_rss_mb":max(float(x["peak_rss_mb"]) for x in r),
            "negative_false_answers":sum(int(x["negative_false_answer"]) for x in negatives),
            "negative_total":len(negatives),"human_hallucination_pct":metric("human_hallucination")})
    return table

def write_summary(rows, quiet=False):
    tab=summary(rows)
    if not tab: return
    with (DIR/"comparison.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(tab[0])); w.writeheader(); w.writerows(tab)
    if not quiet: print(json.dumps(tab,indent=2))
    # Rank observed failures only, not conjecture; reviewer should expand explanations.
    bad=[r for r in rows if str(r.get("human_accuracy"))=="0" or (str(r.get("human_accuracy",""))=="" and int(r["keyword_page_score"])==0)]
    bad.sort(key=lambda r:(-int(r["negative_false_answer"]), -int(r["method"]=="bm25"), -float(r["seconds"])))
    lines=["# Three worst distinct observed failures","", "Selection is provisional until human review. Priority: false answers to unanswerable questions, improved-method failures, slower failures.",""]
    seen=set()
    for x in bad:
        if x["id"] in seen: continue
        seen.add(x["id"])
        lines.extend([f"## {x['id']} · {x['method']}",f"- Question: {x['question']}",f"- Expected: {x['expected']}",f"- Actual: {x['answer']}",f"- Retrieved pages: {x['retrieved_pages']}; cited pages: {x['cited_pages']}",f"- Next fix: {'Strengthen evidence sufficiency / abstention checks and add negative examples.' if int(x['negative_false_answer']) else 'Inspect missing gold passage; improve table-aware retrieval or require structured extraction before generation.'}",""])
        if len(seen)==3: break
    if not seen: lines.append("No failures identified by current screening; manually review every answer before making this claim.")
    (DIR/"worst_failures.md").write_text("\n".join(lines),encoding="utf-8")

def main():
    p=argparse.ArgumentParser(); p.add_argument("--summarize",action="store_true");p.add_argument("--retrieval-only",action="store_true")
    args=p.parse_args()
    if args.summarize:
        with (DIR/"results.csv").open(encoding="utf-8-sig",newline="") as f: write_summary(list(csv.DictReader(f)))
        return
    idx=Index()
    if args.retrieval_only:
        with (DIR/"retrieval_diagnostic.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.writer(f);w.writerow(["method","id","expected_pages","retrieved_pages","gold_page_recall_at_4"])
            for method in ("overlap","bm25"):
                for q in QUESTIONS:
                    got={c["page"] for c in idx.search(q["question"],method)}
                    gold=set(q["pages"])
                    w.writerow([method,q["id"],sorted(gold),sorted(got),round(len(gold&got)/len(gold),3) if gold else "N/A"])
        print("Wrote retrieval-only diagnostic (not LLM accuracy).");return
    if not model_status(): raise SystemExit("Install the local model first: ollama pull "+MODEL)
    # Warmup excluded, same model/context/temperature/top-k for both methods.
    request("/api/chat",{"model":MODEL,"messages":[{"role":"user","content":"Reply OK."}],"stream":False,"options":{"num_ctx":4096,"num_predict":5,"temperature":0},"keep_alive":"15m"})
    metadata={"model":MODEL,"platform":platform.platform(),"cpu":platform.processor(),"logical_cores":psutil.cpu_count(),"physical_ram_gib":round(psutil.virtual_memory().total/1024**3,2),"pdf_pages":idx.pages,"passages":len(idx.chunks),"warmup":"excluded","time":"end-to-end request including retrieval","memory":"peak summed RSS (Python + Ollama processes), 200 ms sampling; excludes dedicated GPU VRAM","run_time":time.strftime("%Y-%m-%d %H:%M:%S")}
    (DIR/"environment.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    rows=[]
    path=DIR/"results.csv"
    if path.exists(): raise SystemExit("results.csv already exists. Rename it to preserve your earlier run before restarting.")
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader()
        # Alternate treatment order to reduce ordering/thermal bias.
        for i,q in enumerate(QUESTIONS):
            for method in (("overlap","bm25") if i%2==0 else ("bm25","overlap")):
                a,rss=measure(idx,q,method)
                row={"method":method,"id":q["id"],"type":q["type"],"question":q["question"],"expected":q["expected"],
                    "expected_pages":",".join(map(str,q["pages"])),"answer":a["answer"],"cited_pages":",".join(map(str,a["pages"])),
                    "retrieved_pages":",".join(map(str,[c["page"] for c in a["retrieved"]])),"status":a["status"],"seconds":a["seconds"],
                    "peak_rss_mb":rss,"keyword_page_score":score(q,a),"negative_false_answer":int(q["type"]=="unanswerable" and a["answer"]!=ABSTAIN),
                    "human_accuracy":"","human_hallucination":"","review_notes":"","raw_model_output":a.get("raw_model_output","")}
                rows.append(row);w.writerow(row);f.flush()
                print(f"{len(rows):02}/50 {q['id']} {method}: {a['seconds']}s | screen {row['keyword_page_score']}",flush=True)
                write_summary(rows,quiet=True)
    write_summary(rows)
    print("Review results.csv, enter 0/1 in human_accuracy and human_hallucination, save, then python evaluate.py --summarize")

if __name__=="__main__": main()
