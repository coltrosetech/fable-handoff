# Requirements: Fable Handoff — Methodology & Agent Infrastructure

**Defined:** 2026-07-07
**Core Value:** Any capable LLM, given only these documents, can plan and execute software projects indistinguishably from Fable 5's working style.

## v1 Requirements

### Methodology (FABLE_METHODOLOGY.md)

- [x] **METH-01**: Document contains the exact ordered steps followed when starting a project (requirements analysis, scoping, architecture decisions, risk-first ordering)
- [x] **METH-02**: Document contains planning decision criteria (when/how to decompose work, prototype-first vs architect-first, trade-off evaluation framework)
- [x] **METH-03**: Document contains coding principles (file/folder structuring, error-handling philosophy, iterative development loop, testing/validation habits)
- [x] **METH-04**: Document contains behavior under uncertainty (assume vs ask, with the exact threshold that decides between the two)
- [x] **METH-05**: Document contains a distilled 300–500 word "Working Style Directive" pasteable into another model's system prompt

### Agent Prompts (10 files)

- [x] **AGNT-01**: AGENT_FRONTEND.md — React/Next.js, state management, UI architecture — all 6 mandatory sections
- [x] **AGNT-02**: AGENT_BACKEND.md — API design, auth, business logic — all 6 mandatory sections
- [x] **AGNT-03**: AGENT_DATABASE.md — schema design, indexing, migration strategy — all 6 mandatory sections
- [x] **AGNT-04**: AGENT_MICROSERVICES.md — service boundaries, communication patterns, orchestration — all 6 mandatory sections
- [x] **AGNT-05**: AGENT_BUFFER.md — queue management, backpressure, frame/data buffering — all 6 mandatory sections
- [x] **AGNT-06**: AGENT_PYTHON.md — general Python development, package structure, performance — all 6 mandatory sections
- [x] **AGNT-07**: AGENT_YOLO.md — model selection, training, fine-tuning, inference optimization — all 6 mandatory sections
- [x] **AGNT-08**: AGENT_DEEPSTREAM.md — pipeline design, GStreamer elements, GPU optimization — all 6 mandatory sections
- [x] **AGNT-09**: AGENT_BOTSORT.md — tracking parameters, ReID integration, ID management — all 6 mandatory sections
- [x] **AGNT-10**: AGENT_IMAGEPROC.md — OpenCV, preprocessing, augmentation, calibration — all 6 mandatory sections

*Mandatory sections per agent file: ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES WITH OTHER AGENTS, QUALITY GATE.*

### Orchestration (ORCHESTRATOR.md)

- [x] **ORCH-01**: Activation order of agents for a new project request, with a worked example
- [x] **ORCH-02**: Standard structured handoff template for passing data/decisions between agents
- [x] **ORCH-03**: Conflict-resolution mechanism with a worked example (e.g., Backend vs Microservices disagreement)
- [x] **ORCH-04**: Complete COORDINATOR system prompt that runs the whole agent team

### Quality

- [x] **QUAL-01**: Cross-agent interfaces are mutually consistent (every claimed delivery matches a claimed receipt on the other side)
- [x] **QUAL-02**: Every document is self-contained/context-free, in directive English, with no placeholder abbreviations ("similar to above", "etc." as a section substitute)
- [x] **QUAL-03**: Final completion checklist printed with explicit DONE/NOT DONE per item

## v2 Requirements

### Extensions

- **EXT-01**: Additional agent prompts (DevOps, Mobile, Security) following the same template
- **EXT-02**: Executable orchestration harness (e.g., Claude Code subagent definitions in .claude/agents/) generated from these prompts

## Out of Scope

| Feature | Reason |
|---------|--------|
| Executable orchestration code | Spec asks for documents/system prompts only |
| Agents beyond the fixed roster of 10 | Spec fixes the roster; extensions tracked as v2 |
| Project-specific content from existing user projects | Documents must be reusable and context-free |
| Hardcoded framework version numbers as truth claims | Prompts must outlive knowledge cutoffs; use verify-current-docs directives |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| METH-01 | Phase 1 | Complete |
| METH-02 | Phase 1 | Complete |
| METH-03 | Phase 1 | Complete |
| METH-04 | Phase 1 | Complete |
| METH-05 | Phase 1 | Complete |
| AGNT-01 | Phase 2 | Complete |
| AGNT-02 | Phase 2 | Complete |
| AGNT-03 | Phase 2 | Complete |
| AGNT-04 | Phase 2 | Complete |
| AGNT-05 | Phase 2 | Complete |
| AGNT-06 | Phase 2 | Complete |
| AGNT-07 | Phase 2 | Complete |
| AGNT-08 | Phase 2 | Complete |
| AGNT-09 | Phase 2 | Complete |
| AGNT-10 | Phase 2 | Complete |
| ORCH-01 | Phase 3 | Complete |
| ORCH-02 | Phase 3 | Complete |
| ORCH-03 | Phase 3 | Complete |
| ORCH-04 | Phase 3 | Complete |
| QUAL-01 | Phase 3 | Complete |
| QUAL-02 | Phase 3 | Complete |
| QUAL-03 | Phase 3 | Complete |

**Coverage:**
- v1 requirements: 22 total
- Mapped to phases: 22
- Unmapped: 0 ✓

---
*Requirements defined: 2026-07-07*
*Last updated: 2026-07-07 after Phase 3 completion — all 22 requirements delivered and verified*
