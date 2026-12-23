# Example — Node express errors

## Sample request
Help me investigate and fix an issue involving **express** (Node.js).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: headers sent twice.
4. Verify with: force a thrown error.
