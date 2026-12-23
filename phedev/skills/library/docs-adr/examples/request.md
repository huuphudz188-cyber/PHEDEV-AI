# Example — Docs adr

## Sample request
Help me investigate and fix an issue involving **decision record** (Documentation).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: writing only the outcome.
4. Verify with: future reader knows why.
