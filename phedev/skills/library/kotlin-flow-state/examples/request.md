# Example — Kotlin flow state

## Sample request
Help me investigate and fix an issue involving **stateflow** (Kotlin Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: collecting in a dead lifecycle.
4. Verify with: test emissions in order.
