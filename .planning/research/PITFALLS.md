# Pitfalls Research

**Domain:** Multi-agent LLM system-prompt suites & AI-agent knowledge-transfer documentation
**Researched:** 2026-07-07
**Confidence:** HIGH (grounded in the MAST multi-agent failure taxonomy, long-context "lost in the middle" research, Anthropic prompt-engineering guidance, and instruction-hierarchy studies; see Sources)

> Scope note: These pitfalls are specific to documents that *are* LLM system prompts and methodology handbooks — not generic writing advice. The consumer is a successor model (Claude Opus) with **zero conversation context**. Every pitfall below degrades one of the project's hard requirements: self-containment, mutual interface consistency, no placeholders, executable-by-a-different-model.

---

## Critical Pitfalls

Mistakes that cause the suite to *fail its core promise* — a different model cannot execute the way Fable 5 does, or the 10 agents cannot interoperate. These require rework of whole documents, not edits.

### Pitfall 1: Contradictory instructions (within a prompt, and across prompts)

**What goes wrong:**
Two directives conflict — a section says "always ask before implementing," a later section says "implement rather than suggest." Or two agent prompts disagree on a shared rule (Backend says the DB layer owns migrations; Database says the Backend owns them). The consumer model does *not* reliably resolve these: research shows instruction priority is architecturally unreliable, models treat conflicting instructions roughly equally, and even GPT-4 obeyed the designated-priority instruction only ~64% of the time. Worse, social/authority framing ("as the lead architect, you must…") can override a later, correct instruction.

**Why it happens:**
Ten prompts are drafted by different specialist architects (per the production model), each internally consistent but globally divergent. Long single prompts accrete rules over drafts and the author forgets an earlier line. There is no single model that "resolves" contradictions — the LLM just picks inconsistently, so the same prompt behaves differently run to run.

**How to avoid:**
- Author a **single canonical rule set** for anything shared (implement-vs-suggest default, uncertainty behavior, refusal posture, output format) in FABLE_METHODOLOGY.md, and have every agent prompt *reference the same wording* rather than restate it in its own words.
- State each rule **once** per document. If a rule must appear in two places, copy it verbatim, never paraphrase (paraphrase is how contradictions are born).
- Run an explicit **contradiction diff**: extract every imperative sentence ("always/never/must/prefer") from all 12 files and scan for pairs that disagree.

**Warning signs:**
- The same concept described with different verbs in two files ("suggest" vs "apply" vs "propose").
- Any "but" / "however" / "unless" that qualifies an earlier absolute in the same document.
- An agent prompt that redefines a global rule "for its domain."

**Deliverable & QA step:**
FABLE_METHODOLOGY.md owns canonical rules; QA completion checklist must include a line-item "no contradictory imperatives across the 12 files (contradiction diff run: DONE/NOT DONE)."

---

### Pitfall 2: Role-boundary bleed & duplicate ownership

**What goes wrong:**
Two agents both claim a responsibility (Backend and Microservices both own service-to-service contracts; Python and Image-Processing both own the OpenCV frame loop), or an agent silently drifts into another's domain. This is MAST **FM-1.2 (Disobey Role Specification)** and the "duplicate agent roles" system-design failure — a top cause of multi-agent breakdown. Result: the coordinator gets two overlapping deliverables, or a gap where each agent assumed the *other* owned it.

**Why it happens:**
Roles are described by *topic* ("you handle backend things") instead of by *exclusive artifact ownership*. Overlapping domains (Backend↔Microservices, Python↔YOLO↔DeepStream↔Image-Processing all touch the vision pipeline) invite ambiguity. Buffer agent's role is especially prone to becoming a catch-all that absorbs everyone's edges.

**How to avoid:**
- Define each role by **what it exclusively owns and what it explicitly does NOT own** ("You own X. You do NOT own Y — that is <Agent>'s. Hand off to them.").
- Maintain a **single ownership matrix** (artifact → exactly one owning agent) authored centrally; no artifact appears twice.
- For every adjacent pair, add a one-line boundary in *both* prompts that mirror each other (Backend: "API surface is mine; data schema is Database's." Database: "Schema is mine; API handlers are Backend's.").
- Give the Buffer agent a **positive** definition (what it does) plus an explicit "not a dumping ground" boundary, or it silently eats scope.

**Warning signs:**
- The word "handle" or "deal with" without an object noun that names a concrete artifact.
- Two prompts whose "you own…" lists share a noun.
- No "you do NOT own…" clause anywhere in a prompt.

**Deliverable & QA step:**
ORCHESTRATOR.md owns the ownership matrix; each agent prompt's ROLE section must state exclusions. QA checklist: "every artifact has exactly one owner (matrix cross-check: DONE/NOT DONE)."

---

### Pitfall 3: Interface drift (A delivers X, B expects Y)

**What goes wrong:**
Agent A's OUTPUT FORMAT / "delivers" section describes something structurally different from what Agent B's INTERFACES section says it "receives." B expects a JSON schema with `bbox_xywh`; A emits `bbox_xyxy`. Or A delivers "a design doc," B expects "an OpenAPI spec." In the MAST data this is the inter-agent misalignment cluster (~37% of failures) — format mismatches and communication breakdowns. In a *documentation* suite it is silent: nothing errors, the two prompts just describe incompatible handoffs, and the consumer model produces artifacts that don't compose.

**Why it happens:**
Each prompt is written from its own point of view. The "delivers" side and the "receives" side are authored at different times by different architects, and natural-language descriptions of a format are never byte-identical. The project already identifies the fix (a *canonical interface matrix injected into each prompt*) precisely because independent authorship guarantees drift.

**How to avoid:**
- **Author every interface once, centrally, as a named contract** (e.g., `INTF-DETECTIONS-v1`), then inject the *identical block* into both the producer's OUTPUT FORMAT and the consumer's INTERFACES section. Never describe an interface twice in two voices.
- Enforce the **"every delivery has a matching receipt"** invariant literally: build a two-column table (Producer.delivers → Consumer.receives) and verify each row is the *same named contract*, not a similar-sounding paraphrase.
- Include a concrete example payload with the contract so "X" is unambiguous.

**Warning signs:**
- An interface described in prose on one side and as a schema on the other.
- A "receives" entry with no matching "delivers" entry (or vice versa) — an orphaned handoff.
- Field names, units, or types that differ between the two sides (pixels vs normalized, ms vs s, list vs single).

**Deliverable & QA step:**
ORCHESTRATOR.md owns the canonical interface matrix; every agent prompt's INTERFACES WITH OTHER AGENTS section quotes from it. QA checklist: "every delivers has a matching receives with identical contract name and shape (matrix reconciliation: DONE/NOT DONE)." This is the single highest-value QA gate in the suite.

---

### Pitfall 4: Reads well but can't be executed by a different model

**What goes wrong:**
The methodology doc is a pleasant *essay about how Fable 5 thinks* rather than a set of executable directives. It contains vibes ("apply good judgment," "order phases sensibly," "prioritize what matters") that a human nods along to but that give a different model nothing to *do*. The consumer, lacking the originating conversation, cannot reconstruct the actual decision procedure. This is the project's central risk — the entire value proposition is "any capable LLM given only these docs plans indistinguishably from Fable 5."

**Why it happens:**
Introspection produces narrative, not algorithms. It's far easier to *describe* a methodology than to specify the decision rule (what exactly makes ordering "risk-first"? what are the tie-breakers?). Authors who share the originating context can't feel the gaps because they fill them unconsciously.

**How to avoid:**
- Convert every principle into a **decision procedure with observable inputs and outputs**: "risk-first ordering" → "score each phase by (a) unknowns that could invalidate later work, (b) irreversibility; sequence highest-risk-that-unblocks-most first. Tie-break by dependency depth."
- Apply Anthropic's **golden rule**: give the prompt to someone (or a fresh model) with *no context* and have them execute it; wherever they'd guess, the spec is underspecified.
- Prefer **DECISION TREE** format (the mandated section) over prose — trees force branch conditions to be explicit.
- Include **worked examples**: 2–5 input→decision traces so the model can pattern-match the reasoning, not just read about it.

**Warning signs:**
- Sentences a reader agrees with but couldn't act on differently tomorrow ("be thoughtful," "use the right tool").
- Adjectives doing the work of criteria ("clean," "sensible," "appropriate," "elegant") with no definition.
- No worked example anywhere in the methodology.
- Any step whose output depends on information only present in the original conversation.

**Deliverable & QA step:**
FABLE_METHODOLOGY.md and every DECISION TREE section. QA gate: **fresh-model executability test** — can a model with only these files reproduce a sample decision? "methodology is procedural, not narrative (executability spot-check: DONE/NOT DONE)."

---

### Pitfall 5: Prompts that describe instead of direct

**What goes wrong:**
The prompt narrates *about* the agent in third person or describes capabilities ("This agent is knowledgeable about React and tends to write clean components") instead of issuing direct second-person instructions ("You write React components. Use function components with hooks. Never use class components."). Descriptive prompts under-specify behavior; Anthropic's guidance is explicit that modern models respond best to clear, direct instructions and you should not assume the model will infer intent.

**Why it happens:**
"Knowledge-transfer document" framing nudges authors toward describing a persona rather than commanding one. Describing feels safer/more objective; directing feels presumptuous. But a system prompt is an instruction, not a character sketch.

**How to avoid:**
- Write in **imperative second person** ("You do X," "Do Y," "Never Z"), not descriptive third person ("The agent handles…", "It is good at…").
- Replace tendency-language ("tends to," "usually," "is inclined to") with rules ("always," "never," "default to X unless Y").
- State the desired behavior *directly and completely* — if you want above-and-beyond behavior, ask for it explicitly rather than hoping it's inferred.

**Warning signs:**
- Third-person references to "the agent," "this specialist," "it."
- Descriptive verbs: "is aware of," "understands," "knows about," "tends to," "is good at."
- Capability claims with no corresponding instruction (says it "knows testing" but never says *when/how* to write tests).

**Deliverable & QA step:**
All 10 agent prompts + COORDINATOR prompt. QA checklist: "all prompts are imperative/directive, no third-person persona description (voice check: DONE/NOT DONE)."

---

## Moderate Pitfalls

Degrade quality or reliability but are recoverable with targeted edits rather than rewrites.

### Pitfall 6: Stale version-specific facts (knowledge-cutoff drift)

**What goes wrong:**
A prompt hard-codes a version-specific fact that is already or soon wrong for the consumer model, whose cutoff differs from Fable 5's: "DeepStream 8.0's nvinfer config uses key X," "YOLOv11 is the latest," "React Server Components require Next 14," "BotSORT's default `track_high_thresh` is 0.6." The successor model may confidently repeat a stale fact, or the fact was subtly wrong even now. Vision-AI facts (DeepStream/YOLO/BotSORT/OpenCV) drift fastest and are the hardest to sanity-check.

**Why it happens:**
Authors write from training-data memory (stale by 6–18 months) as if it were current. The project explicitly flags this — the consumer may have a *different* cutoff, so any baked-in version fact is a liability.

**How to avoid:**
- Write framework guidance **version-agnostically** wherever possible ("configure the inference plugin's model-engine path" not "set `model-engine-file` in `config_infer_primary.txt`, which in 8.0 is…").
- Where a version-specific fact is unavoidable, **tag it and pair it with a verify directive**: "As of the author's knowledge, X (VERIFY against current <framework> docs before relying on this — this fact is version-specific)."
- Prefer teaching the *lookup path* ("check the nvinfer plugin docs for current config keys") over asserting the value.
- Distinguish **stable concepts** (Kalman filter + IoU matching in BotSORT) from **volatile specifics** (exact default thresholds, config filenames, API signatures) — assert the former, guard the latter.

**Warning signs:**
- Any exact version number, default value, config filename, or API signature stated as fact without a verify directive.
- Superlatives that age ("the latest," "currently the best," "the new default").
- Vision-AI prompts especially: exact DeepStream config keys, YOLO variant claims, tracker hyperparameters.

**Deliverable & QA step:**
Vision-AI prompts (YOLO, DeepStream, BotSORT, Image Processing) and any web-stack version claim. QA checklist: "every version-specific fact is either version-agnostic or carries a VERIFY-current-docs directive (freshness sweep: DONE/NOT DONE)."

---

### Pitfall 7: Over-length prompts that dilute attention

**What goes wrong:**
A prompt grows so long that its own critical rules land in the "middle" and get under-weighted. "Lost in the middle" research shows models attend well to the start and end of context and poorly to the middle — multi-document accuracy dropped >30% for mid-position facts, and task-defining instructions lose attention share as length grows. A 4,000-word agent prompt can bury its most important constraint where the model half-ignores it. Completeness ("no abbreviated sections") is in *tension* with this — padding to look thorough actively hurts.

**Why it happens:**
The "no placeholders, no 'etc.', nothing abbreviated" requirement pushes authors toward exhaustive length, conflating *complete* with *long*. Every specialist wants to prove domain depth by writing more.

**How to avoid:**
- **Front-load and end-load the load-bearing rules**: ROLE + hardest constraints near the top; QUALITY GATE + output format near the bottom. Reserve the middle for reference detail the model can afford to weight less.
- Distinguish **complete** (all sections present, no "similar to above") from **verbose** (repetition, throat-clearing, restating). Cut the latter aggressively; the requirement bans omission, not concision.
- Use **structure over prose** — tables, decision trees, and bulleted rules are scanned better than paragraphs and resist mid-context loss.
- If a prompt exceeds a few thousand words, split reference material into the methodology handbook and *reference* it, rather than inlining it into every agent.

**Warning signs:**
- A prompt where the single most important rule is in paragraph 7 of 12.
- Repeated ideas across sections (same rule stated three ways "for emphasis").
- Long unbroken prose blocks with no lists/tables.

**Deliverable & QA step:**
All agent prompts. QA checklist: "critical constraints are front-/end-loaded, not buried mid-prompt; length is from completeness not repetition (attention/length review: DONE/NOT DONE)."

---

### Pitfall 8: Unverifiable checklist / quality-gate items

**What goes wrong:**
QUALITY GATE items are aspirational, not checkable: "code is clean," "design is scalable," "tests are adequate," "handoff is complete." A model (or QA architect) can tick these without any observable basis — exactly the MAST **FM-3.2/FM-3.3** failure where verifiers perform "superficial checks" and systems still fail (ChatDev hit only 33% success despite dedicated verifiers). An unverifiable checklist is worse than none: it manufactures false confidence and lets the "print DONE/NOT DONE" requirement pass vacuously.

**Why it happens:**
Writing a genuine, observable pass/fail criterion is harder than writing a nice-sounding aspiration. Quality adjectives feel like quality assurance.

**How to avoid:**
- Every gate item must be **observably decidable**: it names a concrete artifact and a binary check. "Tests adequate" → "each public function has ≥1 test covering the error path; run suite, 0 failures."
- Turn the completion checklist into **evidence-bearing** items: not "interfaces consistent" but "interface matrix reconciled: every delivers row has a matching receives row — attach the table."
- Ban unfalsifiable adjectives from gates ("clean," "good," "scalable," "robust") unless immediately followed by the measurable test that defines them here.
- For DONE/NOT DONE to mean something, each item must be something a *different* reader would score the same way.

**Warning signs:**
- Checklist items containing "clean," "proper," "appropriate," "adequate," "good," "as needed" with no test.
- A gate item you couldn't dispute — if "NOT DONE" is impossible to justify, "DONE" is meaningless.
- Verification described as "review the output" with no criteria.

**Deliverable & QA step:**
Every agent's QUALITY GATE + the QA architect's final completion checklist. Meta-check: "every checklist item is binary and evidence-bearing (unfalsifiable-adjective sweep: DONE/NOT DONE)."

---

### Pitfall 9: Missing refusal / routing / out-of-scope rules

**What goes wrong:**
A prompt says what the agent does but not what it does when a request is **out of scope, ambiguous, or belongs to another agent**. The model then either derails into work it shouldn't own (MAST **FM-2.3 Task Derailment**) or plows ahead on unclear input instead of routing/asking (**FM-2.2 Fail to Ask for Clarification**). With no routing rule, the Frontend agent will happily invent a database schema; with no refusal rule, an agent attempts a task it can't do well and no one catches it.

**Why it happens:**
Authors focus on the happy path (what the agent *is* for) and omit the edges. Routing feels like the coordinator's job, but each agent needs its *own* "not mine → send to X" reflex because the coordinator can't catch every misroute.

**How to avoid:**
- Every agent prompt states an explicit **routing rule**: "If a request concerns <other domain>, do not attempt it — return it to the coordinator naming <Agent>."
- Add an **ambiguity rule**: "If required inputs are missing or the interface contract is unclear, request clarification via the coordinator rather than guessing" (counters FM-2.2).
- Define **hard refusals**: what this agent must never do even if asked (e.g., Database agent never embeds secrets in migrations).
- The COORDINATOR prompt owns the master routing table (request type → owning agent) and a **conflict-resolution rule** for when two agents claim a task.

**Warning signs:**
- A prompt with no "if this isn't yours…" or "if unclear…" branch.
- No stated behavior for missing inputs.
- ORCHESTRATOR.md lacks an explicit conflict-resolution procedure (who decides when two agents overlap).

**Deliverable & QA step:**
All 10 agent prompts (routing + ambiguity + refusal) and ORCHESTRATOR.md (master routing + conflict resolution). QA checklist: "every agent has out-of-scope routing + ambiguity handling; coordinator has conflict resolution (routing-completeness check: DONE/NOT DONE)."

---

### Pitfall 10: Handoff formats that lose decision rationale

**What goes wrong:**
The handoff format carries the *artifact* but not the *why* — Agent A picked Postgres over SQLite, or `bbox_xyxy` over `xywh`, for reasons that vanish at the handoff boundary. Downstream agents (or a later re-plan) then re-litigate or unknowingly contradict the decision. This is MAST **FM-2.4 (Information Withholding)** — the agent *has* the critical rationale but the format gives it nowhere to go, blocking others' decisions. It also violates the methodology's own value (same *decision criteria* as Fable 5) — criteria are exactly what's lost.

**Why it happens:**
Handoff formats optimize for the deliverable (the schema, the config, the component) and treat rationale as chatter to be dropped. But in a knowledge-transfer suite, the rationale *is* the product.

**How to avoid:**
- Every handoff format includes a **DECISIONS / rationale field**: "what I chose, what I rejected, and the criterion" — not optional, not free-form chatter but a structured slot.
- Preserve **rejected alternatives with reasons** (the ORCHESTRATOR handoff format should mandate this), so downstream agents don't re-open settled questions.
- Carry **assumptions and open questions** across the boundary, not just conclusions.

**Warning signs:**
- A handoff format with only "output" fields and no "why" field.
- Decisions stated as bare facts ("using Postgres") with no criterion.
- No place in the format for assumptions, rejected options, or open questions.

**Deliverable & QA step:**
ORCHESTRATOR.md defines the handoff format; every agent's OUTPUT FORMAT must include the rationale slot. QA checklist: "handoff format preserves decision rationale, rejected alternatives, and assumptions (rationale-field check: DONE/NOT DONE)."

---

### Pitfall 11: Hidden context-dependence (not actually self-contained)

**What goes wrong:**
A document silently assumes the originating conversation — "as discussed above," "using the approach we settled on," "the project's existing convention," references to the user's actual projects (Colt Watch, Sentinel, etc.), or pronouns with no antecedent in the file. The consumer model has *zero* context and cannot resolve these. The document reads fine to the authors (who have the context) and is broken for everyone else. This is the self-containment requirement failing quietly.

**Why it happens:**
Authors share the originating session; context-dependence is invisible from inside it. Project-specific examples leak in because they're top-of-mind. This compounds Pitfall 4 (executability) — the gaps are exactly the shared context.

**How to avoid:**
- **No cross-document forward/back references** that assume reading order ("as above," "we decided," "the earlier agent"). Each file must stand alone.
- **Scrub project-specific content** — the deliverables must be reusable and context-free; strip references to the user's real projects, camera paths, repo names. Use generic examples.
- Every pronoun/definite-reference ("the config," "that approach") must have its antecedent **inside the same file**.
- Test each file **in isolation**: read it as if it's the only thing you have.

**Warning signs:**
- "As discussed," "as mentioned," "the aforementioned," "we agreed," "the usual approach."
- Proper nouns from the user's real projects, machines, or file paths.
- A definite article referring to something never introduced in this file ("*the* pipeline," "*the* schema").

**Deliverable & QA step:**
All 12 files, individually. QA checklist: "each file read in isolation is fully self-contained; no context-dependence or project-specific leakage (isolation read: DONE/NOT DONE)."

---

### Pitfall 12: Silent truncation / missing termination awareness

**What goes wrong:**
A document hits an output limit and ends mid-section, or an agent doesn't know when its task is *done* and either stops early or runs on. Silent truncation is an explicit failure condition for this project; not-knowing-when-done is MAST **FM-1.5 (Unaware of Termination Conditions)** and **FM-3.1 (Premature Termination)**. An abbreviated section that looks finished but is missing its tail is the most dangerous variant — it passes a quick skim.

**Why it happens:**
Long deliverables exceed a single generation; without an explicit continuation protocol the model just stops. Termination criteria ("done when…") are easy to omit.

**How to avoid:**
- Enforce the project's **"CONTINUATION REQUIRED — next: <item>"** protocol: if a limit is hit, the document must say so explicitly rather than end silently.
- Every agent prompt states its **completion criteria** ("your task is done when every mandated section is present and the QUALITY GATE passes") — counters FM-1.5.
- QA verifies **every mandated section is present and non-empty** across all 12 files, and that no file ends mid-sentence or with "similar to above / etc."

**Warning signs:**
- A file ending without its QUALITY GATE or closing section.
- "etc.", "similar to above", "and so on", "(continued)" with no continuation.
- A section header with no body, or a body that stops mid-list.

**Deliverable & QA step:**
All 12 files; the QA architect's completion checklist is the backstop. QA checklist: "no silent truncation; every mandated section present and complete; continuation protocol used where needed (completeness scan: DONE/NOT DONE)."

---

## Documentation Debt Patterns

Shortcuts that seem reasonable while drafting but create downstream failure.

| Shortcut | Immediate Benefit | Long-term Cost | When Acceptable |
|----------|-------------------|----------------|-----------------|
| Paraphrase a shared rule per-agent instead of quoting one canonical version | Reads more natural in each prompt | Guarantees contradictions (Pitfall 1) and interface drift (Pitfall 3) | Never for shared rules/interfaces — quote verbatim |
| Describe a persona instead of issuing directives | Feels like richer "knowledge transfer" | Under-specified behavior; model infers wrong (Pitfall 5) | Never in a system prompt |
| Bake in current version facts to sound authoritative | Concrete, confident-looking | Stale for a differently-cutoff consumer (Pitfall 6) | Only with a VERIFY directive attached |
| Pad sections to prove completeness | Looks thorough, satisfies "no abbreviation" | Attention dilution; buries real rules (Pitfall 7) | Never — completeness ≠ length |
| Write aspirational quality gates ("clean, scalable") | Fast to write, sounds rigorous | Vacuous DONE/NOT DONE; false confidence (Pitfall 8) | Never — gates must be binary |
| Drop rationale from handoffs to keep them tight | Shorter handoff format | Rationale lost; decisions re-litigated (Pitfall 10) | Never in a knowledge-transfer suite |
| Use a real project as an example | Concrete, easy to write | Context-leak; not reusable (Pitfall 11) | Never — genericize |

---

## Interface & Handoff Gotchas

The suite's "integrations" are the seams between the 10 agents. Common mistakes at those seams:

| Seam | Common Mistake | Correct Approach |
|------|----------------|------------------|
| Producer → Consumer contract | Format described in prose on one side, schema on the other | One named contract block, injected identically into both prompts |
| Adjacent domains (Backend↔Microservices, Python↔Vision agents) | Both claim the shared artifact, or both disown it | Mirrored "I own / I don't own, hand to X" clauses in both prompts |
| Coordinator ↔ agent | Coordinator routes by topic; agent has no self-routing | Master routing table in ORCHESTRATOR + per-agent "not mine → return to coordinator" |
| Handoff payload | Carries artifact only | Structured slot for decision, rejected alternatives, assumptions, open questions |
| Units/encodings across vision agents | bbox format, coordinate normalization, color space, timestamp units differ silently | Contract fixes format explicitly (xyxy vs xywh, normalized vs pixel, BGR vs RGB, ms vs s) with an example |

---

## Attention & Length Traps

Prompt-suite analogue of "performance traps" — patterns that work in a short draft but fail as the prompt grows.

| Trap | Symptoms | Prevention | When It Breaks |
|------|----------|------------|----------------|
| Critical rule buried mid-prompt | Model inconsistently obeys its own most important constraint | Front-/end-load load-bearing rules; middle = reference detail | As prompt passes ~1–2k words the middle loses attention share |
| Prose walls | Rules skimmed and missed | Tables, decision trees, bulleted imperatives | Grows with every added paragraph |
| Repetition-for-emphasis | Same rule three ways; reader/model unsure which is authoritative | State once, canonically | Immediately — creates soft contradictions |
| Exhaustive inlining in every agent | Each of 10 prompts restates shared methodology | Put shared content in the handbook, reference it | Multiplies drift risk by 10 |

---

## "Looks Done But Isn't" Checklist

Things that pass a skim but fail the requirements. Verify each before declaring a file done.

- [ ] **Agent prompt:** all 6 sections present (ROLE, METHODOLOGY, DECISION TREE, OUTPUT FORMAT, INTERFACES, QUALITY GATE) — verify none merged or empty.
- [ ] **INTERFACES section:** every "receives" has a matching "delivers" somewhere in the suite — verify against the central matrix, not by memory.
- [ ] **QUALITY GATE:** every item is binary and evidence-bearing — verify no unfalsifiable adjective ("clean/good/scalable").
- [ ] **ROLE:** states exclusions ("do NOT own…"), not just inclusions — verify no shared noun with another agent's ownership.
- [ ] **Version facts:** each carries a VERIFY directive or is version-agnostic — verify especially in vision-AI prompts.
- [ ] **Self-containment:** file read in isolation resolves every reference — verify no "as above," no real-project nouns.
- [ ] **Voice:** imperative second person — verify no "the agent tends to…" descriptions.
- [ ] **Handoff format:** includes decision-rationale slot — verify a "why/rejected/assumptions" field exists.
- [ ] **Termination:** file ends at its real end (QUALITY GATE / closing), not mid-section — verify no "etc." / silent stop.
- [ ] **Methodology:** at least one worked decision example present — verify a fresh reader could reproduce a decision.

---

## Recovery Strategies

When a pitfall slips through, how expensive is the fix and what's the move.

| Pitfall | Recovery Cost | Recovery Steps |
|---------|---------------|----------------|
| Contradictory instructions (1) | MEDIUM | Extract all imperatives, diff for conflicts, pick canonical wording in handbook, propagate verbatim |
| Role-boundary bleed (2) | MEDIUM | Rebuild ownership matrix; add mirrored exclusion clauses to affected pairs |
| Interface drift (3) | HIGH | Reconcile against central matrix; re-inject identical contract blocks into both sides; add example payloads |
| Not executable by another model (4) | HIGH | Rewrite principles as decision procedures; add worked examples; run fresh-model executability test |
| Describe-not-direct (5) | LOW | Mechanical rewrite to imperative second person; replace tendency-verbs with rules |
| Stale version facts (6) | LOW | Add VERIFY directives or genericize the specific claims; sweep vision-AI prompts first |
| Attention dilution / over-length (7) | MEDIUM | Reorder to front-/end-load; move reference detail to handbook; cut repetition |
| Unverifiable gates (8) | LOW | Replace each adjective-gate with a binary, evidence-bearing test |
| Missing routing/refusal (9) | LOW | Add routing + ambiguity + refusal clauses per agent; add conflict-resolution to coordinator |
| Rationale-lossy handoffs (10) | MEDIUM | Add rationale/rejected/assumptions slot to handoff format; back-fill on existing handoffs |
| Hidden context-dependence (11) | MEDIUM | Isolation-read each file; resolve or remove every context reference; genericize examples |
| Silent truncation (12) | LOW | Regenerate the truncated tail with continuation protocol; QA completeness scan |

---

## Pitfall-to-Deliverable / QA Mapping

How the deliverables and QA steps should address each pitfall. (Roadmap "phases" here = the deliverable that prevents the pitfall + the QA gate that catches it.)

| Pitfall | Prevented By (deliverable) | Caught By (QA step / verification) |
|---------|----------------------------|-------------------------------------|
| 1. Contradictory instructions | FABLE_METHODOLOGY.md (canonical rules) | Contradiction diff across all 12 files |
| 2. Role-boundary bleed | ORCHESTRATOR.md ownership matrix + per-agent exclusions | Every artifact has exactly one owner (matrix cross-check) |
| 3. Interface drift | ORCHESTRATOR.md canonical interface matrix, injected into prompts | Every delivers ↔ receives reconciled by contract name/shape |
| 4. Not executable by another model | FABLE_METHODOLOGY.md + DECISION TREE sections | Fresh-model executability spot-check with worked example |
| 5. Describe-not-direct | All 10 agent prompts + COORDINATOR | Imperative-voice check |
| 6. Stale version facts | Vision-AI + web-stack prompts | Freshness sweep for un-guarded version claims |
| 7. Attention dilution | All agent prompts (structure/order) | Attention/length review — critical rules front/end-loaded |
| 8. Unverifiable gates | Every QUALITY GATE + QA checklist | Unfalsifiable-adjective sweep; gates are binary |
| 9. Missing routing/refusal | Agent prompts (routing) + ORCHESTRATOR (conflict resolution) | Routing-completeness check |
| 10. Rationale-lossy handoffs | ORCHESTRATOR.md handoff format | Rationale-field presence check |
| 11. Hidden context-dependence | All 12 files | Isolation read of each file |
| 12. Silent truncation | Continuation protocol + all files | Completeness scan; every mandated section present |

---

## Sources

- **MAST: Why Do Multi-Agent LLM Systems Fail?** (Cemri, Pan, Yang et al., arXiv:2503.13657) — 14-mode failure taxonomy; 3 clusters (System Design 41.8%, Inter-Agent Misalignment 36.9%, Task Verification 21.3%); FM-1.2 role disobedience, FM-1.5 termination unawareness, FM-2.2 fail-to-clarify, FM-2.3 derailment, FM-2.4 information withholding, FM-3.2/3.3 verification failures; ChatDev 33% success despite verifiers. HIGH confidence. https://arxiv.org/html/2503.13657v2
- **Lost in the Middle** (Liu et al., Stanford/UC Berkeley 2023) and follow-on long-context/attention-dilution work — U-shaped attention bias, >30% accuracy drop for mid-context facts, task-defining tokens lose attention share as length grows. MEDIUM–HIGH confidence (well-replicated finding). https://arxiv.org/abs/2307.03172 (summarized via current secondary sources)
- **Anthropic / Claude prompting best practices** — be explicit and direct, don't rely on inference, imperative instructions, the "hand it to a colleague with no context" golden rule, worked examples. HIGH confidence (official docs). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices ; https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Instruction-hierarchy reliability** — "Control Illusion" (arXiv:2502.15851) and "Who is In Charge? Role Conflicts in LLM Instruction Following"; instruction priority architecturally unreliable, GPT-4 ~64% obedience, social/authority cues override intended hierarchy. Supports Pitfall 1 & 9. MEDIUM confidence. https://arxiv.org/pdf/2502.15851
- **Project constraints** — /home/colt/Desktop/fable-handoff/.planning/PROJECT.md (self-containment, mutual interface consistency, no placeholders, no silent truncation, version-agnostic + verify directives, QA DONE/NOT DONE checklist). HIGH confidence (binding spec).

---
*Pitfalls research for: multi-agent LLM system-prompt suites & knowledge-transfer documentation*
*Researched: 2026-07-07*
