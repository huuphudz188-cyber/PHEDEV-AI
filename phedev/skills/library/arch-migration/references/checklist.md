# Checklist — Arch migration

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: big-bang rewrite

## Implementation
- [ ] characterise behaviour with tests
- [ ] migrate in slices
- [ ] keep rollback

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: old and new outputs match
- [ ] Tools/checks recorded: find_files,find_symbols,search
