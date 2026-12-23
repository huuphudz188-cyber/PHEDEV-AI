# Example — Python packaging

## Sample request
Help me investigate and fix an issue involving **pyproject** (Python Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: data files missing from the wheel.
4. Verify with: import and run from outside the repo.
