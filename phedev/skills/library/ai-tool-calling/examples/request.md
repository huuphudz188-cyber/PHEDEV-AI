# Example — Ai tool calling

## Sample request
Help me investigate and fix an issue involving **tool calling** (AI Engineering).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: trusting the model's success claim.
4. Verify with: outcome checked by code.
