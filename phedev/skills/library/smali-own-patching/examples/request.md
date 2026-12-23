# Example — Smali own patching

## Sample request
Help me investigate and fix an issue involving **edit smali** (Smali).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: verifier errors on device.
4. Verify with: app starts and logs are clean.
