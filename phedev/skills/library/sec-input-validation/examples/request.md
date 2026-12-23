# Example — Sec input validation

## Sample request
Help me investigate and fix an issue involving **input validation** (Security Auditing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: validation only in the client.
4. Verify with: malformed input tests.
