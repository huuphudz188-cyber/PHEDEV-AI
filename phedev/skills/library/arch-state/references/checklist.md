# Checklist — Arch state

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: shared mutable buffers

## Implementation
- [ ] name the owner of each state
- [ ] publish immutable snapshots
- [ ] define transitions

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: concurrent readers see consistency
- [ ] Tools/checks recorded: find_files,find_symbols,search
