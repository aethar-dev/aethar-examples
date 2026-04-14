"""CostAPI examples — cost of living and price index data."""
import os, requests

API_KEY = os.environ["AETHAR_API_KEY"]
BASE = "https://col.wageapi.com/api"
HEADERS = {"X-API-Key": API_KEY}

# Get cost of living for a city
r = requests.get(f"{BASE}/v1/cost-of-living", params={"city": "Berlin"}, headers=HEADERS)
print("Cost of living:", r.json())

# Compare two cities
r = requests.get(f"{BASE}/v1/cost-of-living/compare", params={"cities": "Berlin,Warsaw"}, headers=HEADERS)
print("Comparison:", r.json())
