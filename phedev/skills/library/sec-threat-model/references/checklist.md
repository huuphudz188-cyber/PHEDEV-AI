# Checklist — Sec threat model

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: ignoring local attackers

## Implementation
- [ ] draw data flows
- [ ] mark trust boundaries
- [ ] rank threats and mitigations

## Safety & Verification
- [ ] Guardrail respected: Audit only authorized targets; never print live secrets or bypass security controls.
- [ ] Verify: each threat has an owner
- [ ] Tools/checks recorded: search,find_symbols,ruff
