# Roadmap: Fable Handoff — Methodology & Agent Infrastructure

## Milestones

- ✅ **v1.0 Handoff Suite** — Phases 1-3 (shipped 2026-07-07)
- ✅ **v1.1 Executable Harness** — Phase 4 (shipped 2026-07-07)
- 🚧 **v2.0 Search Visibility Agents** — Phase 5 (in progress; scope changed by user from EXT-01 to SEO/GEO/ASO sub-team)
- 📋 **v2.1 Extensions** — not yet planned (candidates: DevOps, Mobile, Security agent prompts)

## Phases

<details>
<summary>✅ v1.0 Handoff Suite (Phases 1-3) — SHIPPED 2026-07-07</summary>

- [x] Phase 1: Methodology Document (1/1 plans) — completed 2026-07-07
- [x] Phase 2: Agent System Prompts (3/3 plans) — completed 2026-07-07
- [x] Phase 3: Orchestration & Consistency Verification (2/2 plans) — completed 2026-07-07

Full details: `.planning/milestones/v1.0-ROADMAP.md`

</details>

<details>
<summary>✅ v1.1 Executable Harness (Phase 4) — SHIPPED 2026-07-07</summary>

- [x] Phase 4: Claude Code Harness (2/2 plans) — completed 2026-07-07

Full details: `.planning/milestones/v1.1-ROADMAP.md`

</details>

### 🚧 v2.0 Search Visibility Agents (In Progress)

- [ ] **Phase 5: Search Visibility Agents** - SEO/GEO/ASO specialist sub-team: current-research base, three six-section agent prompts, matrix extension with 13-file mirror consistency, harness integration

**Phase 5 Details**
**Goal**: The team can plan and implement evidence-based search visibility (organic search, AI answer engines, app stores) with the same rigor as the existing ten domains — no superficial analysis, current-source verification built into the prompts.
**Depends on**: Phase 4 (harness conventions), Phase 3 (matrix single-source-of-truth rule)
**Requirements**: SRCH-01..08
**Success Criteria** (what must be TRUE):
  1. Dated, sourced 2026 research snapshots exist for SEO, GEO, ASO, measurement/tooling, and code patterns (SRCH-01)
  2. AGENT_SEO.md, AGENT_GEO.md, AGENT_ASO.md exist with all 6 mandatory sections, Currency Protocol, audit-before-prescribe, evidence-classed outputs (SRCH-02..04)
  3. Matrix extended and mirror-consistent across all 13 agent files including updated FRONTEND/BACKEND/PYTHON sections (SRCH-05, SRCH-06)
  4. fable-seo/geo/aso subagents parity-verified; SKILL.md + HARNESS.md rosters updated (SRCH-07)
  5. QA scans (placeholders, leakage, mirror, YAML) pass with zero surviving findings (SRCH-08)

Plans:
- [ ] 05-01: Current research fan-out (5 researchers, live web) → `.planning/research/v2/`
- [ ] 05-02: Matrix extension + three agent prompts (writers + adversarial verifiers) + existing-file interface updates
- [ ] 05-03: Harness conversion + roster updates + full QA + milestone close

## Progress

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 1. Methodology Document | v1.0 | 1/1 | Complete | 2026-07-07 |
| 2. Agent System Prompts | v1.0 | 3/3 | Complete | 2026-07-07 |
| 3. Orchestration & Consistency Verification | v1.0 | 2/2 | Complete | 2026-07-07 |
| 4. Claude Code Harness | v1.1 | 2/2 | Complete | 2026-07-07 |
| 5. Search Visibility Agents | v2.0 | 0/3 | In progress | - |
