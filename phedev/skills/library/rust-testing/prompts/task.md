# Task Prompt — Rust testing

Apply the **Rust testing** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: tests sharing global state.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Unit test beside code.
2. Integration tests under tests.
3. Add property tests for parsers.

## Done criteria
Cargo test passes repeatedly.
