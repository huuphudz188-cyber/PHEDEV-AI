# Example — Ndk hwasan

## Sample request
Help me investigate and fix an issue involving **address sanitizer android** (Android NDK).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: later reports are cascades.
4. Verify with: clean sanitizer run.
