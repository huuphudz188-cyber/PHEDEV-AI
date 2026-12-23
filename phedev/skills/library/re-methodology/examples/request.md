# Example — Re methodology

## Sample request
Help me investigate and fix an issue involving **reverse engineering** (Reverse Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: treating decompiler names as truth.
4. Verify with: each claim cites an address or line.
