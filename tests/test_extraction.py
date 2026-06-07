import pytest
from app.analyzer import analyze_skills
from app.extractor import extract_text_from_pdf

def test_analyze_skills_basic_match():
    # Setup our input
    resume_text = "I am a backend developer experienced in Python, FastAPI, and Docker."
    job_description = "Looking for a software engineer with Python, FastAPI, Docker, and Kubernetes skills."
    
    # Execute
    result = analyze_skills(resume_text, job_description)
    
    # Assert
    # Remember our system stores them in lowercase per the JSONL schema pattern extraction
    assert "python" in result["resume_skills"]
    assert "fastapi" in result["resume_skills"]
    assert "docker" in result["resume_skills"]
    assert "kubernetes" not in result["resume_skills"]
    
    # Gap analysis check
    assert "kubernetes" in result["missing_skills"]
    assert "python" not in result["missing_skills"]
    
def test_extract_invalid_pdf():
    # It should trace back to PyMuPDF failing to load corrupted or fake data.
    with pytest.raises(ValueError):
        extract_text_from_pdf(b"this is not a valid pdf sequence")
