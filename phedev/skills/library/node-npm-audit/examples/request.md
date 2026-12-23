# Example — Node npm audit

## Sample request
Help me investigate and fix an issue involving **npm audit** (Node.js).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: forced major upgrades.
4. Verify with: tests pass after update.
