#!/bin/bash
# SkillsAPI — skills taxonomy and job market intelligence
KEY="${AETHAR_API_KEY:?Set AETHAR_API_KEY}"
BASE="https://skills.wageapi.com/api"

echo "=== Search skills ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/skills/search?q=python" | python3 -m json.tool

echo "=== Search occupations ==="
curl -s -H "X-API-Key: $KEY" "$BASE/v1/occupations?q=data+scientist" | python3 -m json.tool
