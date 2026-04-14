// EurostatAPI — EU economic statistics
const KEY = process.env.AETHAR_API_KEY;
const BASE = "https://eurostat.wageapi.com/api";
const h = { "X-API-Key": KEY };

const gdp = await fetch(`${BASE}/v1/gdp?country=DE&frequency=Q`, { headers: h }).then(r => r.json());
console.log("GDP:", gdp);

const inflation = await fetch(`${BASE}/v1/inflation?country=DE&months=24`, { headers: h }).then(r => r.json());
console.log("Inflation:", inflation);

const unemployment = await fetch(`${BASE}/v1/unemployment?country=PL`, { headers: h }).then(r => r.json());
console.log("Unemployment:", unemployment);

const population = await fetch(`${BASE}/v1/population?country=FR`, { headers: h }).then(r => r.json());
console.log("Population:", population);

const trade = await fetch(`${BASE}/v1/trade/balance?country=DE`, { headers: h }).then(r => r.json());
console.log("Trade:", trade);
