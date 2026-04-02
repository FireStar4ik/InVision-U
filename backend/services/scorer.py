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
    for c in _DB:
        if c["id"] == candidate_id:
            raw = CandidateRawData(**c["raw_data"])
            eval_result = evaluate_candidate_with_llm(raw)
            # Update the candidate in our in-memory DB with the new GPT-4o results
            c["hybrid_score"] = eval_result.get("hybrid_score", c.get("hybrid_score"))
            c["evidence"] = eval_result.get("evidence", c.get("evidence"))
            c["flags"] = eval_result.get("flags", c.get("flags"))
            c["shortlist_recommendation"] = eval_result.get("shortlist_recommendation", c.get("shortlist_recommendation"))
            return Candidate(**c)
    return None

def calculate_cohort_percentiles():
    """
    In a real app, this would recalculate relative percentiles across the cohort.
    For MVP, we just use the fixed hybrid scores from the mock data.
    """
    pass
