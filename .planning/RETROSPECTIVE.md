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

## Milestone: v1.1 — Executable Harness

**Shipped:** 2026-07-07
**Phases:** 1 | **Plans:** 2

### What Was Built

The v1.0 prompt suite made directly executable in Claude Code: 10 project subagents (`.claude/agents/fable-*.md`), the `/fable-team` coordinator skill, and HARNESS.md — a derived layer with diff-verified content parity to the canonical source documents.

### What Worked

- **Mechanical-conversion framing:** telling converter agents "you are NOT rewriting" plus a self-diff requirement produced 10/10 byte-parity bodies; the one drift (a leftover "same directory" in fable-deepstream, caused by the source using a non-parenthesized phrasing the literal instruction didn't cover) was caught by the independent parity auditor exactly as designed.
- **Layered verification again:** agent auditors for judgment (is this diff hunk the *permitted* one?) + deterministic scripts for mechanics (YAML parse, name uniqueness, leftover-string grep, heading counts) — each catches what the other misses.
- **Two-layer architecture (canonical source / derived harness)** with an explicit no-fork regeneration rule keeps the runtime artifacts honest.

### What Was Inefficient

- The literal edit instruction ("replace '(same directory)'") assumed a uniform source phrasing; three sources used variants. Converters handled it by intent, one missed a case. Lesson: for mechanical edits across generated files, specify the *invariant to establish* ("no same-directory references remain") rather than the literal string replacement.

### Patterns Established

- Subagent frontmatter convention: exactly `name` + delegation-ready one-line `description`; tools/model omitted to inherit defaults.
- Parity audit = strip frontmatter → diff against source → whitelist the single permitted hunk.

### Key Lessons

- Derived artifacts need a stated regeneration rule at creation time, or they fork silently later.
- State desired invariants, not literal string edits, when instructing mechanical transforms.

### Cost Observations

- Sessions: same session as v1.0
- Agent fleet: 20 subagent runs (10 convert + 10 parity), ~0.78M subagent tokens
- Notable: `effort: medium` sufficed for mechanical conversion/audit work — no quality loss vs the session default

## Milestone: v2.0 — Search Visibility Agents

**Shipped:** 2026-07-07
**Phases:** 1 | **Plans:** 3

### What Was Built

SEO/GEO/ASO specialist sub-team (user-directed scope change from generic extensions): three six-section agent prompts grounded in five live-researched 2026 snapshots, canonical matrix extended I-28…I-36 with 13-file mirror consistency, harness grown to 13 subagents.

### What Worked

- **Research-first paid off measurably:** live research contradicted training-data folklore multiple times (two viral CWV claims, ASA popularity score, llms.txt hype, bot-name misconceptions) — exactly the failures the prompts must prevent; the catches were converted into the agents' Currency Protocol rationale.
- **Anti-superficiality as named mechanisms, not adjectives:** "don't be superficial" became checkable structure (Currency Protocol, audit-before-prescribe, evidence classes, cannot-prove ledger, hard refusals) — verifiers could audit it.
- **Invariant-based mechanical edits** (v1.1 lesson applied): conversion instructions stated the invariant to establish; zero parity findings this round vs one last round.
- **Matrix-first sequencing:** extending the canonical matrix and updating FRONTEND/BACKEND/PYTHON (source + harness copies) *before* the writers launched meant the mirror held on first audit across all 13 files.

### What Was Inefficient

- Research and matrix work were correctly parallelized, but the writer fan-out had to wait on all five research files even though ASO's writer only needed two — per-writer research gating would have shaved wall-clock time.

### Patterns Established

- Fast-decaying domains get a dated-snapshot + verify-at-time-of-use dual layer: durable procedures in the prompt, perishable facts marked "as of YYYY-MM" with a named re-verification source.
- Adversarial verifiers cross-check claims against the research corpus, not just internal consistency.

### Key Lessons

- In months-decay domains, the agent's core competence is the evidence discipline, not the facts — encode the protocol, date the facts.
- User quality constraints ("not superficial") must be translated into named, auditable mechanisms before writing begins.

### Cost Observations

- Sessions: same session as v1.0/v1.1
- Agent fleet: 17 subagent runs (5 research + 3 write + 3 verify + 3 convert + 3 parity), ~0.83M subagent tokens for write/convert workflows plus research
- Notable: research agents WebSearch-heavy but produced reusable, evidence-classed corpora that will outlive this milestone

## Milestone: v2.1 — Platform Agents & Final Packaging

**Shipped:** 2026-07-08
**Phases:** 2 | **Plans:** 3

### What Was Built

Roster completed under a hard end-of-access deadline: AGENT_DEVOPS/MOBILE/SECURITY (research-embedded writers), matrix I-37…I-52 (16-file mirror), harness at 16 subagents, README packaging, suite-wide final QA.

### What Worked

- **Research embedded in writers** (deadline adaptation): instead of a separate research fan-out, each writer ran focused live verification then wrote — halved wall-clock with no measured quality loss (verifiers cross-checked prompts against the notes; zero findings).
- **Launch-longest-first ordering:** the writer workflow launched before any bookkeeping; matrix edits, README, and GSD records were done in its shadow. Near-zero idle time.
- **Pattern reuse at speed:** third run of the write→verify and convert→parity pipelines executed flawlessly under time pressure because the contracts (six sections, verbatim rows, invariant-based conversion) were already proven.

### What Was Inefficient

- A shell working-directory reset caused one command batch to run against the wrong repo (caught immediately via git status; stray dirs removed). Lesson: after any session interruption, re-anchor with `pwd` before compound commands.

### Key Lessons

- Deadline pressure is absorbed by structure, not by cutting verification: the fixed contracts let speed come from parallelism while QA stayed at full strength.
- Embedded research is the right shape when domains are moderately perishable and writer count is small; separate fan-out remains right for high-perishability domains needing depth (v2.0).

### Cost Observations

- Sessions: same session as v1.0–v2.0
- Agent fleet: 12 subagent runs (3 research-embedded writers + 3 verifiers + 3 converters + 3 parity), ~0.72M subagent tokens

## Milestone: v2.2 — Public Release

**Shipped:** 2026-07-08
**Phases:** 1 | **Plans:** 1

### What Was Built

GitHub product infrastructure: MIT license, product README, CONTRIBUTING, CHANGELOG, issue/PR templates, and `scripts/validate_suite.py` wired into GitHub Actions — the suite's manually-proven invariants became a deterministic CI gate.

### What Worked

- **Verification-by-execution:** instead of another LLM review pass, the release's quality gate was writing the validator and making it pass — it immediately caught a real edge (generated CLAUDE.md quoting a forbidden phrase), proving both the tool and the exclusion rationale.
- **Invariants designed earlier paid out:** because mirror/parity/section rules were kept mechanical from v1.0 on, encoding them as ~200 lines of Python was trivial.

### Key Lessons

- A prompt suite becomes maintainable open source the moment its consistency rules are executable; documentation-only rules decay with contributor turnover.

### Cost Observations

- Sessions: same session; no subagents — authored and tested inline (validator run replaced agent verification).

## Cross-Milestone Trends

| Metric | v1.0 | v1.1 | v2.0 | v2.1 | v2.2 |
|--------|------|------|------|------|------|
| Phases / plans | 3 / 6 | 1 / 2 | 1 / 3 | 2 / 3 | 1 / 1 |
| Requirements shipped | 22/22 | 5/5 | 8/8 | 9/9 | 7/7 |
| QA findings surviving to delivery | 0 | 0 (1 caught pre-delivery) | 0 | 0 | 0 |
| Sessions | 1 | same session | same session | same session | same session |

*Updated after each milestone completion.*
