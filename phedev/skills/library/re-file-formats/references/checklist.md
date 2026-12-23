# Checklist — Re file formats

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: overfitting one sample

## Implementation
- [ ] compare several samples
- [ ] find lengths and offsets
- [ ] write a parser that validates

## Safety & Verification
- [ ] Guardrail respected: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- [ ] Verify: parse unseen samples
- [ ] Tools/checks recorded: find_symbols,search
