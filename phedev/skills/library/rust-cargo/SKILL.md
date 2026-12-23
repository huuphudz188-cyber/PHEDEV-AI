---
name: rust-cargo
description: Rust cargo (Rust Development) — inspect the feature graph.
category: Rust Development
keywords: cargo, crate, workspace rust
aliases: rust cargo, rust, rs, sua loi rust, bien dich rust
tools: cargo-check,cargo-test,cargo-clippy,cargo-build
risk: medium
---

# Rust cargo

## When to use
Use this skill for **Rust Development** tasks involving: cargo, crate, workspace rust.

## Triage first
Inspect Cargo.toml features and read the first compiler diagnostic span completely before editing.

## Workflow
1. Inspect the feature graph.
2. Pin MSRV.
3. Commit Cargo.lock for binaries.

## Watch out
Default features pulling heavy deps.

## Guardrails
Justify every unsafe block with a SAFETY invariant; avoid blind .clone() or .unwrap() on untrusted input.

## Verify
Cargo tree -e features.

## Recommended tools
cargo-check,cargo-test,cargo-clippy,cargo-build
