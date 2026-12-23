# Example — Android lifecycle

## Sample request
Help me investigate and fix an issue involving **android lifecycle** (Android Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: leaking an Activity in a singleton.
4. Verify with: rotate and kill the process.
