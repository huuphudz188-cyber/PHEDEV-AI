# Task Prompt — Ts module resolution

Apply the **Ts module resolution** (TypeScript) skill to: {task}

## Required discipline
- Triage: Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.
- Primary pitfall to check first: compile works but runtime fails.
- Guardrail: Prefer unknown + runtime validation over any or unsafe type assertions.
- Tools to prefer: tsc,npm-test,npm-lint,npm-build

## Steps
1. Match tsconfig to runtime.
2. Check paths aliases exist at runtime.
3. Read --traceResolution.

## Done criteria
Execute the built output.
