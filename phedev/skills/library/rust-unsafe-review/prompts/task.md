# Task Prompt — Rust unsafe review

Apply the **Rust unsafe review** (Rust Development) skill to: {task}

## Required discipline
- Triage: Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.
- Primary pitfall to check first: assuming input pointers are non-null.
- Guardrail: Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.
- Tools to prefer: cargo-check,cargo-test,cargo-clippy,cargo-build

## Steps
1. Write the SAFETY invariant for each block.
2. Check aliasing and alignment.
3. Minimise unsafe surface.

## Done criteria
Run Miri where supported.
