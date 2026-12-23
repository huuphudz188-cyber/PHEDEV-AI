---
name: rust-testing
description: Rust testing (Rust Development) — unit test beside code.
category: Rust Development
keywords: cargo test, proptest
aliases: rust testing, rust, rs, cargo, crate, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust testing

## When to use
Use this skill for **Rust Development** tasks involving: cargo test, proptest.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Unit test beside code.
2. Integration tests under tests.
3. Add property tests for parsers.

## Watch out
Tests sharing global state.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Cargo test passes repeatedly.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
