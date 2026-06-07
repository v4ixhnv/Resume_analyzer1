import spacy
from typing import Dict, List, Set
import os

# Initialize spaCy and configure the EntityRuler singleton-style
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    # If it is not installed yet but our analyzer is imported, try an autonomous download
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

if "entity_ruler" not in nlp.pipe_names:
    # We add it before 'ner' so our ruler takes precedence over general named entities
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    skills_path = os.path.join(base_dir, "data", "skills.jsonl")
    
    if os.path.exists(skills_path):
        ruler.from_disk(skills_path)

def _extract_skills(text: str) -> Set[str]:
    """
    Performs named entity recognition on the given text and filters for 'SKILL' entities.
    """
    # Analyzing lowercase text can facilitate pattern matching robustness 
    # depending on how data/skills.jsonl was formulated.
    doc = nlp(text.lower())
    
    skills = set()
    for ent in doc.ents:
        if ent.label_ == "SKILL":
            skills.add(ent.text)
            
    return skills

def analyze_skills(resume_text: str, job_description: str) -> Dict[str, List[str]]:
    """
    Analyzes both the resume and the target job description to compute missing skills.
    
    Returns a dictionary structured as:
    {
      "resume_skills": [...],
      "job_description_skills": [...],
      "missing_skills": [...]
    }
    """
    resume_skills = _extract_skills(resume_text)
    job_skills = _extract_skills(job_description)
    
    missing_skills = job_skills - resume_skills
    
    return {
        "resume_skills": sorted(list(resume_skills)),
        "job_description_skills": sorted(list(job_skills)),
        "missing_skills": sorted(list(missing_skills))
    }
