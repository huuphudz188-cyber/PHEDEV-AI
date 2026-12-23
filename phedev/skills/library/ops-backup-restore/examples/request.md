# Example — Ops backup restore

## Sample request
Help me investigate and fix an issue involving **backup** (DevOps).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: untested backups.
4. Verify with: restore into an empty directory.
