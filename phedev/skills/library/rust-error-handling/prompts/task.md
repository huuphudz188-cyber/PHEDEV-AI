# Task Prompt — Rust error handling

Apply the **Rust error handling** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: panic across FFI.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Define error types in libraries.
2. Add context in binaries.
3. Replace unwrap on external input.

## Done criteria
Test the Err branch.
