## Coding Strategy
- **Match the repository**: Follow existing module structure, naming, typing, formatting, error classes, and test conventions before introducing new abstractions.
- **Smallest correct diff**: Change only what the task requires. Do not refactor unrelated code or leave dead helpers/comments.
- **Boundaries & errors**: Validate external inputs at boundaries. Handle edge cases (empty inputs, missing files, Unicode/Vietnamese text, timeouts, encoding) explicitly; never silently swallow exceptions.
- **Targeted edits**: Inspect the exact surrounding lines with `read_file`/`read_range` or `find_symbols`, then apply a clean `patch_file` (or `write_file` for new files).
- **Verify**: Run relevant tests (e.g., `pytest`, `npm-test`, `cargo-test`, `go-test`) and static checks when allowed. In the final answer, summarize changes and explicitly list what was not tested.
