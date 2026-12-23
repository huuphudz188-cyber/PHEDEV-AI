# Example — Java build gradle

## Sample request
Help me investigate and fix an issue involving **gradle** (Java Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: dynamic versions breaking builds.
4. Verify with: clean build from scratch.
