from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from typing import List

# These modules will be implemented next
try:
    from app.extractor import extract_text_from_pdf
    from app.analyzer import analyze_skills
except ImportError:
    # Safeboot for when other files logic is not yet written
    def extract_text_from_pdf(content: bytes) -> str:
        return "Dummy resume text."
        
    def analyze_skills(resume_text: str, job_description: str) -> dict:
        return {
            "resume_skills": ["Python"],
            "job_description_skills": ["Python", "FastAPI"],
            "missing_skills": ["FastAPI"]
        }

app = FastAPI(title="Resume Skill Extractor API", version="1.0.0")

class GapAnalysisResponse(BaseModel):
    resume_skills: List[str]
    job_description_skills: List[str]
    missing_skills: List[str]

@app.post("/analyze", response_model=GapAnalysisResponse)
async def analyze_resume(
    file: UploadFile = File(..., description="PDF Resume to analyze"),
    job_description: str = Form(..., description="The target job description text")
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    # Read the PDF content
    content = await file.read()
    
    try:
        # Extract the raw text from the PDF byte stream
        resume_text = extract_text_from_pdf(content)
        
        # Analyze the extracted text against the job description
        analysis_result = analyze_skills(resume_text, job_description)
        
        return analysis_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}
