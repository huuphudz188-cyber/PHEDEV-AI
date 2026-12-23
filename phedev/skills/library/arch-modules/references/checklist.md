# Checklist — Arch modules

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: abstraction before second use

## Implementation
- [ ] group by responsibility
- [ ] point dependencies inward
- [ ] define small interfaces

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: a module tests alone
- [ ] Tools/checks recorded: find_files,find_symbols,search
