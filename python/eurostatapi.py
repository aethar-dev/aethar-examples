"""EurostatAPI examples — EU economic statistics."""
import os, requests

API_KEY = os.environ["AETHAR_API_KEY"]
BASE = "https://eurostat.wageapi.com/api"
HEADERS = {"X-API-Key": API_KEY}

# GDP
r = requests.get(f"{BASE}/v1/gdp", params={"country": "DE", "frequency": "Q"}, headers=HEADERS)
print("GDP:", r.json())

# Inflation
r = requests.get(f"{BASE}/v1/inflation", params={"country": "DE", "months": 24}, headers=HEADERS)
print("Inflation:", r.json())

# Unemployment
r = requests.get(f"{BASE}/v1/unemployment", params={"country": "PL"}, headers=HEADERS)
print("Unemployment:", r.json())

# Population
r = requests.get(f"{BASE}/v1/population", params={"country": "FR"}, headers=HEADERS)
print("Population:", r.json())

# Trade balance
r = requests.get(f"{BASE}/v1/trade/balance", params={"country": "DE"}, headers=HEADERS)
print("Trade:", r.json())

# List all datasets
r = requests.get(f"{BASE}/v1/datasets", headers=HEADERS)
print("Datasets:", r.json())
