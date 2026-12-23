# Example — Re obfuscation reading

## Sample request
Help me investigate and fix an issue involving **obfuscated** (Reverse Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: guessing intent from one method.
4. Verify with: call graph supports the name.
