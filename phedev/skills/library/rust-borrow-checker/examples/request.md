# Example — Rust borrow checker

## Sample request
Help me investigate and fix an issue involving **borrow checker** (Rust Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: clone added only to silence errors.
4. Verify with: cargo check is clean.
