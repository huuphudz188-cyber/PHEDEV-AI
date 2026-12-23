# Example — Java nullpointer

## Sample request
Help me investigate and fix an issue involving **nullpointerexception** (Java Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: catching NPE to continue.
4. Verify with: regression test with the null case.
