"""EInvoiceAPI examples — EU e-invoicing conversion and validation."""
import os, requests

API_KEY = os.environ["AETHAR_API_KEY"]
BASE = "https://einvoice.aethar.dev/api"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/xml"}

# Convert UBL invoice to XRechnung
with open("invoice.xml", "r") as f:
    xml = f.read()

r = requests.post(f"{BASE}/v1/convert", params={"target_format": "xrechnung"}, data=xml, headers=HEADERS)
print("Converted:", r.text[:200])

# Validate invoice
r = requests.post(f"{BASE}/v1/validate", data=xml, headers=HEADERS)
print("Validation:", r.json())
