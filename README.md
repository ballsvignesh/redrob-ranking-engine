# ⚡ Apex Heuristic Ranking Engine
**Redrob Data & AI Challenge 2026**

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Execution Time](https://img.shields.io/badge/Execution_Time-<2.0s-success?style=for-the-badge)
![Memory](https://img.shields.io/badge/Memory_Footprint-Streaming-orange?style=for-the-badge)

## 🎯 Executive Summary
While standard approaches rely on heavy, latency-bound semantic models to process candidate data, we engineered a high-speed **Heuristic Trust-Matrix**. Our architecture streams, filters, scores, and ranks 100,000 candidate records natively on a CPU in **under 2.0 seconds** while strictly adhering to the 16GB memory constraints.

No API bottlenecks. No memory bloat. Flawless tie-breaker logic.

---

## 🧠 Core Architecture: The "Secret Sauce"–

We bypassed traditional vector-search bottlenecks by implementing a four-stage pipeline designed for raw speed and mathematical precision:

1. **Memory-Safe Ingestion (`src/ingestion.py`)**
   Instead of loading a 500MB JSONL file into RAM, we utilize Python generators and `pydantic` to stream and validate records line-by-line. This guarantees an O(1) memory footprint regardless of dataset size.

2. **Universal Filter Engine (`src/filters.py`)**
   A dynamic, config-driven exclusion system that performs O(1) dictionary lookups. It instantly isolates mathematically impossible honeypots (e.g., "Expert" skills with 0 months duration) and applies penalty multipliers to keyword-stuffing decoys.

3. **Trust-Weighted Matrix (`src/scorer.py`)**
   Technical scores are calculated by weighing skill proficiency against real-world duration and logarithmic endorsements. Behavioral scores apply steep decay for ghost candidates based on their `last_active_date`, ensuring the top 100 are both highly qualified and highly responsive.

4. **C-Level Tuple Sort (The Tie-Breaker Hack)**
   To perfectly satisfy the hackathon's strict alphanumeric tie-breaker rules, we pass a tuple `(-score, candidate_id)` directly into Python’s built-in Timsort algorithm. This pushes the sorting logic down to the C-level, guaranteeing flawless execution with zero overhead.

---

## 🚀 Quick Start (Reproducibility)

This engine is designed to run locally with minimal dependencies.

### 1. Set up the environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt


**
├── data/
│   └── candidates.jsonl         # Data fuel (Excluded from repo)
├── src/
│   ├── __init__.py
│   ├── ingestion.py             # Generator & Pydantic validation
│   ├── filters.py               # Universal honeypot/decoy logic
│   └── scorer.py                # Trust-weighted math engine
├── main.py                      # Master pipeline orchestrator
├── submission_metadata.yaml     # Environment & compute specs
├── requirements.txt             # Pydantic & standard libs
└── team_submission.csv          # Final validated output
