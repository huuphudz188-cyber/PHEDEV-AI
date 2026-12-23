# Checklist — Re protocol analysis

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: guessing keys or algorithms

## Implementation
- [ ] capture only your own traffic
- [ ] label fields from code evidence
- [ ] test against known vectors

## Safety & Verification
- [ ] Guardrail respected: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- [ ] Verify: round-trip known samples
- [ ] Tools/checks recorded: find_symbols,search
