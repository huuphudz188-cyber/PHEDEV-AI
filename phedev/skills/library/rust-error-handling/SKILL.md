---
name: rust-error-handling
description: Rust error handling (Rust Development) — define error types in libraries.
category: Rust Development
keywords: rust result, thiserror, anyhow
aliases: rust error handling, rust, rs, cargo, crate, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust error handling

## When to use
Use this skill for **Rust Development** tasks involving: rust result, thiserror, anyhow.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Define error types in libraries.
2. Add context in binaries.
3. Replace unwrap on external input.

## Watch out
Panic across FFI.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Test the Err branch.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
