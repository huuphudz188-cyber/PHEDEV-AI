# Checklist — Sec dependencies

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: upgrading without tests

## Implementation
- [ ] inventory versions
- [ ] check advisories
- [ ] judge reachability

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: advisory no longer applies
- [ ] Tools/checks recorded: search,find_symbols,ruff
