# Example — React rendering

## Sample request
Help me investigate and fix an issue involving **rerender** (React).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: index keys on reorderable lists.
4. Verify with: profiler shows fewer commits.
