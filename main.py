import logging
import time
import csv
from src.ingestion import stream_candidates
from src.filters import UniversalFilterEngine
from src.scorer import ApexScoringEngine

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# AI Engineer Configuration
JOB_CONFIG = {
    "exclusion_list": ["TCS", "Infosys", "Wipro", "Accenture", "Cognizant", "Capgemini"],
    "mismatch_indicators": [
        "Marketing Manager", "Accountant", "Operations Manager", "Graphic Designer",
        "Civil Engineer", "HR Manager", "Sales Executive", "Content Writer"
    ],
    "mismatch_penalty_multiplier": 0.05,
    "core_competencies": [
        "Sentence-Transformers", "FAISS", "Pinecone", "Milvus", "Qdrant", "Python",
        "NLP", "PyTorch", "RAG", "LLM"
    ]
}

def main():
    # Initialize engines with the job configuration
    filter_engine = UniversalFilterEngine(JOB_CONFIG)
    scoring_engine = ApexScoringEngine(JOB_CONFIG)

    # Initialize list to store valid candidates
    valid_candidates = []

    # Process candidates in a streaming fashion
    start_time = time.time()
    record_count = 0
    last_reported = 0

    for candidate in stream_candidates('sample_candidates.json'):
        record_count += 1
        
        # Check if we need to report progress
        if record_count - last_reported >= 10000:
            elapsed_time = time.time() - start_time
            logging.info(f"Processed {record_count} records in {elapsed_time:.2f} seconds...")
            last_reported = record_count

        # Apply filters
        filter_result = filter_engine.filter_candidate(candidate)
        
        if filter_result.get("disqualified", False):
            continue  # Skip disqualified candidates
        
        # Apply penalties for mismatch indicators
        penalty = 1.0
        for indicator in JOB_CONFIG["mismatch_indicators"]:
            if indicator in candidate.get("job_title", "").lower():
                penalty *= (1 - JOB_CONFIG["mismatch_penalty_multiplier"])
                break
        
        # Score the candidate
        score = scoring_engine.score_candidate(candidate)
        final_score = score * penalty
        
        # Store valid candidate with reasoning
        valid_candidates.append({
            "candidate_id": candidate["candidate_id"],
            "score": final_score,
            "reasoning": filter_result.get("reasoning", "")
        })

    # Sort candidates by score (descending) and candidate_id (ascending)
    valid_candidates.sort(key=lambda x: (-x['score'], x['candidate_id']))

    # Export top 100 candidates to CSV
    output_file = "team_submission.csv"
    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["candidate_id", "rank", "score", "reasoning"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        for idx, candidate in enumerate(valid_candidates[:100]):
            writer.writerow({
                "candidate_id": candidate["candidate_id"],
                "rank": idx + 1,
                "score": candidate["score"],
                "reasoning": candidate["reasoning"]
            })

    # Final progress report
    total_time = time.time() - start_time
    logging.info(f"Processing complete. Total records processed: {record_count}")
    logging.info(f"Total time taken: {total_time:.2f} seconds")
    logging.info(f"Top 100 candidates exported to {output_file}")

if __name__ == "__main__":
    main()