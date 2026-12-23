# Example — Jadx kotlin output

## Sample request
Help me investigate and fix an issue involving **decompiled kotlin** (JADX).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: reading generated code as intent.
4. Verify with: behaviour confirmed in smali.
