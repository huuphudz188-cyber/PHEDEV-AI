# Checklist — Rust cargo

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: default features pulling heavy deps

## Implementation
- [ ] inspect the feature graph
- [ ] pin MSRV
- [ ] commit Cargo.lock for binaries

## Safety & Verification
- [ ] Guardrail respected: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- [ ] Verify: cargo tree -e features
- [ ] Tools/checks recorded: cargo-check,cargo-test,cargo-clippy,cargo-build
