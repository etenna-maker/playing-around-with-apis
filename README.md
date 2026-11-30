# SkillMatch: Job Search & Skill Matcher

SkillMatch is a web app that helps job seekers find developer jobs and see how well their skills fit each one. The user enters a job title and a list of their skills, and the app searches live job listings through the JSearch API. Each job gets a match score based on how many of its required skills the user already has. The user can filter for remote or full-time jobs and set a minimum match score, and the app shows the skills that come up most often in jobs they don't match yet, so they know what to learn next. I built it because, as a student starting to look at internships, it's hard to tell which jobs are realistic for me and which skills I'm missing.

**Live site:** http://16.60.29.131
**Demo video:** [YouTube link]
**Repository:** https://github.com/etenna-maker/playing-around-with-apis

## How It Works

The app is built with Python and Flask. `api.py` sends the search request to the JSearch API (`https://jsearch.p.rapidapi.com/search-v2`) with the `requests` library and handles errors: if the API is too slow, if there's no internet connection, or if the free rate limit is reached (HTTP 429), the user sees a clear message instead of a crash. `matcher.py` compares the user's skills with each job's requirements and returns a score, the matched skills and the missing skills. `app.py` connects everything: it reads the form, calls the API, scores each job, keeps the ones above the minimum score, and sends the results to `templates/index.html`. If no jobs match, the page says so and suggests trying different words or removing filters. The API key is stored in a `.env` file that is listed in `.gitignore`, so it is never pushed to GitHub. The key is provided in the submission comment.

## API Credit

Job data comes from the **JSearch API** by OpenWeb Ninja, hosted on RapidAPI: https://rapidapi.com/letscrape-6bRBa3QguO5/api/jsearch. JSearch collects job listings from Google for Jobs and sources such as LinkedIn, Indeed and Glassdoor. The key is sent in the `X-RapidAPI-Key` and `X-RapidAPI-Host` request headers, and the free plan has a monthly request limit, which is why the app handles the 429 error. The app also uses the open-source libraries Flask, requests and python-dotenv.

## Running Locally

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

## Deployment

The app is deployed on my web-01 server (16.60.29.131). I connected over SSH with my school key, installed Python and the requirements in a virtual environment, added the `.env` file directly on the server, and ran the Flask app behind Nginx so it is reachable on port 80. My account was only ever assigned web-01; web-02 and lb-01 were never provisioned, which several classmates in my cohort also experienced. Because of that, I could not run a real load balancer for this project. I did set up and test the same architecture in the course's Docker lab