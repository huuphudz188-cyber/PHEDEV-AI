# Task Prompt — Rust borrow checker

Apply the **Rust borrow checker** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: clone added only to silence errors.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Read both spans in the error.
2. Shorten the borrow scope.
3. Move ownership instead of cloning blindly.

## Done criteria
Cargo check is clean.
