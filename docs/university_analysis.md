# AI-enabled campus prospect scoring

## Research approach

Public NIRF 2025 Engineering ranking component scores, which are normalized to 0–100, are the quantitative inputs. I selected 25 private/state-private or privately managed deemed-to-be universities appearing in the engineering ranking to represent technically relevant potential customers. This is a **screening shortlist**, not a claim that every private university was evaluated or that actual purchasing intent is known. The 2025 edition is held constant to keep comparisons reproducible.

| Feature | Weight | Why it matters |
|---|---:|---|
| Research and Professional Practice (RPC) | 40% | Research-intensive settings are likely to benefit from literature, policy and laboratory document retrieval; research capability is also a proxy for pilot champions. |
| Teaching, Learning and Resources (TLR) | 30% | Faculty, learning resources and engineering infrastructure indicate potential capacity for an on-campus pilot. |
| Graduation Outcomes (GO) | 20% | A proxy for student-facing value and institutional focus on learning outcomes; not a measurement of AI usage. |
| Outreach and Inclusivity (OI) | 10% | Supports the case for low-cost and accessible local AI across a diverse campus. |

Formula: **Fit = 0.40 × RPC + 0.30 × TLR + 0.20 × GO + 0.10 × OI**. Sort descending; tie-break by better NIRF engineering rank. Perception is not used because brand awareness is not a direct signal of implementation readiness. No invented budgets, infrastructure counts or purchase probabilities.

Source for all numeric inputs: [NIRF 2025 Engineering](https://www.nirfindia.org/Rankings/2025/EngineeringRanking.html). Source date: 2025 edition. Score inputs and generated ranked CSV are in data/.

## Why these five lead

| Fit rank | Institution | Score | Key rationale and verified public signal |
|---:|---|---:|---|
| 1 | SRM Institute of Science and Technology | 70.97 | Highest research score in the shortlist (68.93) plus resources 78.69. Its Computational Intelligence department and AI facilities appear in the 2025–26 engineering prospectus. |
| 2 | BITS Pilani | 69.43 | Strong resources (82.07) and best graduation outcomes among these top five (81.04); the AIM lab and a Centre for AI Research are relevant pilot partners. |
| 3 | VIT | 67.62 | Research 67.60 and outcomes 72.22; its SCOPE AI laboratory and AIML program can support a curriculum assistant pilot. |
| 4 | Amrita Vishwa Vidyapeetham | 64.89 | Resources 80.74 with research 51.78; its CISAI centre provides a relevant AI and cybersecurity research environment (the centre listed is at Amritapuri; do not assume it is at Coimbatore). |
| 5 | Siksha O Anusandhan | 64.56 | TLR 85.34 and inclusivity 73.26 make a strong teaching-focused prospect; its 2026 curriculum lists CSE AIML and Data Science. |

### Public institution evidence
- SRM: https://webstor.srmist.edu.in/web_assets/downloads/2025/engineering-and-technology-2025-26-prospectus.pdf#page=36
- BITS: https://www.bits-pilani.ac.in/artificial-intelligence-and-machine-learning-laboratory-aim/ and https://www.bits-pilani.ac.in/research/coe/
- VIT: https://vit.ac.in/scope/facilities/artificial-intelligence-lab and https://vit.ac.in/schools/school-of-computer-science-and-engineering-for-ug-courses
- Amrita: https://www.amrita.edu/center/cisai/
- SOA: https://www.soa.ac.in/btech-academic-curriculum-2026

## Outreach proposal

Start with a 30-minute technical discovery meeting with the Dean of Engineering, IT director, library or department head. Ask about document ownership, privacy restrictions, current search latency, device fleet and budget (unknown at this stage). Offer a pilot of one departmental curriculum and one public policy document on an existing laptop; compare evidence-backed answer accuracy, response time, successful abstention and student feedback. Expand only once content owner approval, access controls, and evaluation thresholds are in place.

The score is transparent but imperfect: NIRF measurements are broad proxies; they do not measure actual AI hardware availability, readiness for local LLMs, campus decision-maker interest or procurement timing. Top-five official AI signals substantiate outreach rationale but are not scored separately to avoid double-counting or inconsistent university website coverage. A production prospecting workflow should verify ownership and campus-specific readiness through official registries and discovery interviews.
