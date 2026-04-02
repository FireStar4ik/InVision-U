import os
import json
from openai import OpenAI
from backend.models.schema import CandidateRawData
from dotenv import load_dotenv

load_dotenv()

def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    return OpenAI(api_key=api_key)

def evaluate_candidate_with_llm(raw_data: CandidateRawData) -> dict:
    client = get_openai_client()
    if not client:
        raise ValueError("OPENAI_API_KEY is not set in .env file.")
        
    prompt = f"""
You are an expert admissions committee assistant for inVision U. 
Evaluate the following candidate based on their raw data. Our goal is to find non-obvious leadership potential and growth trajectory, and flag highly generic or AI-generated 'polished' essays.

Achievements: {raw_data.achievements_count}
Extracurriculars: {raw_data.extracurricular_count}
Essay: "{raw_data.written_essay}"
Interview: "{raw_data.interview_transcript}"

Return ONLY a JSON Object matching this exact structure:
{{
    "hybrid_score": {{
        "motivation": float (0-10),
        "leadership": float (0-10),
        "growth": float (0-10),
        "initiative": float (0-10),
        "communication": float (0-10),
        "authenticity": float (0-10),
        "total": float (0-10, average of above)
    }},
    "evidence": [
        {{
            "dimension": "string",
            "excerpt": "exact quote from text",
            "reasoning": "string"
        }}
    ],
    "flags": [
        {{
            "type": "string",
            "description": "string"
        }}
    ],
    "shortlist_recommendation": "Shortlist" | "Manual Review" | "Reject"
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o",
        response_format={ "type": "json_object" },
        messages=[
            {"role": "system", "content": "You are an analytical JSON generating assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return json.loads(response.choices[0].message.content)
