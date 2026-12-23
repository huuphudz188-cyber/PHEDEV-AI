# Example — Api rate limit

## Sample request
Help me investigate and fix an issue involving **rate limit** (API Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: limits per process only in clusters.
4. Verify with: burst test.
