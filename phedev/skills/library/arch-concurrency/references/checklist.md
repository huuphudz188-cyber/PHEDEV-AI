# Checklist — Arch concurrency

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: unbounded memory growth

## Implementation
- [ ] bound every queue
- [ ] define backpressure
- [ ] make shutdown explicit

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: overload test
- [ ] Tools/checks recorded: find_files,find_symbols,search
