# Example — Ts declaration files

## Sample request
Help me investigate and fix an issue involving **d.ts** (TypeScript).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: declarations drifting from JS.
4. Verify with: compile a consumer sample.
