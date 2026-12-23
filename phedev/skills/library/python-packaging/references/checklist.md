# Checklist — Python packaging

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: data files missing from the wheel

## Implementation
- [ ] declare metadata in pyproject
- [ ] use an isolated build
- [ ] install the wheel in a clean venv

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: import and run from outside the repo
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
