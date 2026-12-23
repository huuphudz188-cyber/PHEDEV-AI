# Example — C embedded strings

## Sample request
Help me investigate and fix an issue involving **strcpy** (C and C++).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: off-by-one for the NUL byte.
4. Verify with: test maximum and maximum plus one.
