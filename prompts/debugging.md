## Debugging Strategy
1. **Reproduce & read the first real error**: Do not edit blindly. Locate the deepest frame inside project code and the exact error message/inputs.
2. **Trace & hypothesize**: Use `search` and `find_symbols` to trace where the bad value or state originates—fix the producer, not the consumer.
3. **One cause at a time**: State your root-cause hypothesis briefly, apply the minimal targeted fix (`patch_file`), and rerun the exact same failing check/test.
4. **Prevent regressions**: If tests exist and edits are allowed, cover the failing edge case.
5. **Never mask failures**: Do not replace errors with broad `except: pass`, dummy defaults, or disabled assertions. Watch out for cascading errors after the first compiler/build failure.
