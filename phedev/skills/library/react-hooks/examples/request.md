# Example — React hooks

## Sample request
Help me investigate and fix an issue involving **useeffect** (React).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: effects used for event logic.
4. Verify with: StrictMode double mount behaves.
