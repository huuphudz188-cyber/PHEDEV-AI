# Example — Apk structure

## Sample request
Help me investigate and fix an issue involving **apk structure** (APK Analysis).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: analysing only the base split.
4. Verify with: inventory matches the archive.
