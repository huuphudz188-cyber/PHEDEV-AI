# Example — Js dom security

## Sample request
Help me investigate and fix an issue involving **xss** (JavaScript).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: trusting URL fragments.
4. Verify with: inject markup strings.
