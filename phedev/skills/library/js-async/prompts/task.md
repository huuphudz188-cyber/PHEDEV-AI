# Task Prompt — Js async

Apply the **Js async** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: forEach with async callbacks.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Await or return every promise.
2. Use allSettled where partial failure is fine.
3. Add abort signals.

## Done criteria
Rejection test.
