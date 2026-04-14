// EInvoiceAPI — EU e-invoicing conversion and validation
import { readFileSync } from "fs";
const KEY = process.env.AETHAR_API_KEY;
const BASE = "https://einvoice.aethar.dev/api";

const xml = readFileSync("invoice.xml", "utf-8");

const converted = await fetch(`${BASE}/v1/convert?target_format=xrechnung`, {
  method: "POST", headers: { "X-API-Key": KEY, "Content-Type": "application/xml" }, body: xml
}).then(r => r.text());
console.log("Converted:", converted.slice(0, 200));

const validated = await fetch(`${BASE}/v1/validate`, {
  method: "POST", headers: { "X-API-Key": KEY, "Content-Type": "application/xml" }, body: xml
}).then(r => r.json());
console.log("Validation:", validated);
