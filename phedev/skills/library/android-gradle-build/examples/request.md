# Example — Android gradle build

## Sample request
Help me investigate and fix an issue involving **android build failed** (Android Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: cleaning repeatedly without reading logs.
4. Verify with: assembleDebug succeeds.
