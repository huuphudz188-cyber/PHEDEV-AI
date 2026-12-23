# Example — Ndk page size

## Sample request
Help me investigate and fix an issue involving **16 kb** (Android NDK).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: prebuilt libraries left unaligned.
4. Verify with: readelf -l shows the expected alignment.
