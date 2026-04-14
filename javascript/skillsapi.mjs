// SkillsAPI — skills taxonomy and job market intelligence
const KEY = process.env.AETHAR_API_KEY;
const BASE = "https://skills.wageapi.com/api";
const h = { "X-API-Key": KEY };

const skills = await fetch(`${BASE}/v1/skills/search?q=python`, { headers: h }).then(r => r.json());
console.log("Skills:", skills);

const jobs = await fetch(`${BASE}/v1/occupations?q=data+scientist`, { headers: h }).then(r => r.json());
console.log("Occupations:", jobs);
