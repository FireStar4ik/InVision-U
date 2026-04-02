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
Evaluate the candidate strictly based on their raw data. Find non-obvious leadership and growth trajectory.

Achievements: {raw_data.achievements_count}
Extracurriculars: {raw_data.extracurricular_count}
Essay: "{raw_data.written_essay}"
Interview: "{raw_data.interview_transcript}"

Return ONLY valid JSON matching EXACTLY this structure:
{{
  "hybrid_score": {{
    "motivation": 8.0,
    "leadership": 8.5,
    "growth": 9.0,
    "initiative": 7.5,
    "communication": 8.0,
    "authenticity": 9.0,
    "total": 8.3
  }},
  "evidence": [
    {{
      "dimension": "Leadership",
      "excerpt": "I led the team",
      "reasoning": "Showed active mobilization"
    }}
  ],
  "flags": [],
  "shortlist_recommendation": "Shortlist"
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={ "type": "json_object" },
        messages=[
            {"role": "system", "content": "You are a JSON generating system. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return json.loads(response.choices[0].message.content)
