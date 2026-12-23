# Checklist — Ops docker

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: secrets baked into layers

## Implementation
- [ ] use a small pinned base
- [ ] multi-stage builds
- [ ] run as non-root

## Safety & Verification
- [ ] Guardrail respected: Quote paths safely, fail fast on errors, run containers non-root, and never bake secrets into layers.
- [ ] Verify: image starts and healthcheck passes
- [ ] Tools/checks recorded: compile,pip-check
