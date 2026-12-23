# Checklist — Rust testing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: tests sharing global state

## Implementation
- [ ] unit test beside code
- [ ] integration tests under tests
- [ ] add property tests for parsers

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: cargo test passes repeatedly
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
