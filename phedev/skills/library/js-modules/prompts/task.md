# Task Prompt — Js modules

Apply the **Js modules** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: require of an ESM-only package.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Check package type.
2. Use one module system.
3. Read the exports map.

## Done criteria
Run with the target Node version.
