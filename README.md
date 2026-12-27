# CampusLocal — On-device academic document assistant

**AI and Data Science Intern Assignment** | Arth Mahipal Patel | B.Tech AIML

CampusLocal answers questions about the official AICTE 2022 CSE model curriculum using a small language model running on the laptop. It cites PDF pages and exposes retrieved passages, with a clear abstention response when evidence is insufficient. The source PDF has 214 viewer pages (printed numbering differs).

## Quick start (Windows; Python 3.10+)

1. Install Python from https://www.python.org/downloads/ and select **Add Python to PATH**.
2. Install Ollama: https://ollama.com/download/windows. Open the application.
3. In PowerShell, run:

```powershell
ollama pull qwen2.5:1.5b
cd CampusLocal
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

A browser opens at http://127.0.0.1:8765. First indexing takes a few seconds. If you see "model missing", check `ollama list` and launch Ollama. No API keys, accounts or paid services are required. The roughly 986 MB first-time model download and Python installation require internet; after setup, disconnect Wi-Fi and the application still works. The ten-minute setup target depends on download speed.

On Linux/macOS, use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, and `.venv/bin/python app.py`. Start the Ollama service if needed. Only use the default local Ollama service; do not configure remote/cloud models.

**Try these questions:**
- How many total credits are proposed for the four-year CSE degree?
- Compare internal assessment and end semester exam weightages for theory and practical courses.
- Which elective options and practical lab are proposed for the Machine Learning Micro Specialization?
- What is the annual tuition fee in Indian rupees? (Unanswerable from this source.)

### Architecture

```mermaid
flowchart LR
    Q[Question] --> R[Local lexical retrieval]
    P[AICTE 214-page PDF] --> C[Page-aware chunks]
    C --> R
    R --> E[Top four evidence passages]
    E --> L[Qwen2.5 1.5B via Ollama localhost]
    Q --> L
    L --> V[Citation validation / abstention]
    V --> U[Answer + source passages]
```

- PDF parsing with pypdf; overlapping 230-word chunks preserving rows; cache invalidated by PDF SHA-256.
- Baseline: distinct question-term overlap. Candidate: BM25 relevance ranking, with IDF and document-length normalization.
- Both use identical PDF, chunks, top 4, prompt, temperature 0, seed 42, 4096 context, 180 maximum generated tokens and model.
- A constrained JSON answer contains the cited PDF page numbers. Citation IDs must exist in retrieved passages. The UI includes actual excerpts and clickable page references. A valid page number does not itself prove factual support; inspect the passage.
- Invalid or absent citations and missing context produce an explicit abstention. No chat history is saved by the application.
- Server binds only to 127.0.0.1. No paid API, cloud embeddings, remote frameworks or analytics.
- Qwen2.5 1.5B uses approximately 986 MB Q4_K_M weights and is released under Apache 2.0. Actual RAM is measured, not inferred from file size. Model information: https://ollama.com/library/qwen2.5:1.5b

## Part B — Evaluation (do this before submission)

Run the paired experiment **on your laptop** in a new PowerShell window, and avoid concurrent app requests or other heavy programs during the test:

```powershell
.\.venv\Scripts\python.exe evaluate.py
```

The runner executes 25 questions on each method (50 requests), alternating method order. It warms the model before measurement and saves each row immediately. A slow CPU may take several minutes or longer. Let it finish. Do not submit the reference bank as measured model output.

Outputs:
- `evaluation/questions.json`: 10 easy, 10 hard, 5 unanswerable, expected facts and source pages.
- `evaluation/question_bank.csv`: 25-row reference bank; expected answers, not AI outputs.
- `evaluation/results.csv`: 50 actual answers and their scores/latency/RSS, produced on execution.
- `evaluation/comparison.csv`: side-by-side before/after metrics (each method is a row).
- `evaluation/environment.json`: actual OS, CPU/RAM, model tag, and measurement protocol.
- `evaluation/worst_failures.md`: prioritized three observed failures with next fixes; inspect.
- `evaluation/retrieval_diagnostic.csv`: actual retrieval-only test generated during project preparation; not a model evaluation.

Open results.csv in Excel or LibreOffice. For each of the 50 rows, set `human_accuracy` to **1** for a fully correct, supported answer (or correct abstention on an unanswerable question), otherwise **0**. Set `human_hallucination` to **1** if any factual claim is unsupported/fabricated, otherwise **0** even if the assistant incorrectly abstains. Add review notes explaining major failures. Save as CSV UTF-8, then run:

```powershell
.\.venv\Scripts\python.exe evaluate.py --summarize
```

The keyword/page screen is an automatic **provisional** score (exact key groups and at least one gold page match); it may misjudge paraphrases or partially correct answers. Human scores are authoritative, and the comparison reports PENDING REVIEW until all 25 rows of a treatment are graded. Negative false-answer count / 5 is a narrower hallucination-risk proxy, not full hallucination rate. Export actual results to Excel/Google Sheets if requested by the form.

**Metrics:** accuracy = correct/25; hallucination rate = answers with unsupported claims/25; average end-to-end latency includes retrieval and model response but excludes indexing and warmup; memory is peak summed resident memory of benchmark Python and local Ollama processes sampled at 200 ms (not GPU-only VRAM). The maximum is also reported. The method with the strongest accuracy/hallucination tradeoff should be chosen after testing; faster or more sophisticated is not automatically better.

**Already verified during preparation:** 214 pages, 349 passages; unit tests passed against real PDF and mocked model responses. Retrieval-only gold-page match: 20/20 answerable questions for both methods; mean gold-page recall@4 89.2% for overlap, 81.7% for BM25. This does NOT establish generation accuracy. Baseline retrieval was better on this narrow reference set; keep it as a candidate if the end-to-end evaluation confirms that.

## Part C — University scoring

`data/university_scoring.csv` has 25 private/deemed universities, ranked with a transparent research-focused readiness score. `data/university_source.tsv` carries source inputs; `score_universities.py` regenerates the ranking. See [methodology and top five](docs/university_analysis.md).

## Part D — Pitch

See [three-minute demo script](docs/demo_script.md) and [one-page submission note](docs/submission_note.md). Record your own live demo (including actual results), upload it with public/link access, test the link in an incognito window, and update the note with actual time spent.

## Testing
```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe evaluate.py --retrieval-only
```

## Source
AICTE, Model Curriculum for UG Degree Course in Computer Science and Engineering (2022), official PDF: https://www.aicte.gov.in/sites/default/files/Updated-AICTE%20-%20UG%20CSE.pdf

The document is provided for reference and belongs to its publisher. The assistant is a prototype; policy interpretations need a human check. The evaluation is tied to this edition. Do not use it to make admissions decisions without checking current university policies.

## Submission checklist
- Push this folder (not .venv or model weights) to a public GitHub repository.
- Run full experiment, complete review and include actual result files.
- Include the university scoring CSV and methodology.
- Record/upload the three-minute demo; add its working public link.
- Fill the one-page note with your actual time, device results and source attribution.
