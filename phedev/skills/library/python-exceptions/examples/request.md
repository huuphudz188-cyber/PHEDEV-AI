# Example — Python exceptions

## Sample request
Help me investigate and fix an issue involving **python exception** (Python Development).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: bare except hides KeyboardInterrupt.
4. Verify with: a test raises and asserts the exact type.
