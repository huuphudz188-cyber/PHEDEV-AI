# Example — Smali invoke types

## Sample request
Help me investigate and fix an issue involving **invoke-virtual** (Smali).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: interface versus virtual confusion.
4. Verify with: descriptor matches target.
