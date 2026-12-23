# Example — Cpp memory safety

## Sample request
Help me investigate and fix an issue involving **segfault** (C and C++).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: dangling string_view or iterator.
4. Verify with: sanitizer run is clean.
