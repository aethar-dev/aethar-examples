#!/bin/bash
# CostAPI — cost of living and price index data
KEY="${AETHAR_API_KEY:?Set AETHAR_API_KEY}"
BASE="https://col.wageapi.com/api"

echo "=== Cost of living ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/cost-of-living?city=Berlin" | python3 -m json.tool

echo "=== Compare cities ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/cost-of-living/compare?cities=Berlin,Warsaw" | python3 -m json.tool
