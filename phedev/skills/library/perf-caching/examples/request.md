# Example — Perf caching

## Sample request
Help me investigate and fix an issue involving **cache** (Performance Optimization).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: caching unvalidated or per-user data globally.
4. Verify with: stale-data test.
