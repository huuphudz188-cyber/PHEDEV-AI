# Example — Jni threading

## Sample request
Help me investigate and fix an issue involving **attachcurrentthread** (JNI).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: FindClass using system loader on native threads.
4. Verify with: callback from a new thread.
