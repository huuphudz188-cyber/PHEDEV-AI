# Example — Smali fields types

## Sample request
Help me investigate and fix an issue involving **field descriptor** (Smali).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: array notation misread.
4. Verify with: matches decompiled view.
