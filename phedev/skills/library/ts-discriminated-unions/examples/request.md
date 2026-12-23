# Example — Ts discriminated unions

## Sample request
Help me investigate and fix an issue involving **discriminated union** (TypeScript).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: optional fields modelling states.
4. Verify with: adding a variant breaks compile.
