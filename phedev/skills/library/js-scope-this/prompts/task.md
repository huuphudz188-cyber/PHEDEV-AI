# Task Prompt — Js scope this

Apply the **Js scope this** (JavaScript) skill to: {task}

## Required discipline
- Triage: Check package.json type/scripts, module imports, async rejection paths, and DOM sinks.
- Primary pitfall to check first: stale closures in handlers.
- Guardrail: Use textContent instead of innerHTML for untrusted data; always await or catch promises.
- Tools to prefer: npm-test,npm-lint,npm-build

## Steps
1. Use arrows for callbacks.
2. Bind methods passed around.
3. Prefer const.

## Done criteria
Test the callback detached.
