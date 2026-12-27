"""Transparent lead-prioritization rubric based on published NIRF scores."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SOURCE="https://www.nirfindia.org/Rankings/2025/EngineeringRanking.html"
weights={"TLR":.30,"RPC":.40,"GO":.20,"OI":.10}
def main():
    with (ROOT/"data/university_source.tsv").open(encoding="utf-8") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    assert len(rows)==25 and len({r["University"] for r in rows})==25
    for r in rows:
        r["AI_campus_fit_score"]=round(sum(float(r[k])*v for k,v in weights.items()),2)
        r["Source"]=SOURCE
    rows.sort(key=lambda r:(-r["AI_campus_fit_score"],int(r["NIRF_rank"])))
    for i,r in enumerate(rows,1): r["Fit_rank"]=i
    fields=["Fit_rank","University","City","State","Ownership","NIRF_rank","TLR","RPC","GO","OI","AI_campus_fit_score","Source"]
    with (ROOT/"data/university_scoring.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    for r in rows[:5]:print(r["Fit_rank"],r["University"],r["AI_campus_fit_score"],r["TLR"],r["RPC"],r["GO"],r["OI"])
if __name__=="__main__":main()
