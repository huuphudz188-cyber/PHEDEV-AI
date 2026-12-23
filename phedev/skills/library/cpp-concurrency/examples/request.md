# Example — Cpp concurrency

## Sample request
Help me investigate and fix an issue involving **std thread** (C and C++).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: condition wait without predicate.
4. Verify with: run under ThreadSanitizer.
