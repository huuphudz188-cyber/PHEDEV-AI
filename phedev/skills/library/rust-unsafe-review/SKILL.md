---
name: rust-unsafe-review
description: Rust unsafe review (Rust Development) — write the SAFETY invariant for each block.
category: Rust Development
keywords: unsafe rust, ffi rust
aliases: rust unsafe review, rust, rs, cargo, crate, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust unsafe review

## When to use
Use this skill for **Rust Development** tasks involving: unsafe rust, ffi rust.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Write the SAFETY invariant for each block.
2. Check aliasing and alignment.
3. Minimise unsafe surface.

## Watch out
Assuming input pointers are non-null.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Run Miri where supported.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
