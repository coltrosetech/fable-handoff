# Changelog

All notable changes to the Fable Handoff suite. Dates are release dates; the suite was produced in a single intensive session under an end-of-access deadline, with every deliverable adversarially verified before release (zero findings surviving to delivery across all milestones).

## [v2.2] — 2026-07-08 — Public Release

- MIT license, product README, CONTRIBUTING guide, community issue/PR templates
- `scripts/validate_suite.py`: deterministic CI gate enforcing the suite invariants — canonical-matrix mirror across all agents, six-section contract, harness frontmatter + body parity, placeholder/stale-reference hygiene
- GitHub Actions workflow running the validator on every push and pull request

## [v2.1] — 2026-07-08 — Platform Agents & Final Packaging

- New agents: **DEVOPS** (CI/CD, orchestration, observability, secrets, GPU host provisioning), **MOBILE** (React Native/Expo, offline-first data, push/deep links, release engineering), **SECURITY** (threat modeling, appsec/infra requirements, verification ladder)
- Canonical matrix extended I-37…I-52, including the GPU-host loop (DEEPSTREAM↔DEVOPS) and the mobile-store loop (MOBILE↔ASO)
- Writers ran embedded live research before authoring; dated notes in `.planning/research/v3/`
- Roster complete: 16 specialists + coordinator; harness at 16 subagents

## [v2.0] — 2026-07-07 — Search Visibility Agents

- New agents: **SEO**, **GEO** (generative engine optimization), **ASO** — built on five live-researched, evidence-classed 2026 snapshots (`.planning/research/v2/`)
- Anti-superficiality mechanisms introduced: **Currency Protocol** (live-source verification, `[MEASURED]/[OFFICIAL]/[STUDY]/[INDUSTRY]` evidence classes, dating) and **audit-before-prescribe**; domain hard refusals (no ranking promises; single-run AI-visibility checks are not evidence; modeled keyword volumes are not store truth)
- Canonical matrix extended I-28…I-36

## [v1.1] — 2026-07-07 — Executable Harness

- Claude Code harness: `.claude/agents/fable-*.md` subagents + `/fable-team` coordinator skill + `HARNESS.md`
- Two-layer architecture established: canonical source documents vs derived harness, with the no-fork regeneration rule and diff-based parity verification

## [v1.0] — 2026-07-07 — Handoff Suite

- `FABLE_METHODOLOGY.md`: full methodology externalization with the paste-ready Working Style Directive
- Ten specialist agent prompts (Frontend, Backend, Database, Microservices, Buffer, Python, YOLO, DeepStream, BotSORT, ImageProc), each with the six mandatory sections
- `ORCHESTRATOR.md`: canonical interface matrix (single source of truth), wave-based activation, handoff envelope, evidence-based conflict resolution, complete COORDINATOR prompt
