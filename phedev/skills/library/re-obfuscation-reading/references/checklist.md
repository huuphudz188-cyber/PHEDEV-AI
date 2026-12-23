# Checklist — Re obfuscation reading

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: guessing intent from one method

## Implementation
- [ ] anchor on framework calls
- [ ] rename as evidence grows
- [ ] use mapping files if owned

## Safety & Verification
- [ ] Guardrail respected: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- [ ] Verify: call graph supports the name
- [ ] Tools/checks recorded: find_symbols,search
