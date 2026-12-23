# Example — Test integration

## Sample request
Help me investigate and fix an issue involving **integration test** (Testing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: mocking the thing under test.
4. Verify with: runs from a clean checkout.
