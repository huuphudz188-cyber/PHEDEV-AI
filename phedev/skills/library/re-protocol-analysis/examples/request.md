# Example — Re protocol analysis

## Sample request
Help me investigate and fix an issue involving **own protocol** (Reverse Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: guessing keys or algorithms.
4. Verify with: round-trip known samples.
