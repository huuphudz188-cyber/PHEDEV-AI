# Example — Jni exceptions

## Sample request
Help me investigate and fix an issue involving **exceptioncheck** (JNI).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: calling JNI with a pending exception.
4. Verify with: run with CheckJNI.
