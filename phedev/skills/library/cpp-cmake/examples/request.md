# Example — Cpp cmake

## Sample request
Help me investigate and fix an issue involving **cmake** (C and C++).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: wrong link order or missing definition.
4. Verify with: configure from an empty build directory.
