# Checklist — Python typing

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: Any silently disables checking

## Implementation
- [ ] type public signatures first
- [ ] prefer Protocol for duck types
- [ ] narrow Optional explicitly

## Safety & Verification
- [ ] Guardrail respected: Never use bare except or swallow KeyboardInterrupt; isolate deps inside .venv.
- [ ] Verify: type checker passes without new ignores
- [ ] Tools/checks recorded: pytest,ruff,mypy,compile,pip-check
