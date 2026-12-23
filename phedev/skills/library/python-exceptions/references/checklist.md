# Checklist — Python exceptions

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: bare except hides KeyboardInterrupt

## Implementation
- [ ] read the deepest frame in project code
- [ ] catch the narrowest type
- [ ] chain with raise from

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: a test raises and asserts the exact type
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
