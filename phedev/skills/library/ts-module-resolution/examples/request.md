# Example — Ts module resolution

## Sample request
Help me investigate and fix an issue involving **cannot find module** (TypeScript).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: compile works but runtime fails.
4. Verify with: execute the built output.
