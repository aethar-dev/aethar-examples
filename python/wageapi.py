"""WageAPI examples — global salary and wage data."""
import os, requests

API_KEY = os.environ["AETHAR_API_KEY"]
BASE = "https://salary.wageapi.com/api"
HEADERS = {"X-API-Key": API_KEY}

# Get salary data for a job in a location
r = requests.get(f"{BASE}/v1/salary", params={"job_title": "software developer", "location": "Berlin"}, headers=HEADERS)
print("Salary:", r.json())

# Compare salaries across cities
r = requests.get(f"{BASE}/v1/salary/compare", params={"job_title": "software developer", "locations": "Berlin,Paris,Warsaw"}, headers=HEADERS)
print("Comparison:", r.json())

# Search jobs
r = requests.get(f"{BASE}/v1/jobs/search", params={"q": "data scientist"}, headers=HEADERS)
print("Jobs:", r.json())
