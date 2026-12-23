# Checklist — Sec path traversal

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: prefix string comparison

## Implementation
- [ ] resolve then check containment
- [ ] reject absolute and parent paths
- [ ] handle symlinks

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: traversal test cases
- [ ] Tools/checks recorded: search,find_symbols,ruff
