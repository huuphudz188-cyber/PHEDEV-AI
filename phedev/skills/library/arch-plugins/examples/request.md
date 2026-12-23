# Example — Arch plugins

## Sample request
Help me investigate and fix an issue involving **plugin system** (Architecture Design).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: plugins mutating core state.
4. Verify with: add one without core edits.
