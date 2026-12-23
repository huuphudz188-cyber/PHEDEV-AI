# Task Prompt — Js event loop

Apply the **Js event loop** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: microtask starvation.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Find synchronous hot paths.
2. Chunk or use workers.
3. Stream large data.

## Done criteria
Measure event loop delay.
