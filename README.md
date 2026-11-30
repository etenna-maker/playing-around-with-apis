# SkillMatch Jobs

SkillMatch is a web app that helps job seekers find developer jobs and see how well their skills fit with the lisiing. The user enters a job title and a list of their skills, Then, the app searches live job listings through the JSearch API. Each job gets a match score based on how many of its required skills with what the user has. The user can filter for remote or full-time jobs and set a minimum match score and the app shows the skills that come up most often in jobs they don't match yet, so they know what to learn next. I built it as I  am student starting to look at internships and  it's hard to tell which jobs are realistic for me and which skills I'm missing to be able to get the oppurtunity.

*Live site:* http://16.60.29.131
*Demo video:* (https://youtu.be/sn_KtAdeLV4)
*Repository:* https://github.com/etenna-maker/playing-around-with-apis

# How It Works

The app is built with Python and Flask. api.py sends the search request to the JSearch API (https://jsearch.p.rapidapi.com/search-v2) with the requests library and handles errors: if the API is too slow, if there's no internet connection, or if the free rate limit is reached (HTTP 429), the user will get a message instead of a crash. matcher.py compares the user's skills with each job's requirements and will return a score, the matched skills and the missing skills. app.py connects everything it reads the form, calls the API, scores each job, keeps the ones above the minimum score, and will sends the results to templates/index.html. If no jobs match, the page says so and suggests trying different words or removing filters. The API key is stored in a .envfile that is listed in .gitignore, so it is never pushed to GitHub. The key is provided in the submission comment.

# API Credit

Job data comes from the *JSearch API* by OpenWeb Ninja, hosted on RapidAPI: https://rapidapi.com/letscrape-6bRBa3QguO5/api/jsearch. JSearch collects job listings from Google for Jobs and sources such as LinkedIn, Indeed and Glassdoor. The key is sent in the X-RapidAPI-Key and X-RapidAPI-Host request headers, and the free plan has a monthly request limit, which is why the app handles the 429 error. The app also uses the open-source libraries Flask, requests and python-dotenv.

# Running Locally

```bash
git clone https://github.com/etenna-maker/playing-around-with-apis.git
cd playing-around-with-apis/skillmatch
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "RAPIDAPI_KEY=your_api_key_here" > .env
python3 app.py
```

Then open http://127.0.0.1:5000 in your browser. You can get a free key by subscribing to JSearch on RapidAPI.

# Deployment

The app is deployed on my web-01 server (16.60.29.131). I connected over SSH with my school key, installed Python and the requirements in a virtual environment, added the .env file directly on the server, and ran the Flask app behind Nginx so it is able to reach on  port 80. I used web-01 only as i failed to request web-02 and lb-01 on time which i take full responsibliy. Because of that, I could not run a real load balancer for this project. I did set up and test the same architecture in the course's Docker lab

# Bonus: Caching

Results are saved in memory for 10 minutes. Repeating the same search will lead to to return instanly instead of calling the API again, which is faster and saves request on the free plan.

# API Credit
[JSearch by OpenWeb Ninja on RapidAPI](https://rapidapi.com/letscrunch/api/jsearch).
The API key is kept in `.env`, which is listed in `.gitignore`.

# Challenges
The API moved to /search-v2`and the jobs were nested in data["data"]["jobs"]
The server has an older Python (3.8), so I installed packages without fixed versions
 nano wasn't on the server, so I created config files with echo
-My first match score only checked my own skills, so "missing" was wrong.
  I fixed it by checking a list of common skills the job asks for.
-Limitation: simple text matching, so "java" also matches "javascript"

# AI use
I used Claude as a tutor for explanations and debugging. It explained the concepts helped me debug and gave me sompart of for match.py which i typed by hand rather than copy pasting. I know it wasn't allowed in the rubric but was confused for some part which i take full respoinsibily incase of deduction and can explain the code.

# CodeVibe Issues

-Old version installed: My VS Code had an older version of the extension (named "CodePause"). I uninstalled it and installed v0.1.20 from the GitHub releases page. After installing, the commands didn't appear until I fully quit and restarted VS Code.
-Assignment name:The brief's CodeVibe instructions said to enter "Summative - Building Responsive UI", which seems to be from another course. I entered it exactly as written.
-Idle-time policy violation:*I created the assignment the night before I started coding, so CodeVibe logged "No tracking activity for 45548 seconds" (about 12.6 hours of sleep before I began).
-Sudden jump in AI authorship: The dashboard showed 0% AI and 100/100 ownership most of the day, then around 23:50 jumped to 99.3% AI and 0/100 ownership ("1 file needs review"). The CodeVibe Errors and Output logs were empty.
-ENOENT error: The developer console (Cmd + Option + I) showed [CodePause:ai] Failed to save persisted baselines – ENOENT: no such file or directory, open '.../playing-around-with-apis/.vscode/codepause-baselines.json'. ENOENT means "file or folder not found": the .vscode folder didn't exist, so CodeVibe couldn't save its tracking record. Creating it (mkdir -p .vscode) fixed the saving going forward, but the earlier score didn't change.
-Dashboard refresh loop:** The console also showed repeated [DashboardProvider] Possible infinite refresh loop detected` errors.
-End date: I set the end date to Nov 29, the deadline at the time. The submission was later moved because Canvas was locked for our cohort, so some work happened after the recorded end date.
-After exporting the AI% may rise beacause Codevibe counts its own report file as new code

