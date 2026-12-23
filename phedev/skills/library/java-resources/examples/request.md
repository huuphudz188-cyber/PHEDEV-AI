# Example — Java resources

## Sample request
Help me investigate and fix an issue involving **try with resources** (Java Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: platform default charset.
4. Verify with: test with a failing stream.
