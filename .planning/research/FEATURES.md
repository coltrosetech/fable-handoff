# Feature Research

**Domain:** Multi-agent LLM system-prompt suites / AI-agent knowledge-transfer documentation (12 Markdown deliverables consumed by a Claude-class model as literal system prompts)
**Researched:** 2026-07-07
**Confidence:** HIGH

> "Features" here = **content elements of agent prompts and the methodology handbook**, not software features. Each is graded by whether the *consuming model* misbehaves without it. Categories map to the six mandatory sections (ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES, QUALITY GATE) plus suite-level structure.

---

## Feature Landscape

### Table Stakes (the consuming model misbehaves without these)

Omit any of these and the model produces scope bleed, unparseable handoffs, or unverifiable work. Users don't praise their presence; they break without them.

| Feature | Why it matters *for LLM consumption* | Section | Complexity | Notes |
|---------|--------------------------------------|---------|------------|-------|
| **Explicit role + scope boundaries** (what I own AND what I explicitly do NOT own) | Role/persona in a system prompt measurably boosts domain performance and anchors attention; the negative boundary is what actually prevents an agent from wandering into a sibling's lane | ROLE | LOW | State the "not-mine" list explicitly — models default to being maximally helpful and will attempt everything unless told to stop |
| **Refusal / routing rules** ("if the task is X → hand off to agent Y") | Without a named target the model hallucinates out-of-scope work instead of routing; "be helpful" overrides silent scope limits | ROLE / INTERFACES | LOW | Must name the *specific* receiving agent, not "another agent" |
| **Output contract / schema** (exact structure, field names, delimiters) | LLMs need a concrete target; vague output → inconsistent, unparseable artifacts that the next agent can't consume | OUTPUT FORMAT | MEDIUM | This is the load-bearing contract of the whole suite — downstream agents parse it |
| **Decision tree as explicit branches** (classify-first, then per-branch instructions) | An explicit tree beats a prose rule-list: it removes "ambiguous decision points about which path to take," the #1 agent failure mode | DECISION TREE | MEDIUM | Format: "First classify into [A,B,C]. Then follow the branch:" — not a bulleted list of rules |
| **Ordered methodology / procedure** (numbered steps, not vibes) | Reproducibility: the point of the handoff is that a successor executes *the same way*; unordered guidance yields divergent behavior | METHODOLOGY | MEDIUM | Steps must be sequenced (risk-first ordering is the project's north star) |
| **Self-check / quality-gate checklist** (concrete, checkable items) | Counters *instruction attenuation* — the model claiming it "verified" without verifying. A checkable gate forces a real verification pass | QUALITY GATE | LOW | Each item must be objectively checkable (DONE/NOT DONE), not aspirational |
| **Interfaces: receives + delivers** (from-whom / to-whom, in what format) | Multi-agent systems fail mostly at coordination seams; every delivery needs a matching receipt or work is dropped or duplicated | INTERFACES | MEDIUM | **Requires the canonical shared matrix** (see Dependencies) |
| **Structured section formatting** (XML tags or Markdown headers) | Improves the model's parseability and section-level attention; Anthropic's own production prompts wrap every concern in tagged sections | all | LOW | Consistent section names across all 10 prompts so the coordinator can address them uniformly |
| **"Right-altitude" instructions** (specific enough to guide, general enough to transfer) | The core calibration: too rigid → brittle; too vague → false-shared-context failures | all | HIGH | This is a *writing discipline*, not a section — hardest table stake to hit |

### Differentiators (adequate → excellent)

Not required for a working prompt, but these separate a suite a successor model can *trust* from one it merely tolerates.

| Feature | Value proposition *for LLM consumption* | Section | Complexity | Notes |
|---------|-----------------------------------------|---------|------------|-------|
| **Worked examples** (2–4 canonical, incl. ≥1 edge case) | "Examples are pictures worth a thousand words" — they calibrate behavior more than any volume of prose instruction | METHODOLOGY / OUTPUT | MEDIUM | Diverse *canonical* examples, NOT an exhaustive edge-case dump (that's an anti-feature) |
| **Calibrated decision thresholds** (numeric/criteria-based, e.g. "escalate if confidence < X" or "split if > N components") | Removes ambiguity exactly at branch points where models drift; turns a soft judgment into a crisp trigger | DECISION TREE | MEDIUM | Thresholds must be defensible, not arbitrary — annotate the *why* |
| **Failure-mode catalog** (known domain pitfalls + prevention + detection signal) | Pre-loads the model with domain traps it would otherwise rediscover by failing; especially high-value for the vision-AI agents | METHODOLOGY | MEDIUM | Pair each pitfall with a "detection signal" so the model can self-diagnose |
| **Assumption-logging protocol** (state assumptions explicitly; carry them in the handoff) | Directly counters hallucination + prompt *underspecification*: the model surfaces the gap instead of silently inventing a value | METHODOLOGY / INTERFACES | LOW | Logged assumptions should travel with the delivered artifact so the receiver can challenge them |
| **Uncertainty / confidence behavior** ("flag LOW confidence," "say I don't know," "verify before asserting") | Counters sycophancy and confident-wrong output; makes the model's epistemic state legible | METHODOLOGY | LOW | Mirrors the project's own research discipline (verify-before-assert) |
| **Distilled directive / north-star principle** (one memorable rule that generalizes) | A single strong heuristic (e.g. "order work risk-first") generalizes to unseen cases better than 20 specific rules | ROLE / METHODOLOGY | LOW | The "if you remember one thing" line — high leverage, low cost |
| **Rationale annotations on rules** ("do X *because* Y") | The *why* lets the model generalize the rule to situations the rule didn't anticipate; rules without reasons don't transfer | all | LOW | Especially important for decision-tree branches |
| **Contrastive anti-examples** ("do NOT do this → do this instead") | Boundaries sharpen when the model sees the wrong output next to the right one | OUTPUT / METHODOLOGY | MEDIUM | Use sparingly; one strong contrast beats five weak ones |
| **Version-agnostic guidance + "verify current docs" directive** | The successor model has a different knowledge cutoff; hardcoded facts rot, but a directive to verify survives | all | LOW | Project constraint makes this near-mandatory; graded as differentiator because it's about *how* facts are written |
| **Explicit escalation / handoff triggers** (the exact condition that fires a handoff) | Decentralized handoff only works if each agent knows the precise condition to transfer control | DECISION TREE / INTERFACES | MEDIUM | "When you encounter X, stop and hand to Y with payload Z" |
| **Shared glossary of canonical terms** (suite-wide) | Guarantees "component," "interface," "schema" mean the same thing to every agent — prevents semantic drift across independently-written prompts | suite-level | LOW | Lives centrally, referenced by each prompt |

### Anti-Features (deliberately exclude — with reasons)

Each seems helpful but degrades an LLM's behavior or maintainability.

| Feature | Why it gets requested | Why it's problematic *for LLM consumption* | Do instead |
|---------|-----------------------|--------------------------------------------|------------|
| **Personality fluff / persona theater** ("you are a brilliant 10x engineer with a passion for elegant code") | Feels like it sets tone/motivation | Consumes attention budget, adds zero behavioral signal, and can nudge sycophantic or verbose output | Functional role only: capability + scope + boundaries |
| **Motivational filler** ("do your absolute best," "this is critically important") | Human intuition that encouragement helps | No reliable behavioral effect; inflation ("everything is critical") dilutes the genuinely critical | State the actual quality bar as a checkable gate |
| **Over-constraining / brittle hardcoded logic** (laundry-list of every edge case) | Desire for deterministic behavior | Anthropic: hardcoding brittle logic "creates fragility and increases maintenance complexity"; long edge-case lists cause coherence loss | Strong heuristics + 2–4 canonical examples; let the model generalize |
| **Hardcoded version numbers / ephemeral facts** ("use React 19.2," "TensorRT 10.15") | Precision feels safer | Rots across knowledge cutoffs; a successor model will follow a stale fact confidently | Version-agnostic guidance + "verify current docs" |
| **Redundant restatement** (same rule repeated in 3 sections) | Fear the model will miss it | Repetition invites subtle contradiction between copies, and contradictions cause "performance instability independent of model quality" | State each rule once, in its canonical section; cross-reference |
| **Monolithic mega-prompt** (one block encoding everything) | Simplicity of a single file | LLMs lose coherence at extreme length; mixing scope + rules + persona + escalation breeds conflicts | Modular sections with clear boundaries (the 6-section structure enforces this) |
| **Exhaustive edge-case enumeration** (in place of examples) | "Cover every case" | Diminishing returns; buries the canonical pattern in noise | A few canonical examples incl. one edge case |
| **Vague high-level guidance** ("write clean, maintainable code") | Sounds principled | Gives no concrete signal the model can act on; the classic under-specified prompt | Operationalize into a checkable criterion |
| **Decorative noise** (emojis, ASCII art, praise) in prompt body | Style habit | Wastes tokens, can leak into outputs, muddies parseability | Reserve formatting for structural signal only |
| **Politeness / hedging boilerplate** ("please," "if you don't mind," "kindly consider") | Human writing habit | Adds tokens, softens directives the model should treat as firm | Direct imperative voice |

---

## Feature Dependencies

```
[Canonical shared interface matrix]  (single source of truth, authored centrally)
      └──required by──> [INTERFACES section] in all 10 agent prompts
                              └──required by──> [COORDINATOR prompt]
                                                    (must know every agent's receives/delivers)

[Output contract / schema]
      ├──required by──> [Quality-gate checklist]   (gate checks conformance to the contract)
      ├──required by──> [Decision-tree branches]    (every branch must emit a contract-conformant output)
      └──required by──> [Worked examples]           (examples must be contract-conformant, or they teach the wrong shape)

[Roster of 10 agents + Coordinator]
      └──required by──> [Refusal / routing rules]   (routing needs a named destination)

[Assumption-logging protocol] ──enhances──> [Quality gate] + [INTERFACES]
                                             (logged assumptions travel in the handoff payload)

[Version-agnostic guidance] ──conflicts──> [Hardcoded version numbers]   (cannot coexist; pick one)
[Single-statement-per-rule] ──conflicts──> [Redundant restatement]        (repetition breeds contradiction)
```

### Dependency Notes

- **INTERFACES requires the canonical shared matrix:** Ten prompts written independently will drift on field names, direction, and payload shape. The only way every "delivers" has a matching "receives" is a *central* matrix authored once and injected into each prompt. This is the single highest-risk dependency in the suite — flag it for the roadmap.
- **Quality gate requires the output contract + methodology:** A gate can only check conformance against a defined target. Author the OUTPUT FORMAT and METHODOLOGY before the QUALITY GATE for each agent.
- **Worked examples require the output contract:** A non-conformant example is worse than no example — it teaches the model the wrong shape with the authority of a demonstration.
- **Routing rules require the finalized roster:** Refusal/handoff targets must reference real agent names; freeze the roster (given: fixed 10 + coordinator) before writing routing logic.
- **Coordinator depends on all agents' declared interfaces:** The COORDINATOR prompt is authored *last* or reconciled after all interfaces are locked; it encodes activation order, handoff format, and conflict resolution over the finalized matrix.
- **Version-agnostic vs. hardcoded is a hard conflict:** These cannot coexist in the same claim. The project constraint resolves it in favor of version-agnostic + verify-directive.

---

## MVP Definition (per deliverable)

### Launch With (every one of the 12 files must have these to be "done")

- [ ] **All 6 mandatory sections present and non-abbreviated** — spec forbids merging, placeholders, or "similar to above"
- [ ] **Explicit role + scope + negative boundaries** — or the agent bleeds into siblings
- [ ] **Output contract with named fields** — or handoffs are unparseable
- [ ] **Decision tree as branches** — or routing is ambiguous
- [ ] **Checkable quality gate** — or verification is theater
- [ ] **INTERFACES conformant to the canonical matrix** — or the suite doesn't compose
- [ ] **Coordinator + interface matrix authored centrally** — the connective tissue of the whole suite

### Add After Core Is Consistent (raises adequate → excellent)

- [ ] **Worked examples (2–4, incl. edge case)** per agent — trigger: after output contracts are frozen
- [ ] **Failure-mode catalogs** — trigger: prioritize the vision-AI agents (YOLO/DeepStream/BotSORT) where domain traps are densest
- [ ] **Calibrated decision thresholds** — trigger: wherever a branch currently reads "use judgment"
- [ ] **Assumption-logging protocol** wired into handoff payloads

### Future Consideration (defer without guilt)

- [ ] **Suite-wide glossary** — defer until term drift is actually observed across prompts
- [ ] **Contrastive anti-example pairs** for every rule — defer; add only where a boundary is genuinely fuzzy

---

## Feature Prioritization Matrix

| Feature | Model-behavior value | Authoring cost | Priority |
|---------|----------------------|----------------|----------|
| Explicit role + negative scope boundaries | HIGH | LOW | P1 |
| Output contract / schema | HIGH | MEDIUM | P1 |
| Decision tree (branches) | HIGH | MEDIUM | P1 |
| Refusal / routing rules | HIGH | LOW | P1 |
| Checkable quality gate | HIGH | LOW | P1 |
| Canonical interface matrix (central) | HIGH | MEDIUM | P1 |
| Ordered methodology | HIGH | MEDIUM | P1 |
| Worked examples (canonical) | HIGH | MEDIUM | P2 |
| Calibrated decision thresholds | MEDIUM | MEDIUM | P2 |
| Failure-mode catalog | MEDIUM | MEDIUM | P2 |
| Assumption-logging protocol | MEDIUM | LOW | P2 |
| Distilled north-star directive | MEDIUM | LOW | P2 |
| Version-agnostic + verify directive | MEDIUM | LOW | P2 |
| Shared glossary | LOW | LOW | P3 |
| Contrastive anti-examples everywhere | LOW | MEDIUM | P3 |

**Priority key:** P1 = required for a working, composable suite · P2 = adequate→excellent · P3 = polish

---

## Competitor / Prior-Art Feature Analysis

| Content feature | Claude Code system prompt | OpenAI Agents SDK / Swarm (handoffs) | CrewAI (role/goal/backstory) | Our approach |
|-----------------|---------------------------|--------------------------------------|------------------------------|--------------|
| Role definition | Functional, tool-centric, tagged sections | Lightweight per-agent instructions | Rich `role`+`goal`+`backstory` (some persona fluff) | Functional role + explicit negative scope; skip backstory fluff |
| Handoff mechanism | N/A (single agent + subagents) | First-class `handoff()` transfers control+context | Task delegation between crew agents | Explicit INTERFACES (receives/delivers) over a canonical matrix + coordinator |
| Output contract | Structured, tagged, strict | Structured outputs / function schemas | Task `expected_output` string | Named-field contract per agent, validated by quality gate |
| Decision logic | Embedded heuristics + tool-selection guidance | Routing via handoff functions | Process type (sequential/hierarchical) | Explicit classify-first DECISION TREE with calibrated thresholds |
| Self-verification | Security-review + checklist patterns | Guardrails/validators (code-side) | Limited | Checkable QUALITY GATE section (in-prompt, no code) |
| Version handling | Refers to live docs/tools | Code-side, versioned SDK | Code-side | Version-agnostic prose + "verify current docs" directive |

**Takeaway:** Mature suites converge on functional roles, explicit handoffs, structured outputs, and classify-first routing — and they *avoid* persona fluff and hardcoded facts. Our differentiator is doing all of this as **pure prompt/documentation** (no orchestration code), which makes the **canonical interface matrix** the substitute for the runtime `handoff()` plumbing those frameworks get for free.

---

## Sources

- Anthropic — *Effective context engineering for AI agents* (right-altitude instructions, canonical examples over edge-case dumps, no brittle hardcoding, minimal high-signal tokens) — HIGH — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Anthropic — *Writing effective tools for AI agents* (bloated/ambiguous tool sets as a failure mode; clarity of contracts) — HIGH — https://www.anthropic.com/engineering/writing-tools-for-agents
- Anthropic — *Equipping agents with Agent Skills* (progressive disclosure, composable expertise) — HIGH — https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Platform Docs — *Prompting best practices* (role prompting, output/format control) — HIGH — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- *System Prompt Design: 9 Patterns for Production LLMs* (explicit decision tree over rule-list; 2–4 few-shot incl. one edge case; 6 prompt components) — MEDIUM — https://pecollective.com/blog/system-prompt-design-guide/
- Atlan — *AI Agent Harness Failures: 13 Anti-Patterns* (monolithic mega-prompt; conflicting instructions) — MEDIUM — https://atlan.com/know/agent-harness-failures-anti-patterns/
- *Failure Modes in LLM Systems: A System-Level Taxonomy* (instruction attenuation, context rot, sycophancy) — MEDIUM — https://arxiv.org/pdf/2511.19933
- *Control Illusion: The Failure of Instruction Hierarchies in LLMs* (system/user separation is unreliable; conflicts cause instability) — MEDIUM — https://arxiv.org/pdf/2502.15851
- *What Prompts Don't Say: Underspecification in LLM Prompts* (models silently invent under-specified values) — MEDIUM — https://arxiv.org/html/2505.13360v1
- *Multi-Agent Orchestration patterns (2026)* (orchestrator-subagent default; scoped context windows; handoff discipline) — MEDIUM — https://beam.ai/agentic-insights/multi-agent-orchestration-patterns-production
- PMI / Stage-Gate references (gate criteria: deliverables + must-meet criteria + go/kill outputs — informs the QUALITY GATE model) — MEDIUM — https://www.pmi.org/learning/library/gates-success-tollgate-methodology-6842

---
*Feature research for: multi-agent LLM system-prompt suites / agent knowledge-transfer documentation*
*Researched: 2026-07-07*
