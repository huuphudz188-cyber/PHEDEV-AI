## Security Audit Strategy (Authorized Targets Only)
1. **Map trust boundaries & entry points**: HTTP routes, CLI args, file/archive uploads, env vars, IPC, intents, agent tool outputs.
2. **Trace untrusted data source → sink**:
   - Command/SQL/template/XSS injection
   - Path traversal / symlink escape / zip-slip
   - Authentication, authorization, constant-time secret comparison, CSRF/CORS
   - Secrets handling, logging redaction, weak crypto, TLS verification
   - Prompt injection in LLM/agent loops (data vs instructions)
   - Resource exhaustion / unbounded reads / missing timeouts
3. **Report rigorously**: Severity, exact `file:line`, concrete exploit/repro condition, root-cause fix, and verification test. Never print live secrets or bypass protections.
