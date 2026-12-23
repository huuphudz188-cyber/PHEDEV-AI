# Checklist — Rust borrow checker

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: clone added only to silence errors

## Implementation
- [ ] read both spans in the error
- [ ] shorten the borrow scope
- [ ] move ownership instead of cloning blindly

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: cargo check is clean
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
