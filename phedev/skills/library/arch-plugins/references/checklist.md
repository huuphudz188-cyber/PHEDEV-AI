# Checklist — Arch plugins

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: plugins mutating core state

## Implementation
- [ ] define a stable contract
- [ ] version it
- [ ] isolate failures

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: add one without core edits
- [ ] Tools/checks recorded: find_files,find_symbols,search
