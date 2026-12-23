# Example — Test unit

## Sample request
Help me investigate and fix an issue involving **unit test** (Testing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: asserting implementation details.
4. Verify with: test fails when code is broken.
