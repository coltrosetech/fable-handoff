# Contributing to Fable Handoff

Thanks for wanting to improve the suite. This project is unusual: the "code" is a set of agent system prompts whose value depends on **structural consistency** — so contributions are gated by a deterministic validator, not by taste alone.

## The three architecture rules

1. **Matrix first.** `ORCHESTRATOR.md` §1 (the Canonical Interface Matrix) is the single source of truth for everything agents exchange. To add or change an interface: edit the matrix row first, then update the `INTERFACES WITH OTHER AGENTS` section of **both** endpoint agents. Every interface must appear in exactly its two endpoint prompts — the validator enforces this mirror.
2. **Source is canonical, harness is derived.** `AGENT_*.md` files at the root are the truth; `.claude/agents/fable-*.md` are generated copies (frontmatter + a preamble path adaptation — nothing else may differ). After editing any `AGENT_*.md`, apply the identical edit to its harness counterpart. The validator diff-checks body parity from `## ROLE` onward.
3. **Durable procedures, dated facts.** Decision trees encode conditions and procedures that survive version churn. Any perishable fact (version numbers, tool names, platform policies, thresholds) must be dated ("as of YYYY-MM") and paired with a named re-verification source. Undated perishable facts are rejected in review.

## Before you open a PR

```bash
pip install pyyaml
python3 scripts/validate_suite.py
```

The validator must print `PASS`. It checks: matrix mirror across all agents, the six-section contract (`ROLE / METHODOLOGY / DECISION TREE / OUTPUT FORMAT / INTERFACES WITH OTHER AGENTS / QUALITY GATE`, exact order), harness frontmatter and body parity, and hygiene (no placeholder filler, no stale path references). CI runs the same script on every PR.

## Adding a new agent

1. Propose it via an issue first (template: *Agent / interface proposal*) — the roster grows only when a domain can't be routed to an existing agent.
2. Add matrix rows in `ORCHESTRATOR.md` §1 (new `I-xx` IDs, both directions thought through), plus roster-table rows in `ORCHESTRATOR.md`, `HARNESS.md`, and `.claude/skills/fable-team/SKILL.md`.
3. Write `AGENT_<NAME>.md` with all six sections. Study two existing prompts first (e.g. `AGENT_BUFFER.md` for shape, `AGENT_SEO.md` for the Currency Protocol / audit-before-prescribe pattern used in fast-decaying domains).
4. Update the `INTERFACES` sections of every counterpart agent (source **and** harness copies).
5. Create `.claude/agents/fable-<name>.md` (frontmatter: `name` + one-line delegation-ready `description`; body identical from `## ROLE` onward, preamble pointing to the repository root).
6. Run the validator; open the PR with the checklist filled.

## Style expectations

- Directive second person ("You are…", "Do X because Y"), self-contained, no references to any external conversation or private project.
- Attach the *why* to non-obvious rules; give concrete defaults marked "default — calibrate/verify".
- No filler: every line should change the executing model's behavior. Write sections in full — the validator rejects placeholder shortcuts.

## Scope of review

PRs are reviewed for: validator pass, matrix coherence (does the new flow really belong between those two agents, or should it route through the COORDINATOR?), domain accuracy with evidence, and durability of phrasing. "Works in my prompt window" is not sufficient evidence for domain claims — cite sources or measurements, dated.
