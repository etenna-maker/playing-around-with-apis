def calculate_match(job,my_skills):
    """Compare my skills with one job and return score, matched and missing skills."""
    # Join the title and description into one lowercase text
    # .get() gives "" instead of crashing if the field is missing
    text = (job.get("job_title", "") + " " + job.get("job_description", "")).lower()

    matched = []
    missing = []

    for skill in my_skills:
        if skill.lower() in text:
            matched.append(skill)
        else:
            missing.append(skill)


    if len(my_skills) == 0:
        score = 0
    else:
        score = round(len(matched) / len(my_skills) * 100)

        return score, matched, missing
