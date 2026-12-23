# Example — Git commit hygiene

## Sample request
Help me investigate and fix an issue involving **commit message** (Git).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: committing secrets.
4. Verify with: git diff --cached reviewed.
