# Task Prompt — Js dom security

Apply the **Js dom security** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: trusting URL fragments.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Use textContent by default.
2. Escape before templating.
3. Set a CSP.

## Done criteria
Inject markup strings.
