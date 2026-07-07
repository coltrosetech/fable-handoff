# Retrospective: Fable Handoff — Methodology & Agent Infrastructure

Living document. One section per shipped milestone; trends updated at each milestone boundary.

## Milestone: v1.0 — Handoff Suite

**Shipped:** 2026-07-07
**Phases:** 3 | **Plans:** 6

### What Was Built

12 self-contained Markdown deliverables (2,952 lines): FABLE_METHODOLOGY.md (methodology externalization with paste-ready directive), 10 six-section specialist agent system prompts, ORCHESTRATOR.md (canonical interface matrix I-01…I-27, wave activation, handoff envelope, conflict protocol, COORDINATOR prompt).

### What Worked

- **Central matrix, injected projections:** authoring the interface matrix once in ORCHESTRATOR.md and injecting exact rows into each writer's prompt made 10 independently-written files mutually consistent on the first pass (0 interface findings across 10 adversarial audits).
- **Write→verify pipeline per file:** pairing every writer agent with an independent adversarial auditor caught issues at the cheapest point; combined with deterministic scans (headings, placeholders, leakage, ID-mirror), verification was layered rather than single-shot.
- **Research before format decisions:** fetching current Anthropic prompt-engineering guidance first (directive voice, version-agnostic phrasing, no ALL-CAPS emphasis, no reasoning-extraction asks) shaped the deliverables' style with evidence instead of habit.
- **Keystone documents authored centrally:** the methodology and orchestration docs (which everything else projects from) were written by the orchestrating session, not fanned out — single-voice consistency where it mattered most.

### What Was Inefficient

- The research synthesizer's file write was blocked by subagent policy; the orchestrator had to re-persist SUMMARY.md from the agent's text output. Lesson: for GSD agents that must write into `.planning/`, expect write-policy friction and design the return-payload path from the start.
- The milestone CLI counted 0 phases/plans because execution was inline (no phase directories/SUMMARY.md files); MILESTONES.md needed manual enrichment. Single-session inline execution trades GSD's per-plan bookkeeping for speed — acceptable here, but the archive needs hand-filling afterward.

### Patterns Established

- Six-section agent-prompt contract (ROLE / METHODOLOGY / DECISION TREE / OUTPUT FORMAT / INTERFACES / QUALITY GATE) with exact-heading grep as the cheapest structural gate.
- Handoff envelope (9 named fields) as the universal cross-agent artifact wrapper.
- "Default — calibrate/verify" marking for every numeric threshold; "verify current docs" directive for every version-sensitive fact.

### Key Lessons

- Consistency across N independently-generated documents is a *design* problem (single canonical source + literal injection + literal audit), not a review problem.
- Adversarial verifiers with concrete, enumerable checks ("these IDs and no others") outperform open-ended "review this" prompts.

### Cost Observations

- Sessions: 1 (all three phases plus milestone close in one session)
- Agent fleet: 27 subagent runs (4 research + 1 synthesis + 1 roadmap + 10 write + 10 verify + 1 re-persist), ~1.24M subagent tokens for the write/verify fan-out
- Notable: pipeline (write→verify per item) avoided barrier idle time; deterministic bash scans replaced several would-be agent runs at near-zero cost

## Cross-Milestone Trends

| Metric | v1.0 |
|--------|------|
| Phases / plans | 3 / 6 |
| Requirements shipped | 22/22 |
| QA findings surviving to delivery | 0 |
| Sessions | 1 |

*Updated after each milestone completion.*
