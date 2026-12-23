# Checklist — Rust unsafe review

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: assuming input pointers are non-null

## Implementation
- [ ] write the SAFETY invariant for each block
- [ ] check aliasing and alignment
- [ ] minimise unsafe surface

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: run Miri where supported
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
