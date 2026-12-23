# Example — Sec llm agents

## Sample request
Help me investigate and fix an issue involving **prompt injection** (Security Auditing).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: relying on prompt rules alone.
4. Verify with: planted instruction test.
