# Example — Debug logs

## Sample request
Help me investigate and fix an issue involving **log analysis** (Debugging).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: fixing the last symptom.
4. Verify with: log shows corrected path.
