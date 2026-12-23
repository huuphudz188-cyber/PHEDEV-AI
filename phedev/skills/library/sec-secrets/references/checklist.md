# Checklist — Sec secrets

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: deleting from HEAD only

## Implementation
- [ ] scan for known patterns
- [ ] move to environment or vault
- [ ] rotate exposed keys

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: scanner is clean and key rotated
- [ ] Tools/checks recorded: search,find_symbols,ruff
