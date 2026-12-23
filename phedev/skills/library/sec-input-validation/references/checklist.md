# Checklist — Sec input validation

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: validation only in the client

## Implementation
- [ ] list entry points
- [ ] validate type, size and range
- [ ] reject rather than repair

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: malformed input tests
- [ ] Tools/checks recorded: search,find_symbols,ruff
