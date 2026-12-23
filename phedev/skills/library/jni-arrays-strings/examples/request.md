# Example — Jni arrays strings

## Sample request
Help me investigate and fix an issue involving **jbytearray** (JNI).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: modified UTF-8 differs from UTF-8.
4. Verify with: test non-BMP characters.
