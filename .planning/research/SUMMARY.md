# Research Summary: Multi-Agent LLM System-Prompt Suites

**Synthesized:** 2026-07-07 from STACK.md, FEATURES.md, ARCHITECTURE.md, PITFALLS.md
**Domain:** Documentation — 12 Markdown files executed as system prompts by a context-free successor model
**Overall confidence:** HIGH

## Key Findings

**Stack (format conventions):** Markdown H2 sections in imperative/directive second-person voice; classify-first decision trees instead of prose rules; structured output contracts with named fields; version-agnostic phrasing with "verify current docs" directives instead of hardcoded versions; right-altitude instructions (procedures and thresholds, not micro-rules or vague principles).

**Table stakes (prompt misbehaves without):** explicit role with NEGATIVE scope boundaries; named refusal/routing targets; output contract; ordered methodology; checkable quality gate; interfaces conformant to a shared canonical matrix.

**Differentiators:** 2–4 canonical worked examples (incl. one edge case); calibrated numeric decision thresholds marked as defaults; failure-mode catalogs with detection signals; assumption-logging protocol; rationale ("because Y") attached to rules; distilled north-star directive.

**Anti-features:** persona/motivational fluff; hardcoded version numbers or benchmarks; redundant restatement across files (breeds contradiction); monolithic mega-prompts; vague guidance without an actionable signal.

**Architecture:** Coordinator/specialist pattern with explicit handoff envelopes (context, decisions, assumptions, open questions, acceptance criteria); activation ordering as a dependency DAG with risk-first override; conflict resolution by evidence adjudication with recorded verdicts and revisit triggers. The canonical shared interface matrix must be authored centrally — INTERFACES sections in specialist prompts are projections of it.

**Top pitfall (single highest-value QA gate):** interface-matrix drift — agent A claims to deliver X, agent B expects Y — fails silently and breaks the whole suite. Second: stale version-specific facts. Third: prompts that describe instead of direct (unexecutable by a different model).

## Implications Applied

- The canonical interface matrix lives in ORCHESTRATOR.md §1 and is injected verbatim into each agent prompt's INTERFACES section; a literal cross-audit is the mandatory QA gate (QUAL-01).
- Every agent file follows the 6-section contract (ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES, QUALITY GATE) with directive voice and no placeholders (QUAL-02).
- Version-fact freshness handled by writing prompts version-agnostically and embedding verify-at-time-of-use directives.

*Note: the research synthesizer agent produced this synthesis; its direct file write was blocked by subagent policy, so the orchestrator persisted this document from the synthesis output.*
