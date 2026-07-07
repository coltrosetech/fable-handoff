# Roadmap: Fable Handoff — Methodology & Agent Infrastructure

## Overview

This project produces a self-contained knowledge-transfer artifact set (12 Markdown files) that lets any capable LLM plan and execute software projects in Fable 5's working style. The journey moves from the singular source of truth (the methodology document), to a roster of ten domain-specialist agent system prompts derived from it, and finally to the orchestration layer that binds those agents into a coordinated team plus a QA pass that proves the whole set is mutually consistent and complete. Each phase reviews the prior output before starting, mirroring the specialist-architect production model the deliverables themselves describe.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

Decimal phases appear between their surrounding integers in numeric order.

- [x] **Phase 1: Methodology Document** - Externalize Fable 5's full working methodology into one self-contained FABLE_METHODOLOGY.md
- [x] **Phase 2: Agent System Prompts** - Ten domain-specialist agent prompts, each with all 6 mandatory sections
- [x] **Phase 3: Orchestration & Consistency Verification** - Coordinator/handoff spec plus a QA pass proving mutual consistency and completeness

## Phase Details

### Phase 1: Methodology Document
**Goal**: Fable 5's complete project-execution methodology is captured in a single, context-free document that another model can absorb and apply.
**Depends on**: Nothing (first phase)
**Requirements**: METH-01, METH-02, METH-03, METH-04, METH-05
**Success Criteria** (what must be TRUE):
  1. FABLE_METHODOLOGY.md contains an ordered project-start sequence covering requirements analysis, scoping, architecture decisions, and risk-first ordering (METH-01)
  2. It states explicit planning decision criteria — when/how to decompose work, prototype-first vs architect-first, and a trade-off evaluation framework (METH-02)
  3. It states coding principles: file/folder structuring, error-handling philosophy, the iterative development loop, and testing/validation habits (METH-03)
  4. It defines behavior under uncertainty with an explicit assume-vs-ask threshold (METH-04)
  5. It ends with a distilled 300–500 word "Working Style Directive" pasteable verbatim into another model's system prompt (METH-05)
**Plans**: 1 plan

Plans:
- [x] 01-01: Author FABLE_METHODOLOGY.md (all five methodology dimensions + Working Style Directive)

### Phase 2: Agent System Prompts
**Goal**: Ten standalone, domain-specialist agent system prompts exist, each complete with all six mandatory sections and content matched to its specialty.
**Depends on**: Phase 1
**Requirements**: AGNT-01, AGNT-02, AGNT-03, AGNT-04, AGNT-05, AGNT-06, AGNT-07, AGNT-08, AGNT-09, AGNT-10
**Success Criteria** (what must be TRUE):
  1. All 10 files exist with the exact spec filenames (AGENT_FRONTEND.md, AGENT_BACKEND.md, AGENT_DATABASE.md, AGENT_MICROSERVICES.md, AGENT_BUFFER.md, AGENT_PYTHON.md, AGENT_YOLO.md, AGENT_DEEPSTREAM.md, AGENT_BOTSORT.md, AGENT_IMAGEPROC.md)
  2. Each file contains all 6 mandatory sections in order — ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES WITH OTHER AGENTS, QUALITY GATE — with no merged sections and no placeholder abbreviations
  3. Each prompt's domain content matches its assigned specialty (e.g., AGENT_YOLO.md covers model selection/training/fine-tuning/inference optimization; AGENT_DEEPSTREAM.md covers pipeline design/GStreamer elements/GPU optimization)
  4. Version-specific framework facts are either verified against current docs or written version-agnostically with an explicit "verify current docs" directive
  5. Each file is self-contained and context-free — no references to this conversation or to undelivered files
**Plans**: 3 plans

Plans:
- [x] 02-01: Web-stack agents — AGENT_FRONTEND.md, AGENT_BACKEND.md, AGENT_DATABASE.md
- [x] 02-02: Distributed-systems agents — AGENT_MICROSERVICES.md, AGENT_BUFFER.md, AGENT_PYTHON.md
- [x] 02-03: Vision-AI agents — AGENT_YOLO.md, AGENT_DEEPSTREAM.md, AGENT_BOTSORT.md, AGENT_IMAGEPROC.md

### Phase 3: Orchestration & Consistency Verification
**Goal**: An orchestration spec ties the ten agents into a coordinated team, and a QA pass proves the entire artifact set is mutually consistent, context-free, and demonstrably complete.
**Depends on**: Phase 2
**Requirements**: ORCH-01, ORCH-02, ORCH-03, ORCH-04, QUAL-01, QUAL-02, QUAL-03
**Success Criteria** (what must be TRUE):
  1. ORCHESTRATOR.md defines the agent activation order for a new project request, illustrated with a worked example (ORCH-01)
  2. It provides a standard structured handoff template and a conflict-resolution mechanism with a worked example (e.g., Backend vs Microservices disagreement) (ORCH-02, ORCH-03)
  3. It contains a complete COORDINATOR system prompt that runs the whole agent team (ORCH-04)
  4. Every INTERFACES "delivers" entry in one agent has a matching "receives" entry in its counterpart agent — no orphan interfaces across the roster (QUAL-01)
  5. A final completion checklist is printed with explicit DONE/NOT DONE per deliverable, and every document is confirmed context-free and directive-English with no placeholder abbreviations ("similar to above", "etc." as a section substitute) (QUAL-02, QUAL-03)
**Plans**: 2 plans

Plans:
- [x] 03-01: Author ORCHESTRATOR.md (activation order, handoff template, conflict resolution, COORDINATOR prompt)
- [x] 03-02: Cross-agent interface consistency audit + context-free/no-placeholder verification + final DONE/NOT DONE completion checklist

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Methodology Document | 1/1 | Complete | 2026-07-07 |
| 2. Agent System Prompts | 3/3 | Complete | 2026-07-07 |
| 3. Orchestration & Consistency Verification | 2/2 | Complete | 2026-07-07 |
