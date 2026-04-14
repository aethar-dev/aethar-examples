// WageAPI — global salary and wage data
const KEY = process.env.AETHAR_API_KEY;
const BASE = "https://salary.wageapi.com/api";
const h = { "X-API-Key": KEY };

const salary = await fetch(`${BASE}/v1/salary?job_title=software+developer&location=Berlin`, { headers: h }).then(r => r.json());
console.log("Salary:", salary);

const compare = await fetch(`${BASE}/v1/salary/compare?job_title=software+developer&locations=Berlin,Paris,Warsaw`, { headers: h }).then(r => r.json());
console.log("Compare:", compare);
