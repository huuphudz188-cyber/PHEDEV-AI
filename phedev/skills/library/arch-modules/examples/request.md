# Example — Arch modules

## Sample request
Help me investigate and fix an issue involving **module boundary** (Architecture Design).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: abstraction before second use.
4. Verify with: a module tests alone.
