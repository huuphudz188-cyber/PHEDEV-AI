---
name: rust-borrow-checker
description: Rust borrow checker (Rust Development) — read both spans in the error.
category: Rust Development
keywords: borrow checker, lifetime, e0502, e0499
aliases: rust borrow checker, rust, rs, cargo, crate, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust borrow checker

## When to use
Use this skill for **Rust Development** tasks involving: borrow checker, lifetime, e0502, e0499.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Read both spans in the error.
2. Shorten the borrow scope.
3. Move ownership instead of cloning blindly.

## Watch out
Clone added only to silence errors.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Cargo check is clean.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
