#!/bin/bash
# EurostatAPI — EU economic statistics
KEY="${AETHAR_API_KEY:?Set AETHAR_API_KEY}"
BASE="https://eurostat.wageapi.com/api"

echo "=== GDP (Germany, quarterly) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/gdp?country=DE&frequency=Q" | python3 -m json.tool

echo "=== Inflation (Germany, 24 months) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/inflation?country=DE&months=24" | python3 -m json.tool

echo "=== Unemployment (Poland) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/unemployment?country=PL" | python3 -m json.tool

echo "=== Population (France) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/population?country=FR" | python3 -m json.tool

echo "=== Trade balance (Germany) ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/trade/balance?country=DE" | python3 -m json.tool
