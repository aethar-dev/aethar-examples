#!/bin/bash
# EInvoiceAPI — EU e-invoicing conversion and validation
KEY="${AETHAR_API_KEY:?Set AETHAR_API_KEY}"
BASE="https://einvoice.aethar.dev/api"

echo "=== Convert to XRechnung ==="
curl -s -X POST -H "X-API-Key: $KEY" -H "Content-Type: application/xml" --data @invoice.xml "$BASE/v1/convert?target_format=xrechnung"

echo "=== Validate invoice ==="
curl -s -X POST -H "X-API-Key: $KEY" -H "Content-Type: application/xml" --data @invoice.xml "$BASE/v1/validate" | python3 -m json.tool
