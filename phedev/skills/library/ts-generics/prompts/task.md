# Task Prompt — Ts generics

Apply the **Ts generics** (TypeScript) skill to: {task}

## Required discipline
- Triage: Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.
- Primary pitfall to check first: unsafe defaults to any.
- Guardrail: Prefer unknown + runtime validation over any or unsafe type assertions.
- Tools to prefer: tsc,npm-test,npm-lint,npm-build

## Steps
1. Constrain type parameters.
2. Let inference work.
3. Avoid needless generics.

## Done criteria
Type-level tests.
