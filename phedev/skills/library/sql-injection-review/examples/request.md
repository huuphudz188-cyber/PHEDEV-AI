# Example — Sql injection review

## Sample request
Help me investigate and fix an issue involving **sql review** (SQL).

## Expected agent flow
1. Discover relevant files/symbols with `find_files`, `find_symbols`, or `search`.
2. Read exact lines around the issue before proposing edits.
3. Apply a minimal `patch_file` avoiding: ORM raw fragments.
4. Verify with: payload tests.
