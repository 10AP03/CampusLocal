# One-page submission note — CampusLocal

**Candidate:** Arth Mahipal Patel | B.Tech AIML, D. J. Sanghvi College of Engineering

**What I built:** A local, evidence-based academic QA assistant over the official 214-page AICTE CSE curriculum. Page-aware retrieval supplies relevant excerpts to Qwen2.5:1.5B running through Ollama. The interface shows source text, PDF page links, and a clear abstention if supporting evidence is missing.

**Tools used:** Python, pypdf, local Ollama/Qwen2.5 1.5B, BM25 and term overlap implemented in Python, psutil for memory, HTML/CSS/JavaScript for the local web interface, and publicly available NIRF Engineering 2025 data. ChatGPT assisted with code, research, question design, documentation and development testing; I am responsible for running, checking and explaining the submission.

**Time spent:** [Enter your own elapsed time for installation, reviewing/testing, evaluation, video recording, and submission. Do not invent time.]  
**Device and measured results:** [Copy actual completed values from evaluation/environment.json and comparison.csv, then identify the strongest method and three worst failures.]

**What I would build in week one:**  
- Day 1: Interview campus IT, academic and library staff; agree use cases and access/privacy boundaries.  
- Day 2: Ingest a consented syllabus, rulebook and circulars with version metadata; check OCR and multi-column tables.  
- Day 3: Improve retrieval using page-aware hybrid ranking/remediation of observed benchmark failures.  
- Day 4: Add a local user feedback loop, permission checks, and a representative evaluation set with independent grading.  
- Day 5: Demonstrate to department staff; report accuracy, latency, memory, failure rate and pilot acceptance criteria. 

I would treat the pilot as successful if supported answers meet an agreed benchmark, refusals are safe, and staff can validate citations. Local inference reduces external data transfers; it does not replace appropriate authentication, audit policies or endpoint security.

**Repository:** [Public GitHub link]  
**Three-minute demo:** [Public or unlisted link, tested while signed out]
