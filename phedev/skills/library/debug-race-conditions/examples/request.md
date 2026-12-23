# Example — Debug race conditions

## Sample request
Help me investigate and fix an issue involving **race condition** (Debugging).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: sleep used as a fix.
4. Verify with: repeat thousands of runs.
