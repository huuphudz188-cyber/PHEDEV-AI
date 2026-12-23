# Task Prompt — Ts strict types

Apply the **Ts strict types** (TypeScript) skill to: {task}

## Required discipline
- Triage: Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.
- Primary pitfall to check first: casting instead of validating.
- Guardrail: Prefer unknown + runtime validation over any or unsafe type assertions.
- Tools to prefer: tsc,npm-test,npm-lint,npm-build

## Steps
1. Enable strict.
2. Replace any with unknown and narrow.
3. Type external data with validators.

## Done criteria
Tsc --noEmit passes.
