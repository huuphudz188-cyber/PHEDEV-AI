# Task Prompt — Rust async tokio

Apply the **Rust async tokio** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: holding a std mutex across await.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Spawn_blocking for CPU work.
2. Bound channels.
3. Handle cancellation in select.

## Done criteria
Cargo test with a timeout.
