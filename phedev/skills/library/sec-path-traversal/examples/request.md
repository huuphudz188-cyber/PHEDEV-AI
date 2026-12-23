# Example — Sec path traversal

## Sample request
Help me investigate and fix an issue involving **path traversal** (Security Auditing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: prefix string comparison.
4. Verify with: traversal test cases.
