# Checklist — Rust async tokio

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: holding a std mutex across await

## Implementation
- [ ] spawn_blocking for CPU work
- [ ] bound channels
- [ ] handle cancellation in select

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: cargo test with a timeout
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
