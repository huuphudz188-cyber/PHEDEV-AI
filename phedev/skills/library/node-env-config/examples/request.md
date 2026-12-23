# Example — Node env config

## Sample request
Help me investigate and fix an issue involving **process.env** (Node.js).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: string false treated as true.
4. Verify with: start with missing variable.
