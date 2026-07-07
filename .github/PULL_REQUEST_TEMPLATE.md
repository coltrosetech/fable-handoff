## What this changes

<!-- One paragraph: which files, which behavior of the executing model changes, and why. -->

## Evidence

<!-- For domain-content changes: dated sources or measurements, with evidence class ([OFFICIAL]/[STUDY]/[INDUSTRY]/[MEASURED]). "I believe" is not evidence. -->

## Checklist (all required)

- [ ] `python3 scripts/validate_suite.py` prints **PASS**
- [ ] If interfaces changed: `ORCHESTRATOR.md` §1 updated first, and **both** endpoint agents' INTERFACES sections match it literally
- [ ] If any `AGENT_*.md` changed: the identical edit is applied to its `.claude/agents/fable-*.md` counterpart (body parity from `## ROLE` onward)
- [ ] Perishable facts are dated ("as of YYYY-MM") and paired with a named re-verification source
- [ ] No placeholder filler; sections written in full; directive second-person voice
- [ ] Roster tables (`README.md`, `HARNESS.md`, `SKILL.md`, `ORCHESTRATOR.md`) updated if the roster changed
