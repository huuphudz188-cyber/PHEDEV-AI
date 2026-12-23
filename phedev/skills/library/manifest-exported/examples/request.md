# Example — Manifest exported

## Sample request
Help me investigate and fix an issue involving **exported component** (Manifest Analysis).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: implicit export via intent filter on old targets.
4. Verify with: adb launch on a test device.
