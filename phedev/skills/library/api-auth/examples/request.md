# Example — Api auth

## Sample request
Help me investigate and fix an issue involving **api key** (API Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: trusting client-supplied user ids.
4. Verify with: request another user's object.
