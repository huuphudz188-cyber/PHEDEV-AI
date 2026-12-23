# Example — Test fuzzing

## Sample request
Help me investigate and fix an issue involving **fuzz** (Testing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: no size limits.
4. Verify with: crash reproduces from the seed.
