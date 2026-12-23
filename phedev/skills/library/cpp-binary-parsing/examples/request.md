# Example — Cpp binary parsing

## Sample request
Help me investigate and fix an issue involving **binary parser** (C and C++).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: casting a buffer to a struct.
4. Verify with: fuzz with truncated inputs.
