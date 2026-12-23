# Example — Rust async tokio

## Sample request
Help me investigate and fix an issue involving **tokio** (Rust Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: holding a std mutex across await.
4. Verify with: cargo test with a timeout.
