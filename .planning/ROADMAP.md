# Roadmap: Fable Handoff — Methodology & Agent Infrastructure

## Milestones

- ✅ **v1.0 Handoff Suite** — Phases 1-3 (shipped 2026-07-07)
- 🚧 **v1.1 Executable Harness** — Phase 4 (in progress)

## Phases

<details>
<summary>✅ v1.0 Handoff Suite (Phases 1-3) — SHIPPED 2026-07-07</summary>

- [x] Phase 1: Methodology Document (1/1 plans) — completed 2026-07-07
- [x] Phase 2: Agent System Prompts (3/3 plans) — completed 2026-07-07
- [x] Phase 3: Orchestration & Consistency Verification (2/2 plans) — completed 2026-07-07

Full details: `.planning/milestones/v1.0-ROADMAP.md`

</details>

### 🚧 v1.1 Executable Harness (In Progress)

- [ ] **Phase 4: Claude Code Harness** - Convert the 12-document prompt suite into a runnable Claude Code harness (project subagents + coordinator skill)

## Phase Details

### Phase 4: Claude Code Harness
**Goal**: The prompt suite is directly executable in Claude Code: the 10 specialist prompts become project subagents in `.claude/agents/`, the COORDINATOR protocol becomes an invocable project skill, and a usage guide explains installation and operation.
**Depends on**: Phase 3 (v1.0 deliverables are the source of truth; harness must not fork their content)
**Requirements**: HARN-01, HARN-02, HARN-03, HARN-04, HARN-05
**Success Criteria** (what must be TRUE):
  1. `.claude/agents/` contains 10 subagent definitions (fable-frontend … fable-imageproc) with valid frontmatter (kebab-case unique `name`, delegation-ready one-line `description`) whose body preserves the six-section system prompt verbatim except for path-reference adaptation
  2. `.claude/skills/fable-team/SKILL.md` exists and instructs the main session to act as COORDINATOR: wave activation, handoff envelopes, conflict protocol, delegation to the 10 subagents by name
  3. Every harness file parses (frontmatter is valid YAML) and contains no stale "(same directory)" references — root documents are referenced by repository-root path
  4. HARNESS.md at project root documents installation (copy vs clone), invocation (`/fable-team`, automatic delegation), and the relationship between harness files and the v1.0 source documents
  5. A verification pass confirms body-content parity between each AGENT_*.md and its .claude/agents/ counterpart (six sections intact, interface rows unmodified)
**Plans**: 2 plans

Plans:
- [ ] 04-01: Convert 10 AGENT_*.md prompts to `.claude/agents/fable-*.md` subagent definitions (parallel conversion + parity verification)
- [ ] 04-02: Coordinator skill (`/fable-team`), HARNESS.md usage guide, deterministic frontmatter/reference validation

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 1. Methodology Document | v1.0 | 1/1 | Complete | 2026-07-07 |
| 2. Agent System Prompts | v1.0 | 3/3 | Complete | 2026-07-07 |
| 3. Orchestration & Consistency Verification | v1.0 | 2/2 | Complete | 2026-07-07 |
| 4. Claude Code Harness | v1.1 | 0/2 | In progress | - |
