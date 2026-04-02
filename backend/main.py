from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import candidates
import uvicorn

app = FastAPI(
    title="LeaderLens / inVision U AI Target API",
    description="API for the Intelligent Candidate Selection Support System MVP",
    version="1.0.0"
)

# Allow CORS for frontend app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For hackathon MVP
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(candidates.router)

@app.get("/")
def read_root():
    return {"message": "LeaderLens Backend API is running."}

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
