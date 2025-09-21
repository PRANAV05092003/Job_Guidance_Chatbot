from typing import List

# Stub implementation; replace with your ML logic

def analyze_job_role(job_role: str, experience_level: str) -> tuple[str, List[str], List[str]]:
    overview = (
        f"Analysis for {job_role.title()} ({experience_level}): The role requires a mix of domain knowledge, tooling, and soft skills."
    )
    key_skills = [
        "Python", "Data Analysis", "Machine Learning", "SQL", "System Design"
    ] if "data" in job_role.lower() else [
        "JavaScript", "React", "Node.js", "APIs", "Testing"
    ]
    resources = [
        "https://roadmap.sh/",
        "https://www.freecodecamp.org/",
        "https://www.kaggle.com/learn" if "data" in job_role.lower() else "https://react.dev/",
    ]
    return overview, key_skills, resources
