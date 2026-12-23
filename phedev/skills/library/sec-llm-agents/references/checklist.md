# Checklist — Sec llm agents

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: relying on prompt rules alone

## Implementation
- [ ] treat file and web text as data
- [ ] gate writes and execution in code
- [ ] log actions

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: planted instruction test
- [ ] Tools/checks recorded: search,find_symbols,ruff
