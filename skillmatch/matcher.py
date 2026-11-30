COMMON_SKILLS = [
    "python", "django", "flask", "sql", "postgresql", "mysql", "git", "javascript", "react", "html", "css", "docker", "aws", "linux",  "java", "typescript", "node", "kubernetes",
]

def calculate_match(job,my_skills):
    """Compare my skills with one job and return score, matched and missing skills."""
    # Join the title and description into one lowercase text
    # .get() gives "" instead of crashing if the field is missing

    text = (job.get("job_title", "") + " " + job.get("job_description", "")).lower()
    my_skills= [s.lower() for s in my_skills]

    wanted = []
    for skill in COMMON_SKILLS + my_skills:
        if skill in text and skill not in wanted:
            wanted.append(skill)
    
    
    

    matched = []
    missing = []

    for skill in wanted:
        if skill in my_skills:
            matched.append(skill)
        else:
            missing.append(skill)


    if len(wanted) == 0:
        score = 0
    else:
        score = round(len(matched) / len(wanted) * 100)

        return score, matched, missing
