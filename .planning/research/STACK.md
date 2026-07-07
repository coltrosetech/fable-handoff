# Stack Research — Prompt-Authoring Conventions

**Domain:** Multi-agent LLM system-prompt suites / AI-agent knowledge-transfer documentation (12 standalone Markdown deliverables consumed as literal system prompts by a Claude-class model)
**Researched:** 2026-07-07
**Confidence:** HIGH

> This is a documentation domain, not a code domain. The "stack" here is the set of **formats, structural conventions, and prompt-engineering techniques** used to author high-quality agent system prompts and multi-agent orchestration documents in 2026. Recommendations are verified against Anthropic's current published guidance (fetched 2026-07-07), not training data. Because the deliverables are *prompts* the successor model executes, the single most important sourcing principle is: prefer Anthropic's own model-specific guidance over generic "prompt tips" blog posts.

---

## Recommended Stack (Core Authoring Conventions)

| Convention | "Version" | Purpose | Why Recommended |
|------------|-----------|---------|-----------------|
| **Markdown H2/H3 section skeleton** | Evergreen | Top-level document structure; the 6 mandatory sections become `## ROLE`, `## METHODOLOGY`, etc. | Anthropic's own subagent format uses a **pure-Markdown body as the system prompt verbatim**. Markdown is dual-audience: the specialist architects review it *and* the model executes it. `## ` headings are unambiguous section boundaries for both. **HIGH** |
| **XML tags for embedded literal blocks** | Evergreen | Wrap examples, output templates, interface schemas, and hard constraints *inside* sections | Anthropic: "XML tags help Claude parse complex prompts unambiguously, especially when your prompt mixes instructions, context, examples, and variable inputs." Reserve them for content that must be parsed as a distinct unit (`<example>`, `<output_format>`, `<interface>`), not for the whole document. **HIGH** |
| **Role prompt as first line of each agent doc** | Evergreen | `## ROLE` opens with a single declarative "You are a …" sentence | Anthropic: "Setting a role in the system prompt focuses Claude's behavior and tone… Even a single sentence makes a difference." Every Claude Code example subagent opens this way (`You are a senior code reviewer…`). **HIGH** |
| **Imperative / directive voice** | Evergreen | Instructions phrased as commands ("Read the file before answering"), not descriptions ("The agent reads files") | Anthropic: "Be clear and direct… Claude responds well to clear, explicit instructions." Directive voice removes the inference step. Descriptive/third-person prose forces the model to translate narration into behavior. **HIGH** |
| **Reason-with-request ("because …")** | Evergreen | Attach the *why* to non-obvious rules | Anthropic: "Providing context or motivation behind your instructions… can help Claude better understand your goals." Fable 5 page: "tends to perform better when it understands the intent behind a request." The classic example: "NEVER use ellipses" (weak) vs. "…because a text-to-speech engine will not know how to pronounce them" (strong). **HIGH** |
| **Delegation `description` line per agent** | Evergreen | One sentence stating *when the coordinator should route to this agent* | Claude Code: "Claude uses each subagent's description to decide when to delegate." This is the machine-readable trigger, distinct from the ROLE (which is identity). Put it in a metadata header. **HIGH** |
| **Numbered steps only where order is load-bearing** | Evergreen | METHODOLOGY / DECISION TREE workflows | Anthropic: "Provide instructions as sequential steps using numbered lists… **when the order or completeness of steps matters.**" Do not number things that aren't ordered — it implies a sequence that doesn't exist. **HIGH** |
| **"Do X" instead of "Don't do Y"** | Evergreen | Phrasing constraints and output rules | Anthropic: "Tell Claude what to do instead of what not to do." Positive instructions are more reliably followed than prohibitions. Keep a *few* sharp prohibitions for genuine anti-patterns, but default to positive framing. **HIGH** |

### Structural Components (per-section techniques)

| Component | Applies To | Purpose | When to Use |
|-----------|-----------|---------|-------------|
| `<example>` / `<examples>` tags | Any section showing desired output | 3–5 few-shot demonstrations of tone/format | Anthropic: wrap examples in `<example>` tags so Claude distinguishes them from instructions; "Include 3–5 examples for best results." Use for OUTPUT FORMAT and hard-to-describe judgment calls. **HIGH** |
| `<output_format>` block | OUTPUT FORMAT section | Literal template the agent must emit | XML format indicators are an explicit Anthropic technique for steering output shape. A filled-in skeleton beats a prose description. **HIGH** |
| `<interface>` / delivery-receipt block | INTERFACES WITH OTHER AGENTS | Machine-checkable "I deliver X / I receive Y" contract | Borrowed from the multi-document-structure pattern (`<document>` with typed subtags). Makes the cross-agent consistency requirement auditable. **MEDIUM** (structure is HIGH-confidence; the specific delivery-receipt shape is a project design choice) |
| Named constraint block (e.g. `<scope_discipline>`) | METHODOLOGY / QUALITY GATE | Group related behavioral rules under a descriptive tag | Anthropic's own sample prompts use exactly this: `<default_to_action>`, `<investigate_before_answering>`, `<use_parallel_tool_calls>`. A named wrapper lets the coordinator reference the block and the model treat it as a unit. **HIGH** |
| Decision table / `if … then …` list | DECISION TREE | Encode branching logic | See "Encoding decision trees" below. **HIGH** |

### Authoring & Verification Tools (sources, not software)

| Tool / Source | Purpose | Notes |
|---------------|---------|-------|
| Anthropic *Prompting best practices* (platform.claude.com/docs) | Primary authority for all-model techniques | Fetched 2026-07-07. Covers XML, roles, directness, examples, agentic systems, subagent orchestration. |
| Anthropic *Prompting Claude Fable 5* page | Authority for behaviors specific to the *consumer* model class | Directly relevant: the deliverables target a Claude-class successor. Governs durability, over-prescription, and the `reasoning_extraction` refusal (see "What NOT to Use"). |
| Anthropic *Create custom subagents* (Claude Code docs) | Reference for agent-file format and delegation-description conventions | Frontmatter fields, single-responsibility, tool-limiting, `description`-drives-delegation. |
| Anthropic *multi-agent research system* engineering post | Reference for orchestrator-worker prompt patterns | "Scale effort appropriately," "teach the orchestrator how to delegate," "think like your agents." |

---

## Document Skeleton (the canonical layout)

Instead of an install command, this domain has a canonical file layout. Every one of the 10 agent prompts uses this exact skeleton so the coordinator and QA checklist can rely on it:

```markdown
---
agent: <name>            # stable identifier
role: <one-line identity>
delegate_when: <the coordinator routes here when …>   # the "description" trigger
consumes: [<upstream deliverables>]
produces: [<downstream deliverables>]
---

# <Agent Name>

## ROLE
You are a <role>. <One-paragraph scope: what you own, what you do not touch.>

## METHODOLOGY
<Numbered, ordered workflow. Directive voice. Reasons attached to non-obvious steps.>

## DECISION TREE
<Conditions → actions. See "Encoding decision trees" for the shape.>

## OUTPUT FORMAT
<Literal template inside an <output_format> block, plus 1–2 <example> blocks.>

## INTERFACES WITH OTHER AGENTS
<Delivery-receipt contract inside <interface> blocks. Every "produces" has a matching
"consumes" in another agent — this is where mutual consistency is enforced.>

## QUALITY GATE
<Positive-framed checklist the agent must satisfy before declaring done.>
```

Rationale for the header block (**MEDIUM–HIGH**): Claude Code's subagent files put `name`, `description`, `tools`, `model` in YAML frontmatter and everything below in the prompt body. Borrowing a *lightweight* frontmatter (identity + delegation trigger + interface pointers) gives the ORCHESTRATOR a machine-readable index without polluting the human-readable body. Do **not** copy Claude-Code-specific fields (`tools:`, `model:`, `permissionMode:`) — those are runtime config for a specific harness and would be stale/inapplicable as documentation. Keep the frontmatter semantic, not operational.

### Encoding decision trees (the DECISION TREE section)

Prefer a **condition→action table or a flat `If <condition>: <action>` list** over nested prose or ASCII flowcharts:

```markdown
## DECISION TREE

- If the requirement is ambiguous and only the user can resolve it → stop and ask; do not guess.
- If a framework fact is version-sensitive → state the principle, then instruct "verify against current docs."
- If two valid approaches exist → recommend one with a one-line reason; do not survey all options.
- If an upstream deliverable is missing a field you consume → flag it to the coordinator, don't invent it.
```

Why (**HIGH**): Anthropic favors "sequential steps… when order or completeness matters" and directive `if/then` conditionals (its own `<default_to_action>` samples are conditional rules). Flat conditionals are unambiguous, auditable, and survive being read out of order. Deeply nested trees or ASCII diagrams are harder for both the model and the reviewing architect to parse, and Fable 5 guidance explicitly warns that over-structured output degrades readability.

---

## Stack Patterns by Variant

**If the document is the METHODOLOGY HANDBOOK (FABLE_METHODOLOGY.md):**
- Use narrative-plus-directive prose, not the 6-section agent skeleton. It is a *handbook*, read once for orientation, then referenced.
- Still lead each subsection with the actionable rule, then the rationale.
- Include a short "distilled directive" at the end — a compressed restatement the successor can hold in working memory. Anthropic (Fable 5): a brief instruction steers most behaviors as well as an exhaustive enumeration.

**If the document is one of the 10 AGENT PROMPTS:**
- Use the full 6-section skeleton above, no deviations (spec-binding).
- Length target: roughly 150–500 lines of substance. Claude Code's shipped example subagents are compact (30–60 lines) but those are thin wrappers; a full methodology-bearing specialist prompt warrants more. Avoid padding — every line should change behavior. **MEDIUM** (no official line-count exists; calibrated from shipped examples + the "each line earns its place" principle).

**If the document is the ORCHESTRATOR (ORCHESTRATOR.md + COORDINATOR prompt):**
- Encode **delegation rules explicitly**: which agent activates when, in what order, and how conflicts resolve. Anthropic's multi-agent lesson is literally "teach the orchestrator how to delegate" — clear task requirements, reasonable expectations, and the resources each worker needs.
- Encode **effort-scaling rules** the way Anthropic does: concrete counts ("1 agent for a single-domain change; the full chain for a cross-cutting feature") rather than vague "delegate as appropriate." **HIGH**
- Define the **handoff format** as a typed contract (delivery-receipt), matching the `INTERFACES` blocks in the agent prompts so every hand-off has a named producer and consumer.

---

## Alternatives Considered

| Recommended | Alternative | When to Use Alternative |
|-------------|-------------|-------------------------|
| Markdown skeleton + targeted XML | **Pure XML-tagged prompt** (`<role>`, `<task>`, `<instructions>` for the whole doc) | Use full XML only if the documents were machine-only. Because human architects review these, whole-document XML hurts readability with no accuracy gain — modern models parse Markdown headings fine. Keep XML for embedded blocks. **HIGH** |
| Markdown skeleton + targeted XML | **Pure prose, no tags** | Fine for the METHODOLOGY handbook's narrative parts; insufficient for agent prompts where examples/templates/constraints must be unambiguously delimited. |
| Lightweight semantic frontmatter | **Full Claude Code YAML frontmatter** (`tools:`, `model:`, `permissionMode:`) | Only if you were shipping runnable `.claude/agents/*.md` files. The spec says documentation artifacts, not executable config, so operational fields would be stale noise. **HIGH** |
| CrewAI-style role/goal/backstory (borrowed at doc level) | **Adopt a specific framework's schema wholesale** | Borrow the *idea* — role + explicit goal + scope — but not any framework's exact fields. CrewAI's "backstory" is good for a one-line persona; skip it if it adds flavor without changing behavior. Frameworks (CrewAI, OpenAI Agents SDK handoffs, LangGraph supervisor) are worth mining conceptually, but their schemas are code-coupled and would date the documents. **MEDIUM** |
| Delivery-receipt handoff contract | **OpenAI Swarm-style implicit handoff** | Swarm/Agents-SDK handoffs are a runtime primitive (agent returns another agent). At the document level, an *explicit* typed receipt is more auditable and matches the project's "every delivery has a matching receipt" requirement. **MEDIUM** |

---

## What NOT to Use

| Avoid | Why (with source) | Use Instead |
|-------|-------------------|-------------|
| **"CRITICAL: You MUST…", ALL-CAPS shouting, stacked emphasis** | Anthropic (best-practices + Fable 5): newer models are *more* responsive to the system prompt and **over-trigger** on aggressive language. "Where you might have said 'CRITICAL: You MUST use this tool when…', you can use more normal prompting like 'Use this tool when…'." | Calm, direct instructions. Reserve emphasis for the genuinely rare hard constraint. **HIGH** |
| **Instructing the agent to "show / echo / transcribe your reasoning" in the response** | Fable 5 page: prompts that tell the model to reproduce its internal reasoning as response text can trigger the **`reasoning_extraction` refusal category**, causing fallbacks. This is a real, model-specific failure for the exact consumer class. | If you need visibility, ask for a brief *summary* of decisions/outcomes, not a transcript of chain-of-thought. **HIGH** |
| **Hardcoding library/framework versions or version-specific API facts** | PROJECT.md constraint + Fable 5 durability guidance: the consumer may have a different knowledge cutoff; prescriptive facts go stale and mislead. | State the durable principle, then a directive: "verify the current API against official docs before relying on this." Keep specifics in *examples* clearly marked as illustrative. **HIGH** |
| **Over-prescriptive, step-by-step micro-instructions** | Fable 5 page: "Skills developed for prior models are often too prescriptive… and can degrade output quality." Strong instruction-following means a brief directive steers behavior as well as an enumerated list. | Give the goal + a short directive + rationale. Let the model's own reasoning fill in. Reserve numbered steps for genuinely ordered workflows. **HIGH** |
| **Prohibition-heavy phrasing ("do not… never… avoid…")** as the default | Anthropic: "Tell Claude what to do instead of what not to do." Prohibitions are less reliably followed and don't tell the model what *to* do. | Positive framing; a small set of sharp prohibitions only for true anti-patterns. **HIGH** |
| **"similar to above" / "etc." / placeholder sections** | PROJECT.md quality constraint (binding) *and* general prompt hygiene: a model executing the prompt cannot expand an ellipsis into behavior. | Write every section in full. If output limits threaten, use the spec's `CONTINUATION REQUIRED — next: <item>` protocol. **HIGH** |
| **Prefilled-response tricks / assumed prefill** | Anthropic: prefilled assistant responses are unsupported on Claude 4.6+ and Fable 5/Mythos 5 (400 error). Any handoff assuming "start the model mid-sentence" is invalid. | Use direct system-prompt instructions ("Respond directly, no preamble") or structured outputs. **HIGH** |
| **Whole-document XML wrapping** | Adds parsing ceremony and hurts human review; modern models don't need it for structure. | Markdown headings for structure, XML only for embedded typed blocks. **MEDIUM** |

---

## Durability / Version-Agnostic Conventions

Because the documents must outlive any single model's knowledge cutoff, treat durability as a first-class property:

| Practice | Rationale | Confidence |
|----------|-----------|-----------|
| Separate **principle** (durable) from **fact** (perishable); mark perishable facts as illustrative | The principle "batch independent I/O" survives; "use `asyncio.gather` in Python 3.12" may not. | HIGH |
| Attach **"verify against current docs"** to every version-sensitive claim | Explicit self-check is an Anthropic-endorsed pattern ("ask Claude to self-check / verify"). | HIGH |
| Prefer **behavioral instructions** over **tool/harness-specific ones** | Tool names, flags, and frontmatter fields are harness-coupled and date fast; behavior generalizes. | HIGH |
| Keep **effort/verbosity guidance behavioral, not numeric** | Anthropic exposes effort as an API parameter, not a prompt string; encoding "use xhigh effort" in a document is meaningless to a reader without that knob. Describe the *desired thoroughness* behaviorally instead. | MEDIUM |
| Date the documents and name the authority ("verified against Anthropic docs, 2026-07") | Lets a future reader judge staleness and know what to re-check. | HIGH |

---

## Sources

- **Anthropic — Prompting best practices** (platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — XML tags, roles, be-clear-and-direct, examples (3–5, `<example>` tags), do-X-not-Y, subagent orchestration, prefill removal, self-check. Fetched 2026-07-07. **HIGH**
- **Anthropic — Prompting Claude Fable 5** (platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5) — strong instruction-following (brief > enumerated), over-prescription degrades output, `reasoning_extraction` refusal, ground-progress-claims, give-the-reason, memory-system, delegation/parallel-subagents. Fetched 2026-07-07. **HIGH** (directly governs the consumer model class)
- **Anthropic — Create custom subagents** (code.claude.com/docs/en/sub-agents) — Markdown-body-as-system-prompt, `description` drives delegation, single-responsibility, "write detailed descriptions," limit tool access, shipped example agents. Fetched 2026-07-07. **HIGH**
- **Anthropic — How we built our multi-agent research system** (anthropic.com/engineering/multi-agent-research-system) — orchestrator-worker pattern, "teach the orchestrator to delegate," scale-effort-with-explicit-counts, "think like your agents." Via search summary 2026-07-07. **MEDIUM** (secondary summary; core claims corroborated by the official docs above)
- **Framework comparisons** (particula.tech, qubittool.com, speakeasy.com — 2026) — CrewAI role/goal/backstory, OpenAI Agents SDK handoffs (ex-Swarm), LangGraph supervisor. Used only for doc-level conceptual borrowing, not schemas. **LOW–MEDIUM** (secondary blogs; treat as directional, not authoritative)

---
*Stack research for: multi-agent LLM system-prompt suites / agent knowledge-transfer documentation*
*Researched: 2026-07-07*
