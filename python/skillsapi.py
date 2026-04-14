"""SkillsAPI examples — skills taxonomy and job market intelligence."""
import os, requests

API_KEY = os.environ["AETHAR_API_KEY"]
BASE = "https://skills.wageapi.com/api"
HEADERS = {"X-API-Key": API_KEY}

# Search skills
r = requests.get(f"{BASE}/v1/skills/search", params={"q": "python"}, headers=HEADERS)
print("Skills:", r.json())

# Search occupations
r = requests.get(f"{BASE}/v1/occupations", params={"q": "data scientist"}, headers=HEADERS)
print("Occupations:", r.json())
