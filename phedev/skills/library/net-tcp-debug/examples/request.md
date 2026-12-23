# Example — Net tcp debug

## Sample request
Help me investigate and fix an issue involving **connection refused** (Network Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: assuming one recv returns one message.
4. Verify with: ss shows the listener.
