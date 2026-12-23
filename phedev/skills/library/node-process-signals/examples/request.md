# Example — Node process signals

## Sample request
Help me investigate and fix an issue involving **graceful shutdown** (Node.js).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: hanging keep-alive sockets.
4. Verify with: send SIGTERM during a request.
