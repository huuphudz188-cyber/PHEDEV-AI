# Checklist — Rust error handling

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: panic across FFI

## Implementation
- [ ] define error types in libraries
- [ ] add context in binaries
- [ ] replace unwrap on external input

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: test the Err branch
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
