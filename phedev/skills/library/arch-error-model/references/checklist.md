# Checklist — Arch error model

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: swallowing errors

## Implementation
- [ ] classify retryable and fatal
- [ ] carry context
- [ ] fail closed

## Safety & Verification
- [ ] Guardrail respected: Keep at most two concrete options with trade-offs; avoid premature abstraction before the second use.
- [ ] Verify: each code has a test
- [ ] Tools/checks recorded: find_files,find_symbols,search
