# Example — Net tls

## Sample request
Help me investigate and fix an issue involving **tls** (Network Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: missing intermediate.
4. Verify with: openssl s_client verifies.
