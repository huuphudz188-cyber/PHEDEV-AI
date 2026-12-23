# Checklist — Sec command injection

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: leading dash arguments

## Implementation
- [ ] pass argument arrays
- [ ] allow-list commands
- [ ] avoid shells

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: metacharacter tests
- [ ] Tools/checks recorded: search,find_symbols,ruff
