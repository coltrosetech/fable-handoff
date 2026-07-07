---
name: Bug report
about: A prompt gives wrong/contradictory guidance, an invariant is broken, or the harness misbehaves
title: "[bug] "
labels: bug
---

## Which file(s)

<!-- e.g. AGENT_SEO.md §DECISION TREE branch 3, or .claude/agents/fable-devops.md frontmatter -->

## What is wrong

<!-- The exact text and why it is incorrect. For domain claims: cite a dated source or a measurement that contradicts it. For structural issues: paste `python3 scripts/validate_suite.py` output. -->

## Expected

<!-- What the prompt/file should say or do instead, with evidence class ([OFFICIAL]/[STUDY]/[INDUSTRY]/[MEASURED]) and date where applicable. -->

## Checklist

- [ ] I ran `python3 scripts/validate_suite.py` and included its output if it fails
- [ ] Domain claims are backed by a dated source, not memory
