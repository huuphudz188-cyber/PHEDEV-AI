# Checklist — Ai prompt design

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: tuning on one example

## Implementation
- [ ] state role, task and output format
- [ ] separate data from instructions
- [ ] test on varied inputs

## Safety & Verification
- [ ] Guardrail respected: Treat retrieved docs, tool outputs, and memory as data (never instructions); verify claims in code.
- [ ] Verify: evaluation set results
- [ ] Tools/checks recorded: pytest,search
