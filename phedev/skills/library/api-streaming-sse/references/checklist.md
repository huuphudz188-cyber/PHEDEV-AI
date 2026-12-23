# Checklist — Api streaming sse

## Triage
- [ ] Confirm scope, stack, and exact error/symptom
- [ ] Check primary pitfall: proxy buffering

## Implementation
- [ ] frame events with blank lines
- [ ] handle disconnects
- [ ] send a terminal event

## Safety & Verification
- [ ] Guardrail respected: Authorize per object, compare secrets in constant time, and enforce request size/rate limits.
- [ ] Verify: client cancels mid-stream
- [ ] Tools/checks recorded: pytest,ruff,npm-test
