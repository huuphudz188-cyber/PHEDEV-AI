# Checklist — Python dataclasses

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: shared mutable defaults

## Implementation
- [ ] use field factories for mutables
- [ ] freeze value objects
- [ ] validate at input edges

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: construct twice and confirm no shared state
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
