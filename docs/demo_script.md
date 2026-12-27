# Three-minute pitch and live demo

Audience: university Vice Chancellor / enterprise CTO. Practice once, then screen-record yourself presenting and the actual working app.

| Time | On-screen action | Suggested narration |
|---|---|---|
| 0:00–0:25 | Show browser dashboard and source PDF | "University information is often trapped in long curriculum documents. Students and faculty spend valuable time finding the correct answer. CampusLocal turns the official 214-page AICTE curriculum into a question-answering assistant that shows its source." |
| 0:25–0:50 | Open localhost; show the model with ollama list, then optionally disconnect Wi-Fi | "The entire system runs on this laptop. The small Qwen2.5 model has roughly 1.5 billion parameters. It receives only selected relevant passages, not the entire document. No paid API or cloud model is involved." |
| 0:50–1:15 | Ask E01; expand page evidence and open it | "For example, ask how many credits the CSE degree requires. The assistant gives the answer and source page. This makes it easier to verify, rather than accepting an unsupported response." |
| 1:15–1:45 | Ask H01 (compare assessment weightages) | "A more difficult question asks the difference between theory and practical assessment. The same retrieval and generation pipeline retrieves the supporting passage and attempts a concise comparison." |
| 1:45–2:05 | Ask N01, tuition fee | "If a question is outside the source, the assistant should say it cannot find the answer. That matters more than sounding confident. Here is the actual output." |
| 2:05–2:35 | Show actual comparison.csv and university_scoring.csv | "I evaluated 25 questions, including five unanswerable prompts, using two retrieval methods. On this device the measured accuracy was [actual], average time [actual], peak memory [actual], and hallucination rate [actual]. The best method was [actual reason]. I also scored 25 private universities using public research, teaching, outcomes and inclusion indicators." |
| 2:35–3:00 | Return to app | "For a university, keeping inference on-device means student or internal document data need not leave campus. It also allows operation after software setup without internet and avoids per-query cloud API fees. My proposed next step is a small faculty-approved pilot, with access controls and a human verification process, before scaling." |

Do not read placeholder metrics as numbers. Use the actual generated comparison and human review. Pre-run one query to warm the model before recording; actual answers may be imperfect. Show that honestly. If a live answer takes longer, record the full generation, then trim only the waiting interval without hiding failures. Do not claim total privacy in a production deployment; local inference reduces transfer but endpoint security and permissions still matter.

Recording: Windows Game Bar (Win+Alt+R), OBS, or your preferred screen recorder. Upload to Google Drive or an unlisted video link. Confirm playback while signed out. 
