from typing import List, Dict, Any

MOCK_CANDIDATES: List[Dict[str, Any]] = [
    {
        "id": "c_001",
        "name": "Alex K.",
        "region": "Almaty",
        "application_date": "2026-03-10",
        "raw_data": {
            "achievements_count": 8,
            "extracurricular_count": 5,
            "written_essay": "I have always been a leader. I won the national math olympiad and attended many prestigious summer camps. My goal is to change the world through innovation and become a successful entrepreneur.",
            "interview_transcript": "Interviewer: Tell us about a time you failed.\nAlex: I haven't really failed majorly. Sometimes I get B's, but I always study hard and turn them into A's."
        },
        # Type: Polished but shallow
        "baseline_score": {
            "motivation": 8.0,
            "leadership": 9.0,
            "growth": 7.0,
            "communication": 9.0,
            "total": 8.25
        },
        "hybrid_score": {
            "motivation": 4.0,   # Generic, superficial
            "leadership": 5.0,   # Title-based, no real evidence of impact on others
            "growth": 3.0,       # No adversity or self-improvement shown
            "initiative": 4.0,   # Followed existing paths
            "communication": 8.0,# Well written
            "authenticity": 3.0, # Sounds like ChatGPT or deeply generic
            "total": 4.5
        },
        "evidence": [
            {
                "dimension": "Authenticity",
                "excerpt": "My goal is to change the world through innovation...",
                "reasoning": "Language is overly generic and lacks personal reflection."
            },
            {
                "dimension": "Growth",
                "excerpt": "I haven't really failed majorly.",
                "reasoning": "Lack of self-awareness or willingness to discuss personal growth from adversity."
            }
        ],
        "flags": [
            {"type": "generic_essay", "description": "High likelihood of generated or heavily templated content."},
            {"type": "shallow_leadership", "description": "Lists achievements but no evidence of organizing or uplifting others."}
        ],
        "shortlist_recommendation": "Manual Review",
        "reviewer_decision": None,
        "reviewer_note": None
    },
    {
        "id": "c_002",
        "name": "Dana S.",
        "region": "Shymkent",
        "application_date": "2026-03-15",
        "raw_data": {
            "achievements_count": 1,
            "extracurricular_count": 1,
            "written_essay": "i started a free coding club in my school because there were no computer science classes. we didn't have computers so we practiced on paper first. Now 15 students can build basic websites. I want to learn more to bring tech to my whole town.",
            "interview_transcript": "Interviewer: What was your biggest challenge?\nDana: Convincing the principal to let us stay after school. I had to create a petition and show him a curriculum I found online."
        },
        # Type: Rough but high-potential
        "baseline_score": {
            "motivation": 5.0,
            "leadership": 3.0,
            "growth": 4.0,
            "communication": 4.0, # Grammatical issues, simple structure
            "total": 4.0
        },
        "hybrid_score": {
            "motivation": 9.0,   # Very clear, practical, impact-driven
            "leadership": 9.5,   # Created something from nothing, negotiated with authority
            "growth": 8.5,       # Overcame significant resource constraints
            "initiative": 10.0,  # "started a free coding club... practiced on paper"
            "communication": 5.0,# Rough execution, but clear message
            "authenticity": 9.0, # Very consistent narrative
            "total": 8.5
        },
        "evidence": [
            {
                "dimension": "Initiative",
                "excerpt": "started a free coding club... practiced on paper first",
                "reasoning": "Demonstrates exceptional resourcefulness and proactive problem-solving without waiting for adult instruction."
            },
            {
                "dimension": "Leadership",
                "excerpt": "Convincing the principal to let us stay after school. I had to create a petition...",
                "reasoning": "Showed active mobilization of others and negotiation skills to achieve a community goal."
            }
        ],
        "flags": [],
        "shortlist_recommendation": "Shortlist",
        "reviewer_decision": None,
        "reviewer_note": None
    },
    {
        "id": "c_003",
        "name": "Erzhan B.",
        "region": "Astana",
        "application_date": "2026-03-20",
        "raw_data": {
            "achievements_count": 5,
            "extracurricular_count": 4,
            "written_essay": "Through organizing the city-wide eco-festival, I learned that true leadership isn't about giving orders, but facilitating collaboration between different stakeholders. We managed to recycle 2 tons of waste, but more importantly, established a permanent recycling habit in 3 local schools.",
            "interview_transcript": "Interviewer: How did you handle conflicts in your team?\nErzhan: Two volunteers disagreed on the schedule. I sat them down, listened to both constraints, and we negotiated a rotating shift model that kept everyone engaged."
        },
        # Type: Strong across all
        "baseline_score": {
            "motivation": 9.0,
            "leadership": 9.0,
            "growth": 8.0,
            "communication": 9.0,
            "total": 8.75
        },
        "hybrid_score": {
            "motivation": 9.0,
            "leadership": 9.5,
            "growth": 9.0,
            "initiative": 8.5,
            "communication": 9.5,
            "authenticity": 9.0,
            "total": 9.1
        },
        "evidence": [
            {
                "dimension": "Leadership",
                "excerpt": "facilitating collaboration between different stakeholders... negotiated a rotating shift model",
                "reasoning": "Shows mature conflict resolution and a collaborative approach to leadership."
            },
            {
                "dimension": "Growth",
                "excerpt": "learned that true leadership isn't about giving orders",
                "reasoning": "Demonstrates self-reflection and evolving understanding of complex concepts."
            }
        ],
        "flags": [],
        "shortlist_recommendation": "Shortlist",
        "reviewer_decision": None,
        "reviewer_note": None
    }
]

def get_db():
    return MOCK_CANDIDATES
