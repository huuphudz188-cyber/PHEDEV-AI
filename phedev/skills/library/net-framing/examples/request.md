# Example — Net framing

## Sample request
Help me investigate and fix an issue involving **framing** (Network Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: trusting the length field.
4. Verify with: split and merged packet tests.
