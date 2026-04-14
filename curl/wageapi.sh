#!/bin/bash
# WageAPI — global salary and wage data
KEY="${AETHAR_API_KEY:?Set AETHAR_API_KEY}"
BASE="https://salary.wageapi.com/api"

echo "=== Salary data ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/salary?job_title=software+developer&location=Berlin" | python3 -m json.tool

echo "=== Compare cities ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/salary/compare?job_title=software+developer&locations=Berlin,Paris,Warsaw" | python3 -m json.tool
