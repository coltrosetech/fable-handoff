# Fable Handoff — Methodology & Multi-Agent Infrastructure

[![validate-suite](https://github.com/coltrosetech/fable-handoff/actions/workflows/validate.yml/badge.svg)](https://github.com/coltrosetech/fable-handoff/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agents](https://img.shields.io/badge/agents-16%20specialists%20%2B%20coordinator-blue)](#the-roster)

A self-contained knowledge-transfer suite that externalizes a complete software-engineering methodology into **16 specialist agent system prompts + 1 coordinator protocol**, runnable directly in Claude Code or portable to any LLM harness. Produced 2026-07; every fast-decaying fact inside is dated and paired with a verify-at-time-of-use directive.

## What's inside

**Layer 1 — Canonical source documents (runtime-agnostic):**

| Document | Role |
|---|---|
| `FABLE_METHODOLOGY.md` | The working methodology: 10-step project initiation, decomposition criteria, reversibility×cost decision grid, fail-fast/degrade-graceful coding doctrine, assume-vs-ask threshold, and a 300–500-word paste-ready Working Style Directive |
| `ORCHESTRATOR.md` | Team coordination: canonical interface matrix (I-01…I-52, the single source of truth), wave-based activation order, handoff envelope, evidence-based conflict resolution, complete COORDINATOR system prompt |
| `AGENT_*.md` × 16 | Specialist system prompts, each with six mandatory sections: ROLE / METHODOLOGY / DECISION TREE / OUTPUT FORMAT / INTERFACES WITH OTHER AGENTS / QUALITY GATE |

**Layer 2 — Executable Claude Code harness (derived, parity-verified):**

- `.claude/agents/fable-*.md` — 16 project subagents (auto-discovered by Claude Code)
- `.claude/skills/fable-team/SKILL.md` — the `/fable-team` coordinator entry point
- `HARNESS.md` — installation, usage, and the no-fork regeneration rule

## The roster

| Sub-team | Agents |
|---|---|
| Web stack | FRONTEND (React/Next.js) · BACKEND (APIs, auth) · DATABASE (schema, migrations) |
| Distributed systems | MICROSERVICES (boundaries) · BUFFER (queues, backpressure) · PYTHON (standards, implementation) |
| Vision AI | YOLO (detection models) · DEEPSTREAM (GPU pipelines) · BOTSORT (tracking, ReID) · IMAGEPROC (preprocessing, calibration) |
| Search visibility | SEO (technical/on-page) · GEO (AI answer engines) · ASO (app stores) |
| Platform | DEVOPS (CI/CD, orchestration, GPU hosts) · MOBILE (React Native/Expo) · SECURITY (threat modeling, verification) |

## Quick start

```
cd fable-handoff && claude
> /fable-team <your project request>
```

The main session becomes COORDINATOR: Wave-0 intake (goal sentence, constraints, risk-ranked unknowns, MUST/SHOULD/OUT requirements), then wave-based delegation with handoff envelopes and conflict adjudication. Single-domain questions delegate automatically via each subagent's description, or explicitly: *"use fable-database to design this schema"*.

**Porting to another project:** copy `.claude/` + `FABLE_METHODOLOGY.md` + `ORCHESTRATOR.md` into the target repo root.

## Design guarantees

- **Interface consistency:** every cross-agent artifact appears in the canonical matrix and in exactly its two endpoint prompts — enforced in CI by `scripts/validate_suite.py` (matrix mirror, six-section contract, harness parity, hygiene) on every push and pull request.
- **Anti-superficiality (search/platform agents):** named **Currency Protocol** (live-source verification + `[MEASURED]/[OFFICIAL]/[STUDY]/[INDUSTRY]` evidence classes + dating) and **audit-before-prescribe** (recommendations without system-specific findings are defects) are enforced in the prompts, with domain hard refusals (no ranking promises; single-run AI-visibility checks are not evidence; no deploy without tested rollback; no absolute "secure" sign-off).
- **Version durability:** durable procedures in the decision trees; perishable facts marked "as of 2026-07" with named re-verification sources. Dated research corpora live in `.planning/research/` (v2: SEO/GEO/ASO/measurement/code-patterns; v3: DevOps/Mobile/Security).
- **Provenance:** full GSD project history in `.planning/` (milestones v1.0 → v2.1, retrospectives, requirement traceability); every deliverable adversarially verified before delivery.

## Editing rules

1. `ORCHESTRATOR.md` §1 is the single source of truth for interfaces — change it first, then update both endpoint prompts (source **and** harness copies).
2. Source `AGENT_*.md` files are canonical; regenerate `.claude/agents/` counterparts after any edit (frontmatter + preamble path adaptation only — bodies stay byte-identical from `## ROLE` onward).
3. Never leave a perishable fact undated or without a verify directive.

Run `python3 scripts/validate_suite.py` before committing — CI rejects violations. Full rules: [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing & License

Contributions welcome — start with [CONTRIBUTING.md](CONTRIBUTING.md) and the issue templates (bug report / agent-interface proposal). Release history: [CHANGELOG.md](CHANGELOG.md). Licensed under the [MIT License](LICENSE).
