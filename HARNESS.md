# HARNESS.md — Running the Fable Team in Claude Code

This repository ships in two layers:

1. **Source documents (canonical):** `FABLE_METHODOLOGY.md`, `ORCHESTRATOR.md`, and the sixteen `AGENT_*.md` system prompts at the repository root. These are runtime-agnostic — usable with any LLM harness by pasting them as system prompts.
2. **Executable harness (derived):** `.claude/agents/fable-*.md` (ten Claude Code project subagents) and `.claude/skills/fable-team/SKILL.md` (the coordinator entry point). These are generated from the source documents; the only differences are the added frontmatter and path-reference adaptation.

**Rule: the source documents are the single source of truth.** If you edit an `AGENT_*.md`, regenerate its `.claude/agents/` counterpart (frontmatter + body copy with the preamble path adaptation) — never let the two fork.

## Installation

- **Use in this repository:** nothing to install — Claude Code discovers `.claude/agents/` and `.claude/skills/` automatically when started in the repo.
- **Use in another project:** copy the `.claude/` directory plus `FABLE_METHODOLOGY.md` and `ORCHESTRATOR.md` into the target project root (the subagent preambles and the skill reference both files at the repository root). Copying the sixteen root `AGENT_*.md` files is optional but recommended for provenance.

## Usage

**Orchestrated mode (recommended for project-scale work):**

```
/fable-team <project request>
```

The main session becomes COORDINATOR: Wave-0 intake (goal sentence, constraints, ranked unknowns, MUST/SHOULD/OUT requirements), then wave-based delegation to the specialist subagents with handoff envelopes, conflict adjudication, and completion verification — the full protocol in `ORCHESTRATOR.md`.

**Direct delegation (single-domain tasks):** just describe the task; Claude Code delegates to the matching `fable-*` subagent based on its `description` frontmatter (e.g., a schema question routes to `fable-database`). You can also request an agent explicitly: "use fable-deepstream to review this pipeline config".

## Roster

| Subagent | Source document | Domain |
|---|---|---|
| fable-frontend | AGENT_FRONTEND.md | React/Next.js UI, state, rendering, accessibility |
| fable-backend | AGENT_BACKEND.md | API design, auth, business logic |
| fable-database | AGENT_DATABASE.md | Schema, indexing, migrations |
| fable-microservices | AGENT_MICROSERVICES.md | Service boundaries, communication, topology |
| fable-buffer | AGENT_BUFFER.md | Queues, backpressure, buffering |
| fable-python | AGENT_PYTHON.md | Python standards and implementation |
| fable-yolo | AGENT_YOLO.md | Detection models: selection, training, export |
| fable-deepstream | AGENT_DEEPSTREAM.md | GPU video pipelines |
| fable-botsort | AGENT_BOTSORT.md | Multi-object tracking, ReID |
| fable-imageproc | AGENT_IMAGEPROC.md | Preprocessing, augmentation, calibration, datasets |
| fable-seo | AGENT_SEO.md | Technical/on-page SEO, crawl and indexing policy, structured data, CWV budgets |
| fable-geo | AGENT_GEO.md | Generative engine optimization: AI answer-engine visibility and citations |
| fable-aso | AGENT_ASO.md | App store optimization: store search, listing experiments, ratings, attribution |
| fable-devops | AGENT_DEVOPS.md | CI/CD, containerization/orchestration, observability, secrets, GPU host provisioning |
| fable-mobile | AGENT_MOBILE.md | React Native/Expo apps: offline-first data, push/deep links, release engineering |
| fable-security | AGENT_SECURITY.md | Threat modeling, application/infrastructure security requirements, verification |

Coordinator: `/fable-team` skill (derived from the COORDINATOR prompt in `ORCHESTRATOR.md` §5).

## How the pieces interlock

- Every subagent's `INTERFACES WITH OTHER AGENTS` section is a projection of the **canonical interface matrix** in `ORCHESTRATOR.md` §1 (interfaces I-01 … I-27). Agent pairs not listed there do not exchange artifacts directly — everything else routes through the coordinator.
- Cross-agent artifacts travel in the **handoff envelope** (`ORCHESTRATOR.md` §3): HANDOFF-ID, INTERFACE, SUMMARY, PAYLOAD, DECISIONS, ASSUMPTIONS, OPEN QUESTIONS, ACCEPTANCE CRITERIA, REVISIT TRIGGERS. Receivers run the acceptance criteria before accepting.
- Disagreements between agents resolve through the **evidence-adjudication protocol** (`ORCHESTRATOR.md` §4), never by seniority or fashion.
- All agents share the working methodology in `FABLE_METHODOLOGY.md`; its §5 "Working Style Directive" is a 300–500-word distillation pasteable into any model's system prompt.

## Verification status

Generated 2026-07-07. Each subagent body was diff-verified against its source document (parity: identical except frontmatter and the preamble path adaptation); frontmatter YAML-parse-checked; interface-matrix consistency of the source documents proven by per-file literal audits plus a deterministic ID-mirror scan. See `.planning/` for the full project history (GSD).
