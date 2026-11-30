import os
import requests
import time
from dotenv import load_dotenv

load_dotenv()                               # To load the secret key from the .env file
API_KEY = os.getenv("RAPIDAPI_KEY")

URL = "https://jsearch.p.rapidapi.com/search-v2"
CACHE = {}           #The saved search results
CACHE_SECONDS = 600. # It will keep them for 10 miuntes

def search_jobs(job_title, remote=False, full_time=False):
    """ Ask the Jsearch API for jobs and return them as a list."""
    key = (job_title.lower(), remote, full_time)
    if key in CACHE:
        saved_time, saved_jobs= CACHE[key]
        if time.time() - saved_time <  CACHE_SECONDS:
            return saved_jobs

    if not API_KEY:
        raise Exception("API key is missing. Add RAPIDAPI_KEY to the .env file.")
    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host":"jsearch.p.rapidapi.com",
    }
    params = {
        "query":job_title,
        "num_pages":1,
    }
    # Filters the API supports (from the JSearch docs)
    if remote:
        params["work_from_home"] = "true"
    if full_time:
        params["emplyoment_types"] = "FULLTIME"

    # Error handling: the API can be slow, offline or can reject us
    try:
        response = requests.get(URL, headers=headers, params=params, timeout=30)
    except requests.exceptions.Timeout:
        raise Exception("The job service took too long to answer. Please try again.")
    except requests.exceptions.ConnectionError:
        raise Exception("Could not connect to the job service. Check the internet connection.")

    if response.status_code == 429:
        raise Exception("Too many searches: the free API limit was reached. Try again later.")
    if response.status_code in (401,403):
        raise Exception("The API key is wrong or not subscribed to JSearch.")
    if response.status_code != 200:
        raise Exception("The job service had a problem (error " + str(response.status_code) + ").")

    data = response.json()
    # .get() with defaults so a strange reply gives an empty list instead of a crash
    jobs = data.get("data",{}).get("jobs", [])
    CACHE[key] = (time.time(), jobs)
    return jobs

    
    
    

