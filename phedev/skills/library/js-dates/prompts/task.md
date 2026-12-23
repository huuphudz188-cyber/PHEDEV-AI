# Task Prompt — Js dates

Apply the **Js dates** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: parsing date-only strings as UTC unknowingly.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Store UTC instants.
2. Format at the edge.
3. Test DST boundaries.

## Done criteria
Tests in two time zones.
