# Example — Apk report

## Sample request
Help me investigate and fix an issue involving **apk report** (APK Analysis).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: heuristics reported as bugs.
4. Verify with: reader can reproduce each item.
