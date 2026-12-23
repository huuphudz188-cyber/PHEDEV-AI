# Task Prompt — Ts declaration files

Apply the **Ts declaration files** (TypeScript) skill to: {task}

## Required discipline
- Triage: Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.
- Primary pitfall to check first: declarations drifting from JS.
- Guardrail: Prefer unknown + runtime validation over any or unsafe type assertions.
- Tools to prefer: tsc,npm-test,npm-lint,npm-build

## Steps
1. Check for bundled types.
2. Augment minimally.
3. Publish types with the package.

## Done criteria
Compile a consumer sample.
