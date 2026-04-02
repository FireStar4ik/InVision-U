from typing import List, Optional
from backend.models.schema import Candidate, ReviewDecision, CandidateRawData
from backend.data.mock_database import MOCK_CANDIDATES
from backend.services.ai_service import evaluate_candidate_with_llm
import copy

# In-memory store
_DB = copy.deepcopy(MOCK_CANDIDATES)

def get_all_candidates() -> List[Candidate]:
    """Retrieve all candidates from the mocked database."""
    return [Candidate(**c) for c in _DB]

def get_candidate_by_id(candidate_id: str) -> Optional[Candidate]:
    """Retrieve a single candidate by ID."""
    for c in _DB:
        if c["id"] == candidate_id:
            return Candidate(**c)
    return None

def update_candidate_review(candidate_id: str, decision: ReviewDecision) -> Optional[Candidate]:
    """Update reviewer decision for a specific candidate."""
    for c in _DB:
        if c["id"] == candidate_id:
            c["reviewer_decision"] = decision.decision
            if decision.note:
                c["reviewer_note"] = decision.note
            return Candidate(**c)
    return None

def run_openai_evaluation(candidate_id: str) -> Optional[Candidate]:
    """Dynamically route the candidate raw data through OpenAI and update DB with live results."""
    for i, c in enumerate(_DB):
        if c["id"] == candidate_id:
            raw = CandidateRawData(**c["raw_data"])
            eval_result = evaluate_candidate_with_llm(raw)
            
            # Make a copy to test validation before mutating global DB
            updated_c = copy.deepcopy(c)
            hybrid = eval_result.get("hybrid_score")
            # Fallback if OpenAI unnested the JSON
            if not hybrid and "motivation" in eval_result:
                hybrid = eval_result
                
            updated_c["hybrid_score"] = hybrid if hybrid else c.get("hybrid_score")
            updated_c["evidence"] = eval_result.get("evidence", [])
            updated_c["flags"] = eval_result.get("flags", [])
            updated_c["shortlist_recommendation"] = eval_result.get("shortlist_recommendation", c.get("shortlist_recommendation"))
            
            # This triggers validation; if it fails, exception is thrown and _DB is safe
            final_c = Candidate(**updated_c)
            _DB[i] = updated_c
            return final_c
    return None

def calculate_cohort_percentiles():
    """
    In a real app, this would recalculate relative percentiles across the cohort.
    For MVP, we just use the fixed hybrid scores from the mock data.
    """
    pass
