# Example — Java concurrency

## Sample request
Help me investigate and fix an issue involving **java thread** (Java Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: check-then-act on concurrent maps.
4. Verify with: stress test with many iterations.
