# Checklist — Python environments

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: global site-packages leaking in

## Implementation
- [ ] recreate a clean venv
- [ ] pin direct dependencies
- [ ] resolve conflicts from the resolver message

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: pip check reports no conflicts
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
