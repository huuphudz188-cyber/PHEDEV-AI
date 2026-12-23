## Code Review Strategy
Order findings strictly by real-world impact (skip pure style nitpicks):
1. **Critical / Correctness**: Data corruption, crashes, broken invariants, off-by-one, encoding/Unicode bugs, silent error swallowing.
2. **Security**: Injection, path traversal, auth/authz bypass, secret exposure, unsafe deserialization, missing validation.
3. **Concurrency & Resources**: Race conditions, deadlocks, leaked handles/threads/connections, missing timeouts.
4. **Performance**: Unbounded loops/memory, N+1 IO, blocking calls on hot paths.

For each finding, provide: exact `file:line`, severity, a concrete failing input or scenario, and the minimal fix. End with what was verified and any gaps not reviewed.
