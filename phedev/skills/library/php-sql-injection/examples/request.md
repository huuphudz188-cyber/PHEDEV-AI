# Example — Php sql injection

## Sample request
Help me investigate and fix an issue involving **sql injection** (PHP Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: concatenating ORDER BY input.
4. Verify with: submit quote payloads in a test env.
