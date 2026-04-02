from fastapi import APIRouter, HTTPException
from typing import List
from backend.models.schema import Candidate, CandidateListResponse, ReviewDecision
from backend.services import scorer

router = APIRouter(prefix="/api/candidates", tags=["candidates"])

@router.get("/", response_model=CandidateListResponse)
async def list_candidates():
    """Get the full cohort of screened candidates."""
    candidates = scorer.get_all_candidates()
    return {"candidates": candidates}

@router.get("/{candidate_id}", response_model=Candidate)
async def get_candidate(candidate_id: str):
    """Get a specific candidate's intelligence card."""
    candidate = scorer.get_candidate_by_id(candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate

@router.post("/{candidate_id}/review", response_model=Candidate)
async def review_candidate(candidate_id: str, decision: ReviewDecision):
    """Submit a manual review decision for a candidate."""
    candidate = scorer.update_candidate_review(candidate_id, decision)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate

@router.post("/{candidate_id}/evaluate", response_model=Candidate)
async def evaluate_candidate(candidate_id: str):
    """Live trigger to score candidate with OpenAI."""
    try:
        candidate = scorer.run_openai_evaluation(candidate_id)
        if not candidate:
            raise HTTPException(status_code=404, detail="Candidate not found")
        return candidate
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
