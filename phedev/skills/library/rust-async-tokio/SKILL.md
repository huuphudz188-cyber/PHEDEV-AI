---
name: rust-async-tokio
description: Rust async tokio (Rust Development) — spawn_blocking for CPU work.
category: Rust Development
keywords: tokio, async rust
aliases: rust async tokio, rust, rs, cargo, crate, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust async tokio

## When to use
Use this skill for **Rust Development** tasks involving: tokio, async rust.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Spawn_blocking for CPU work.
2. Bound channels.
3. Handle cancellation in select.

## Watch out
Holding a std mutex across await.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Cargo test with a timeout.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
