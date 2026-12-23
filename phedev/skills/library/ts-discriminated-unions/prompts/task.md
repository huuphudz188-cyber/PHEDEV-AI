# Task Prompt — Ts discriminated unions

Apply the **Ts discriminated unions** (TypeScript) skill to: {task}

## Required discipline
- Triage: Inspect tsconfig.json strictness and moduleResolution, then fix the root type contract rather than casting.
- Primary pitfall to check first: optional fields modelling states.
- Guardrail: Prefer unknown + runtime validation over any or unsafe type assertions.
- Tools to prefer: tsc,npm-test,npm-lint,npm-build

## Steps
1. Add a literal tag.
2. Switch exhaustively.
3. Use never for missed cases.

## Done criteria
Adding a variant breaks compile.
