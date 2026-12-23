# Checklist — Re methodology

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: treating decompiler names as truth

## Implementation
- [ ] confirm authorisation
- [ ] start from strings and imports
- [ ] keep a hypothesis log

## Safety & Verification
- [ ] Guardrail respected: Only analyze targets the user owns or may assess; cite exact offsets/addresses/symbols for every claim.
- [ ] Verify: each claim cites an address or line
- [ ] Tools/checks recorded: find_symbols,search
