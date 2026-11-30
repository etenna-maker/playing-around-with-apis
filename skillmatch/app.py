from flask import Flask, render_template, request
from api import search_jobs
from matcher import calculate_match

app = Flask(__name__)

def get_score(result):
    return result["score"]

def get_date(result):
    return result["posted"]

@app.route("/")
def home():
    # 1. Read what the user typed in the form
    job_title = request.args.get("job_title", "").strip()
    skills = request.args.get("skills", "").strip()
    remote = request.args.get("remote") == "on"
    full_time = request.args.get("full_time") == "on"
    sort_by = request.args.get("sort", "match")
    try:
        min_score = int( request.args.get("min_score", 0))
    except ValueError:
        min_score = 0

    results = []
    error = None
    top_missing = None
    top_missing_count = 0

    #2. Only search if the user typed a job title
    if job_title:
        # Turn "python, sql, git" into ["python", "sql", "git"]
        my_skills = []
        for s in skills.split(","):
            if s.strip():
                my_skills.append(s.strip())

        if len(my_skills) == 0:
            error = "Please enter at least one skill."
        else:
            try:
                jobs = search_jobs(job_title, remote, full_time)

                #3. Score every job and keep the ones above the minimu
                for job in jobs:
                    score, matched,missing= calculate_match(job, my_skills)
                    if score >= min_score:
                        results.append({
                            "title": job.get("job_title", "No title"),
                            "company" : job.get("employer_name", "Unknown company"),
                            "location": job.get("job_location") or job.get("job_city") or "Location not given",
                            "job_type": job.get("job_employment_type",""),
                            "link": job.get("job_apply_link", "#"),
                            "posted": job.get("job_posted_at_datetime_utc") or "",
                            "score":score,
                            "matched":matched,
                            "missing":missing,
                        })

                #4. sort the results
                if sort_by == "newest":
                    results.sort(key=get_date, reverse=True)
                else:
                    results.sort(key=get_score, reverse=True)

            
                #5 Skill gap: which missing skill appears in the most jobs?
                missing_count = {}
                for r in results:
                    for s in r["missing"]:
                        missing_count[s] = missing_count.get(s,0) + 1

                if missing_count:
                    top_missing = max(missing_count, key=missing_count.get)
                    top_missing_count = missing_count[top_missing]

                if len(results) ==0:
                    error= "No jobs found. Try different words, or remove some filters."

            except Exception as e:
                error = str(e) # show the friendly message from api.py

    return render_template(
        "index.html",
        job_title=job_title, skills=skills, remote=remote, full_time=full_time,
        sort_by=sort_by, min_score=min_score, results=results, error=error, 
        top_missing=top_missing, top_missing_count=top_missing_count,
    )
if __name__ =="__main__":
    app.run(debug=True, port=5001)