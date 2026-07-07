# Milestones

## v2.2 Public Release (Shipped: 2026-07-08)

**Phases completed:** 1 phase (Phase 8), 1 plan

**Delivered:** The suite as a public GitHub product: MIT license, product README (badges, contributing/license links), CONTRIBUTING.md (matrix-first/mirror/parity/durability rules + new-agent recipe), CHANGELOG.md, community issue/PR templates, and — the centerpiece — `scripts/validate_suite.py` turning the suite's invariants into a CI gate (GitHub Actions on every push/PR).

**Key accomplishments:**

- The validator deterministically re-proves in one command what the session proved with ~60 agent audits: 16 agents, 52 canonical interfaces mirrored, six-section contract, harness frontmatter + body parity from `## ROLE` onward, hygiene clean — external contributions can no longer silently break consistency
- First real catch on first run: generated CLAUDE.md legitimately *quotes* a forbidden placeholder phrase — scoped exclusion added with rationale in-code
- Pre-publish audit: no secrets/keys in tracked files or history; git identity matches the GitHub account
- Published to GitHub with full history and all tags

**Stats:**
- Requirements: 7/7 v2.2 complete (REL-01..07)
- Timeline: 2026-07-08, same session

**Archived:**
- `.planning/milestones/v2.2-ROADMAP.md`
- `.planning/milestones/v2.2-REQUIREMENTS.md`

---

## v2.1 Platform Agents & Final Packaging (Shipped: 2026-07-08)

**Phases completed:** 2 phases (6-7), 3 plans (executed inline under the end-of-access deadline; user directive: everything remaining, highest quality, zero sloppiness)

**Delivered:** The roster completed with the platform sub-team — AGENT_DEVOPS.md (244 lines), AGENT_MOBILE.md (255), AGENT_SECURITY.md (340) — with embedded live research (`.planning/research/v3/`); canonical matrix extended I-37…I-52 with 16-file mirror consistency; harness grown to 16 subagents; README.md packaging; suite-wide final QA.

**Key accomplishments:**

- Writers ran their own focused live verification before writing (K8s/GitOps/OTel/secrets-tooling state; RN/Expo + OTA store-policy boundaries; OWASP web/API/LLM revisions + supply-chain patterns) — dated notes with evidence classes in `.planning/research/v3/`
- Currency Protocol + audit-before-prescribe extended to all three; domain hard refusals: no deploy without tested rollback (DEVOPS), no screen without defined offline behavior (MOBILE), no absolute "secure" sign-off — residual-risk statements only (SECURITY)
- Matrix I-37…I-52 wired the new agents into BACKEND/FRONTEND/MICROSERVICES/DEEPSTREAM/ASO (source + harness copies), including the GPU-host loop (DEEPSTREAM↔DEVOPS I-46/I-47) and the mobile-store loop (MOBILE↔ASO I-50/I-51) that closes ASO's previously one-sided store interface
- Zero findings across 3 adversarial prompt audits and 3 parity audits; deterministic sweep: 52 interfaces all mirrored in exactly their two endpoint files, 17/17 harness YAML valid, zero stale references
- README.md ships the suite as a product: two-layer architecture, 16-agent roster by sub-team, quick start, design guarantees, editing rules

**Stats:**

- Requirements: 9/9 v2.1 complete (PLAT-01..06, PACK-01..03)
- Timeline: same session (completed 2026-07-08, minutes after v2.0)
- Production: 3 research-embedded writers + 3 adversarial verifiers + 3 converters + 3 parity verifiers; matrix extension, README, and roster updates authored directly by the orchestrating session

**Archived:**

- `.planning/milestones/v2.1-ROADMAP.md`
- `.planning/milestones/v2.1-REQUIREMENTS.md`

---

## v2.0 Search Visibility Agents (Shipped: 2026-07-07)

**Phases completed:** 1 phase (Phase 5), 3 plans (executed inline; user-directed scope: evidence-based SEO/GEO/ASO system, explicitly non-superficial)

**Delivered:** A search-visibility specialist sub-team — AGENT_SEO.md (388 lines), AGENT_GEO.md (265), AGENT_ASO.md (272) — grounded in five live-researched, evidence-classed 2026 snapshots; canonical matrix extended I-28…I-36 with 13-file mirror consistency; harness grown to 13 subagents + updated `/fable-team` coordinator.

**Key accomplishments:**

- Five dated research snapshots (`.planning/research/v2/`: SEO, GEO, ASO, MEASUREMENT, CODE-PATTERNS) produced via live web research with [OFFICIAL]/[STUDY]/[INDUSTRY]/[SPECULATION] evidence classes — including catches that prove the method (two viral SEO folklore claims contradicted by official docs; ASA popularity-score break; llms.txt reality check; "no major AI crawler renders JS" as the load-bearing invariant)
- Anti-superficiality engineered into the prompts as named mechanisms: **Currency Protocol** (live-source verification + evidence-class tagging + dating, per agent) and **Audit-before-prescribe** (ordered current-state audit mandatory before any recommendation; generic advice declared a defect)
- Honesty constraints as hard refusals: never promise rankings (SEO), never treat single-run AI-visibility checks as evidence (GEO), never present modeled keyword volumes as store truth (ASO); shared "cannot prove" ledger from measurement research
- Canonical matrix extended (I-28…I-36: SEO↔FRONTEND/BACKEND/GEO, GEO↔FRONTEND, ASO↔BACKEND; SEO added to PYTHON's I-24/I-25 sets) — mirrored across sources AND harness copies; wave activation updated (SEO Wave 2, GEO Wave 3, ASO parallel)
- All three prompts passed adversarial verification (research cross-check included) with zero findings; harness parity conversion zero findings (invariant-based instruction, applying the v1.1 retrospective lesson)

**Stats:**

- Requirements: 8/8 v2.0 complete (SRCH-01..08)
- Timeline: same day (2026-07-07)
- Production: 5 researchers + 3 writers + 3 adversarial verifiers + 3 converters + 3 parity verifiers (orchestrated); matrix extension and roster updates authored directly by the orchestrating session

**Archived:**

- `.planning/milestones/v2.0-ROADMAP.md`
- `.planning/milestones/v2.0-REQUIREMENTS.md`

---

## v1.1 Executable Harness (Shipped: 2026-07-07)

**Phases completed:** 1 phase (Phase 4), 2 plans (executed inline in the same session as v1.0)

**Delivered:** The v1.0 prompt suite became directly executable in Claude Code: 10 project subagents (`.claude/agents/fable-*.md`), the `/fable-team` coordinator skill (`.claude/skills/fable-team/SKILL.md`), and HARNESS.md usage guide — all derived from the v1.0 source documents with verified content parity.

**Key accomplishments:**

- 10 subagent definitions generated by parallel converter agents, each diff-audited by an independent parity verifier: bodies byte-identical to their AGENT_*.md sources except frontmatter and the preamble path adaptation (1 finding — a leftover "same directory" reference in fable-deepstream — caught by the auditor and fixed)
- `/fable-team` skill turns the main session into COORDINATOR: Wave 0 intake, wave-based parallel delegation to fable-* subagents, handoff-envelope enforcement, evidence-based conflict adjudication, completion verification
- Deterministic validation across all 11 harness files: YAML frontmatter parse (unique kebab-case names, single-line delegation descriptions, no extra keys), zero stale references, six sections intact in all subagent bodies
- HARNESS.md documents the two-layer design (canonical source documents vs derived harness), installation into other projects, and the no-fork regeneration rule

**Stats:**

- Requirements: 5/5 v1.1 complete (HARN-01..05)
- Timeline: same session as v1.0 (2026-07-07)
- Production: 10 converters + 10 parity verifiers (orchestrated); SKILL.md and HARNESS.md authored directly by the orchestrating session

**Archived:**

- `.planning/milestones/v1.1-ROADMAP.md`
- `.planning/milestones/v1.1-REQUIREMENTS.md`

---

## v1.0 Handoff Suite (Shipped: 2026-07-07)

**Phases completed:** 3 phases, 6 plans (executed inline in a single session per the "access ends today" spec; no phase directories — see `feat(phase-*)` commits in git history)

**Delivered:** 12 self-contained Markdown deliverables (2,952 lines) externalizing the Fable 5 methodology into a reusable multi-agent prompt suite: FABLE_METHODOLOGY.md, 10 AGENT_*.md specialist system prompts, ORCHESTRATOR.md with canonical interface matrix + COORDINATOR prompt.

**Key accomplishments:**

- FABLE_METHODOLOGY.md — full methodology externalization: 10-step project initiation protocol, planning decision criteria (reversibility × cost grid, prototype-vs-architect threshold), coding principles (fail-fast/degrade-graceful), exact assume-vs-ask threshold, 371-word paste-ready Working Style Directive
- 10 specialist agent system prompts (200–303 lines each), every one with the six mandatory sections (ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES WITH OTHER AGENTS, QUALITY GATE), produced by parallel writer agents and each passed by an independent adversarial auditor with zero findings
- ORCHESTRATOR.md — canonical interface matrix (I-01…I-27, single source of truth), wave-based activation order with SiteWatch worked example, handoff envelope with filled YOLO→DEEPSTREAM example, evidence-based conflict protocol with Backend-vs-Microservices worked example, complete COORDINATOR system prompt
- Interface consistency proven twice: per-file literal diffs against the matrix (10 auditors) + deterministic ID-mirror scan (all 27 interfaces appear in exactly their two endpoint files)
- All prompts version-durable: no hardcoded framework versions; "verify current docs" directives throughout (per Anthropic guidance fetched 2026-07-07)

**Stats:**

- Requirements: 22/22 v1 complete (METH-01..05, AGNT-01..10, ORCH-01..04, QUAL-01..03)
- Timeline: 1 day (2026-07-07, single session)
- Production: 4 research agents + 1 synthesizer + 1 roadmapper + 10 writers + 10 verifiers (orchestrated); FABLE_METHODOLOGY.md and ORCHESTRATOR.md authored directly by the orchestrating session

**Archived:**

- `.planning/milestones/v1.0-ROADMAP.md`
- `.planning/milestones/v1.0-REQUIREMENTS.md`

---
