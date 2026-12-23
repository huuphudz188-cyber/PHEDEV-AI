# Example — Manifest sdk levels

## Sample request
Help me investigate and fix an issue involving **minsdk** (Manifest Analysis).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: compile success assumed safe.
4. Verify with: run on minSdk.
