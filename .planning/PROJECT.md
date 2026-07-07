# Fable Handoff — Methodology & Agent Infrastructure

## What This Is

A knowledge-transfer artifact set that externalizes Claude Fable 5's planning methodology, reasoning style, and project-execution approach into standalone documents and agent system prompts. The consumer is a successor model (Claude Opus) that must continue working exactly the way Fable 5 does — on web, distributed-systems, and vision-AI projects — with zero context about the conversation that produced these documents.

## Core Value

Any capable LLM, given only these documents, can plan and execute software projects indistinguishably from Fable 5's working style — same risk-first ordering, same decision criteria, same quality gates.

## Requirements

### Validated

- ✓ FABLE_METHODOLOGY.md documents the full working methodology (project-start steps, planning criteria, coding principles, uncertainty behavior, distilled directive) — Phase 1
- ✓ 10 standalone agent system prompts (Frontend, Backend, Database, Microservices, Buffer, Python, YOLO, DeepStream, BotSORT, Image Processing), each with 6 mandatory sections — Phase 2
- ✓ ORCHESTRATOR.md defines activation order, handoff format, conflict resolution, and a complete COORDINATOR system prompt — Phase 3
- ✓ Cross-agent interfaces are mutually consistent (every delivery has a matching receipt; 27 interfaces, deterministic mirror scan + 10 independent audits) — Phase 3
- ✓ Every document is self-contained and context-free (leakage/placeholder scans clean) — Phase 3
- ✓ Executable Claude Code harness: project subagents in `.claude/agents/` + `/fable-team` coordinator skill + HARNESS.md usage guide, content parity to source documents diff-verified — v1.1
- ✓ Search-visibility sub-team: AGENT_SEO/GEO/ASO to the six-section contract, grounded in five dated 2026 live-research snapshots, matrix-integrated (I-28…I-36, 13-file mirror consistency), harness-executable, with Currency Protocol + audit-before-prescribe + evidence-classed recommendations enforced in the prompts — v2.0
- ✓ Platform sub-team: AGENT_DEVOPS/MOBILE/SECURITY with embedded live research (v3 notes), matrix I-37…I-52 (16-file mirror), harness = 16 subagents, README packaging, suite-wide final QA zero findings — v2.1
- ✓ Public release: MIT license, product README, CONTRIBUTING/CHANGELOG, community templates, CI validator (`scripts/validate_suite.py` + GitHub Actions) enforcing all suite invariants, published to github.com/coltrosetech/fable-handoff with full history and tags — v2.2

### Active

(None — suite complete: 16 specialists + coordinator, v1.0 → v2.1 all shipped. Future candidates only if the portfolio demands them: Data-Engineering, QA-automation agents.)

### Out of Scope

- Executable orchestration code (scripts, CrewAI/LangGraph configs) — deliverables are prompt/documentation artifacts only
- Agent prompts for domains outside the specified 10 (e.g., DevOps, Mobile) — fixed roster per spec
- Project-specific content from the user's existing projects — documents must be reusable and context-free

## Context

- Produced under a hard handoff deadline ("access ends today") — completeness is a hard requirement, enforced by a final completion checklist
- The production process itself mirrors the deliverable: a team of specialist architects (Methodology, Web-Stack, Distributed-Systems, Vision-AI, Orchestration, QA), each owning one genre, each reviewing prior output before starting
- Consumer model may have a different knowledge cutoff — version-specific framework facts inside agent prompts must be either verified against current docs or written version-agnostically with "verify current docs" directives

## Constraints

- **Format**: Separate, clearly-labeled Markdown files; 12 deliverables with exact filenames given in the spec — spec is binding
- **Language**: Clear, directive English suitable for direct use as system prompts
- **Structure**: Every agent prompt must contain ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES WITH OTHER AGENTS, QUALITY GATE — no merging, no placeholders
- **Completeness**: "CONTINUATION REQUIRED — next: <item>" protocol if output limits hit; silent truncation is a failure condition
- **Quality**: No section may be abbreviated with "similar to above"/"etc."; QA architect must print the completion checklist with DONE/NOT DONE

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Produce deliverables in this session, not defer to phase execution | Spec mandates completion today with a hard checklist; deferring violates the contract | ✓ Good |
| Canonical interface matrix authored centrally, injected into each agent prompt | Only way to guarantee mutual consistency of receives/delivers across 10 independently-written prompts | ✓ Good — 0 interface findings across 10 independent audits |
| Version-agnostic framework guidance + "verify current docs" directives inside prompts | Prompts must outlive any single model's knowledge cutoff | ✓ Good |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-07-08 after v2.2 milestone — v1.0 through v2.2 all shipped in a single session; suite public at github.com/coltrosetech/fable-handoff*
