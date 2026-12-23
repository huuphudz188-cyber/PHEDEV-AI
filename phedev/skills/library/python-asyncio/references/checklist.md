# Checklist — Python asyncio

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: orphaned tasks swallow exceptions

## Implementation
- [ ] find blocking calls in coroutines
- [ ] use TaskGroup for siblings
- [ ] set timeouts at boundaries

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: run with PYTHONASYNCIODEBUG=1
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
