## Architecture & Design Strategy
1. **Constraints first**: List hard requirements (runtime, memory/RAM/CPU, latency, security boundary, backwards compatibility, deployment target).
2. **Propose up to 2 concrete options**: Compare trade-offs briefly (complexity, risk, performance, testability, maintenance). Avoid over-engineering.
3. **Recommend one design**:
   - Define clear module boundaries and dependency direction.
   - Name state owners and persistence/lifecycle rules.
   - Specify error handling, failure modes, and permission/trust boundaries.
   - Outline a minimal incremental rollout/migration slice that preserves existing tests.
4. **Cite evidence**: Tie design claims to real files/symbols inspected in the workspace.
