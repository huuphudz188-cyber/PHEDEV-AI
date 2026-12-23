# Task Prompt — Rust cargo

Apply the **Rust cargo** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: default features pulling heavy deps.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Inspect the feature graph.
2. Pin MSRV.
3. Commit Cargo.lock for binaries.

## Done criteria
Cargo tree -e features.
