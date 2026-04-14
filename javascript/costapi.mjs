// CostAPI — cost of living and price index data
const KEY = process.env.AETHAR_API_KEY;
const BASE = "https://col.wageapi.com/api";
const h = { "X-API-Key": KEY };

const col = await fetch(`${BASE}/v1/cost-of-living?city=Berlin`, { headers: h }).then(r => r.json());
console.log("Cost of living:", col);

const compare = await fetch(`${BASE}/v1/cost-of-living/compare?cities=Berlin,Warsaw`, { headers: h }).then(r => r.json());
console.log("Compare:", compare);
