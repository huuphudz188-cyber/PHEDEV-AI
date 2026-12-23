# Example — Rust unsafe review

## Sample request
Help me investigate and fix an issue involving **unsafe rust** (Rust Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: assuming input pointers are non-null.
4. Verify with: run Miri where supported.
