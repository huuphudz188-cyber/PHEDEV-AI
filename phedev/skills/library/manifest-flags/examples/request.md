# Example — Manifest flags

## Sample request
Help me investigate and fix an issue involving **debuggable** (Manifest Analysis).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: inspecting the debug variant.
4. Verify with: merged manifest confirms.
