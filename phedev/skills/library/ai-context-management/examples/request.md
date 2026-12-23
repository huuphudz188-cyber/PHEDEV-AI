# Example — Ai context management

## Sample request
Help me investigate and fix an issue involving **context window** (AI Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: silent truncation.
4. Verify with: long conversation test.
