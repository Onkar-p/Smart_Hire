
import sys
import os

# Add SmartHire root directory to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from services.resume_parser import extract_resume_text
from services.skill_extractor import extract_skills

# Resume file path
resume_path = r"E:\SmartHire\uploads\resumes\onkar.pdf"

# Extract resume text
resume_text = extract_resume_text(resume_path)

# Extract skills
skills = extract_skills(resume_text)

print("\nExtracted Skills:")
print(skills)

print("\nTotal Skills:", len(skills))
