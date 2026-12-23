# Example — Node streams

## Sample request
Help me investigate and fix an issue involving **node stream** (Node.js).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: buffering whole files.
4. Verify with: process a file larger than memory budget.
