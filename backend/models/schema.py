from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class CandidateRawData(BaseModel):
    achievements_count: int
    extracurricular_count: int
    written_essay: str
    interview_transcript: str

class BaselineScore(BaseModel):
    motivation: float
    leadership: float
    growth: float
    communication: float
    total: float

class HybridScore(BaseModel):
    motivation: float
    leadership: float
    growth: float
    initiative: float
    communication: float
    authenticity: float
    total: float

class EvidenceSnippet(BaseModel):
    dimension: str
    excerpt: str
    reasoning: str

class RiskFlag(BaseModel):
    type: str  # e.g., "inconsistent_profile", "generic_essay"
    description: str

class Candidate(BaseModel):
    id: str
    name: str
    region: str
    application_date: str
    raw_data: CandidateRawData
    baseline_score: Optional[BaselineScore] = None
    hybrid_score: Optional[HybridScore] = None
    evidence: List[EvidenceSnippet] = []
    flags: List[RiskFlag] = []
    shortlist_recommendation: Optional[str] = None # 'Shortlist', 'Manual Review', 'Reject'
    reviewer_decision: Optional[str] = None
    reviewer_note: Optional[str] = None

class CandidateListResponse(BaseModel):
    candidates: List[Candidate]

class ReviewDecision(BaseModel):
    decision: str  # 'Approve', 'Hold', 'Reject'
    note: Optional[str] = None
