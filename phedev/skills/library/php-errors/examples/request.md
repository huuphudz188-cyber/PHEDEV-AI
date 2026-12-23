# Example — Php errors

## Sample request
Help me investigate and fix an issue involving **php fatal** (PHP Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: suppression operator hiding causes.
4. Verify with: request returns 200 with a clean log.
