# Architecture Research

**Domain:** Orchestration-level architecture for a multi-agent LLM system-prompt suite (1 COORDINATOR + 10 fixed specialists), expressed purely as documents/prompts — no executable orchestration code
**Researched:** 2026-07-07
**Confidence:** MEDIUM-HIGH — supervisor/orchestrator-worker patterns and the core delegation-envelope fields are HIGH (Anthropic engineering post, LangGraph/OpenAI docs); the tiered conflict hierarchy and the roster-specific activation DAG are synthesized recommendations (MEDIUM)

> This file informs `ORCHESTRATOR.md`. It answers three questions the downstream consumer needs: **who decides what** (COORDINATOR vs specialists), **what a lossless handoff carries** (envelope fields and why each exists), and **what order agents activate in** (dependency DAG + risk-first sequencing for a full-stack + vision-AI project).

## Standard Architecture

### System Overview

The proven top-level pattern is **orchestrator-worker** (Anthropic's own Research system, LangGraph "supervisor"): a single coordinating agent owns decomposition, routing, and synthesis; stateless specialists own domain decisions. Peer-to-peer "swarm" handoff (agents transferring control directly to each other) is faster but sacrifices the traceability and central conflict-adjudication this project requires. **Recommendation: supervisor/orchestrator-worker, not swarm.**

```
┌──────────────────────────────────────────────────────────────────────┐
│                         CONTROL PLANE                                  │
│  ┌────────────────────────────────────────────────────────────────┐  │
│  │                        COORDINATOR                              │  │
│  │  decompose · build activation DAG · route via handoff envelope │  │
│  │  adjudicate conflicts · synthesize · own the interface matrix  │  │
│  └───────────────┬────────────────────────────────────────────────┘  │
│                  │ handoff envelope (down) / receipt envelope (up)     │
├──────────────────┼────────────────────────────────────────────────────┤
│                  ▼            SPECIALIST PLANE                          │
│  ── Web tier ──────────────  ── Distributed tier ──  ── Vision-AI tier │
│  ┌──────────┐ ┌──────────┐   ┌──────────────┐ ┌──────┐  ┌────────────┐ │
│  │ Frontend │ │ Backend  │   │ Microservices│ │Buffer│  │  YOLO      │ │
│  └──────────┘ └──────────┘   └──────────────┘ └──────┘  │  BotSORT   │ │
│  ┌──────────┐                                            │  DeepStream│ │
│  │ Database │           ┌────────┐  (substrate)          │  ImageProc │ │
│  └──────────┘           │ Python │  spans vision tier    └────────────┘ │
│                         └────────┘                                      │
├────────────────────────────────────────────────────────────────────────┤
│                    SHARED ARTIFACTS (the "state")                       │
│  Interface Matrix (canonical) · Locked Decisions log · Open Questions   │
└────────────────────────────────────────────────────────────────────────┘
```

Anthropic's result validates the pattern's payoff: their orchestrator-worker system with a lead agent and parallel subagents **outperformed a single agent by 90.2%** on their internal research eval, and parallelization "cut research time by up to 90% for complex queries" (HIGH — Anthropic engineering post).

### Component Responsibilities

The core boundary: **the COORDINATOR decides *who* and *in what order*; specialists decide *how* within their domain.** The COORDINATOR never makes a domain-technical call (it does not pick the YOLO variant or the DB index strategy); a specialist never routes work or overrides another specialist's contract unilaterally.

| Component | Owns (decides) | Never decides | Communicates with |
|-----------|----------------|---------------|-------------------|
| **COORDINATOR** | Task decomposition; activation order (the DAG); which specialist owns each interface; effort budgets; conflict adjudication; final synthesis; the canonical interface matrix | Domain-internal technical choices | Every specialist (down: handoff; up: receipt) |
| **Frontend** | UI structure, client state, API consumption shape | The API contract itself (Backend owns it) | Backend (consumes API contract) |
| **Backend** | API contract, request handling, service logic, ingestion of vision events | DB schema internals; event schema (Buffer/vision own it) | Database, Buffer, Microservices, Frontend |
| **Database** | Schema, indexes, migrations, storage model | How services query beyond the contract | Backend, Microservices |
| **Microservices** | Service boundaries, inter-service protocols, deployment topology | Business logic inside a service | Backend, Buffer, Database |
| **Buffer** | Queue/stream topology, event envelope, backpressure, delivery guarantees | Producer/consumer internals | Vision tier (producer), Backend/Microservices (consumers) |
| **Python** | Runtime/env conventions, packaging, glue substrate for the vision pipeline | Domain model choices of YOLO/DeepStream | YOLO, BotSORT, DeepStream, Image Processing |
| **YOLO** | Detection model choice, training/inference config, **detection event schema** | Tracking association logic; deployment optimization | Image Processing (in), BotSORT (out), DeepStream (deploy) |
| **BotSORT** | Track association, ID lifecycle, **track event schema** | Detection quality; frame preprocessing | YOLO (in), Buffer (out) |
| **DeepStream** | GPU pipeline assembly, throughput/latency optimization, deployment envelope | Model architecture; business semantics | Image Processing, YOLO, BotSORT, Python |
| **Image Processing** | Frame acquisition, preprocessing, calibration, color/format normalization | Detection semantics | Camera/source (in), YOLO + DeepStream (out) |

**One-owner rule for every interface.** Each contract (API, DB schema, event envelope, detection/track schema) has exactly **one producer/owner** and one or more named consumers. This is the single mechanism that keeps "A-delivers / B-receives" consistent across 10 independently-written prompts — mirroring OpenAI Agents SDK's "register one handoff per destination" and Anthropic's finding that vague ownership makes "agents duplicate work, leave gaps, or fail to find necessary information" (HIGH).

## Recommended Document & Interface Structure

Because deliverables are documents, the "project structure" is the prompt/document layout and the central artifact that binds them.

```
.planning/ (and delivered docs)
├── FABLE_METHODOLOGY.md         # working methodology (shared premise for all agents)
├── ORCHESTRATOR.md              # THIS file's consumer:
│   ├── activation-order spec        # the dependency DAG + risk-first sequence
│   ├── handoff-envelope template     # canonical down/up envelope schemas
│   ├── conflict-resolution protocol  # tiered adjudication + escalation
│   ├── canonical INTERFACE MATRIX    # every producer→consumer contract (single source of truth)
│   └── COORDINATOR system prompt      # full prompt, not a placeholder
└── agents/
    ├── frontend.md   backend.md   database.md   microservices.md   buffer.md
    ├── python.md     yolo.md      deepstream.md botsort.md         image-processing.md
    └── (each: ROLE · METHODOLOGY · DECISION TREE · OUTPUT FORMAT · INTERFACES · QUALITY GATE)
```

### Structure Rationale

- **The Interface Matrix is authored centrally and injected into each agent prompt.** Ten prompts written independently will drift; a single canonical matrix that each prompt's `INTERFACES` section quotes verbatim is the only way to guarantee every delivery has a matching receipt (this is the project's own stated Key Decision, and it aligns with how supervisor systems keep contracts coherent).
- **Each agent prompt's `INTERFACES` section is a *view* of the matrix, not a re-authoring.** It lists only that agent's rows (what it produces, what it consumes, and from whom) — but the wording must be copied from the matrix so both sides of a handoff read identically.
- **ORCHESTRATOR.md holds the DAG and envelope templates, not the individual agents.** Activation order and handoff format are cross-cutting; putting them in the coordinator's document keeps specialists free of routing logic they must not own.

## Architectural Patterns

### Pattern 1: Orchestrator-Worker (supervisor) with synchronous fan-out/fan-in

**What:** COORDINATOR analyzes the request, plans, and spawns specialists; specialists work in isolated contexts and report back; COORDINATOR synthesizes and decides whether more work is needed. Anthropic runs this loop synchronously — "lead agents execute subagents synchronously, waiting for each set of subagents to complete before proceeding."

**When to use:** Any request that spans more than one domain (nearly all full-stack + vision-AI work). Single-domain requests skip decomposition — Anthropic's scaling rule: "Simple fact-finding requires just 1 agent... direct comparisons might need 2-4 subagents."

**Trade-offs:** Central traceability and one place to adjudicate conflicts (pro); the COORDINATOR is a serialization point and can bottleneck (con). Accept the bottleneck for coherence — it is why supervisor beats swarm for this project.

**Envelope-driven delegation (down):**
```yaml
handoff:                      # COORDINATOR → specialist
  from: COORDINATOR
  to: BotSORT
  objective: >                # WHY: Anthropic's #1 lesson — vague objectives cause misinterpretation
    Define the track-event schema and ID lifecycle for multi-object tracking
    fed by the YOLO detection stream.
  context:                    # WHY: lossless transfer; the receiver has zero prior conversation
    upstream_contract: detection-event v1 (owned by YOLO)
    target_hardware: RTX 5080, 15 fps @ 1280x720
  decisions:                  # WHY: locked upstream constraints — non-negotiable, prevents re-litigation
    - "Detection schema is frozen at v1; do not request changes without escalation."
  deliverables:               # WHY: fan-in consistency — exact shape the COORDINATOR will aggregate
    - track-event schema (fields, types, versioned)
    - ID-reuse / re-entry policy
  acceptance_criteria:        # WHY: testable done-ness; a handoff without this can't be quality-gated
    - "Every track event references a valid detection id."
    - "Schema round-trips through Buffer's envelope without loss."
  boundaries:                 # WHY: prevents duplicate/overlapping work between specialists
    out_of_scope: [detection quality, frame preprocessing, deployment tuning]
  tools_sources: "Prefer official BoT-SORT/DeepStream tracker docs; verify current versions."
  effort_budget: medium        # WHY: scale effort to complexity (Anthropic scaling heuristic)
  schema_version: 1            # WHY: consumer model may differ; envelope must be version-pinned
```

**Receipt (up):**
```yaml
receipt:                      # specialist → COORDINATOR
  from: BotSORT
  status: complete | blocked | needs_input   # WHY: routes fan-in; blocked/needs_input diverts to handling
  deliverables: [track-event-schema-v1]
  decisions_made:             # WHY: promoted by COORDINATOR into the locked-decisions log
    - "Track IDs are monotonic; re-entries get a new id with a prev_id link."
  assumptions:                # WHY: surfaces silent premises that could break downstream
    - "Buffer preserves event ordering per camera."
  open_questions:             # WHY: honest uncertainty beats a confident guess; feeds next envelope
    - "Does Backend need soft-deleted tracks retained? (routes to Backend)"
  produces_contract: track-event v1   # WHY: registers the interface for downstream consumers
  confidence: HIGH | MEDIUM | LOW
```

### Pattern 2: Dependency-DAG activation with risk-first ordering

**What:** COORDINATOR decomposes the request into a directed acyclic graph where **edges are interface dependencies** (an edge A→B means B consumes a contract A produces). Execution is a topological sort (Kahn's algorithm): zero-in-degree nodes activate first and in parallel; a node activates only once every contract it consumes exists. **Risk is the tiebreaker on the critical path** — among nodes that *could* run, the one whose failure would force the most rework runs first (critical-path + risk-integrated scheduling).

**When to use:** Every multi-domain request. The DAG is rebuilt per request from the actual interfaces involved.

**Trade-offs:** Surfaces deadlocks at planning time and enables parallelism (pro); requires the COORDINATOR to name interfaces up front, which is exactly its job (acceptable).

**Concrete DAG for a full-stack + vision-AI project (this roster):**
```
                       Image Processing ──┐
                            │             │
                            ▼             ▼
   (Python substrate)     YOLO ───────► DeepStream        [VISION-AI TIER — highest risk]
                            │             │  (deployment/throughput envelope)
                            ▼             │
                         BotSORT ─────────┘
                            │
                    emits: track-event contract  ◄── KEYSTONE INTERFACE
                            │
              ┌─────────────┼──────────────┐
              ▼             ▼               ▼
           Buffer       Database        Microservices
        (event topo)   (schema)        (boundaries)
              │             │               │
              └──────►  Backend  ◄──────────┘
                          │  emits: API contract
                          ▼
                       Frontend
```

**Why this order — risk-first rationale (opinionated):**
1. **Vision-AI tier goes first because it carries the most uncertainty and the largest blast radius.** Whether YOLO + BotSORT + DeepStream can hit the accuracy *and* throughput target on the target GPU is the make-or-break feasibility question, and the **track-event schema it emits is the keystone interface** — Buffer topology, DB schema, Backend ingestion, and Frontend display are all shaped by the rate and structure of those events. Resolve it before anything downstream is committed. This is textbook risk-first / critical-path prioritization.
2. **Data + transport tier next** (Buffer, Database, Microservices in parallel) — all three consume the now-frozen event contract and can proceed independently of each other.
3. **Backend** activates once Buffer + Database + Microservices contracts exist; it produces the API contract.
4. **Frontend last** — pure consumer of the API contract; lowest risk, lowest blast radius, so deferring it costs nothing.
5. **Python is a substrate, not a sequenced node** — its conventions must exist before the vision tier writes code, so treat it as a prerequisite injected into the vision-tier envelopes rather than a DAG node with its own deliverable.

> Reconciliation rule for ORCHESTRATOR.md: **topological order is mandatory (never violate a dependency edge); risk is the tiebreaker only among nodes already unblocked.** You cannot run Frontend before Backend to "de-risk" it — the edge forbids it. But among the three unblocked data-tier nodes, start with whichever the request makes riskiest (usually Buffer, since delivery-guarantee mistakes are expensive to unwind).

### Pattern 3: Tiered conflict resolution (evidence → precedence → escalation)

**What:** When two specialists produce contradictory contracts or recommendations, the COORDINATOR runs a fixed ladder rather than picking by authority or majority vote:

1. **Reconcile at the interface first.** Most "conflicts" are contract mismatches. Have both parties restate the disputed field against the canonical matrix; often one side simply misread the contract.
2. **Evidence-based adjudication.** Each side submits a Toulmin-style argument — *claim + evidence + warrant* (why the evidence supports the claim). The COORDINATOR decides on the strength of grounded evidence, not seniority. (Evidence-driven debate and arbitrator-agent adjudication are the documented mechanisms; majority vote is explicitly weaker than evidence-based minority selection.)
3. **Precedence rules when evidence is balanced.** A published decision hierarchy breaks ties deterministically:
   - The **contract owner** wins disputes about their own contract (Buffer wins on event-envelope shape; Database wins on schema).
   - The agent **closest to the binding constraint** wins (DeepStream wins a throughput dispute; Image Processing wins a calibration dispute).
   - **Non-functional constraints outrank convenience** (a latency/throughput budget beats a "nicer API" preference).
4. **Escalate to human** for high-stakes or genuinely undecidable conflicts, presenting the framed arguments — "escalate the conflict to a human operator... necessary for high-stakes decisions."

**Every resolution is logged as a locked Decision** and thereby becomes a non-negotiable `decisions:` field in all subsequent handoff envelopes. This is what stops the same conflict from re-emerging two agents later.

**When to use:** Any contradiction the COORDINATOR detects during fan-in synthesis.

**Trade-offs:** The ladder adds coordinator work (pro: decisions are auditable and stable; con: latency) — acceptable because unadjudicated conflicts cause the rewrites this project is designed to prevent.

## Data Flow

### Request Flow

```
[New project request]
        ↓
COORDINATOR: decompose → name interfaces → build activation DAG → assign owners
        ↓  (handoff envelope per unblocked node, fanned out in parallel)
[Vision-AI tier] → produces track-event contract ──┐
        ↓  (receipts fan in; COORDINATOR synthesizes, locks decisions)   │
COORDINATOR: unblock next DAG layer ◄──────────────┘
        ↓
[Data/transport tier] → [Backend] → [Frontend]
        ↓  (each layer: handoff down, receipt up, synthesize, unblock)
COORDINATOR: final synthesis → completeness checklist → deliver
```

### State Management

The "state" is three shared artifacts the COORDINATOR curates; specialists read them via their envelopes and never mutate them directly:

```
   Interface Matrix ──(injected into)──► agent INTERFACES sections
   Locked Decisions ──(fed into)──────► every handoff `decisions:` field
   Open Questions ───(routed to)──────► the owning agent's next envelope
        ▲                                        │
        └──────── receipts update them ──────────┘
```

### Key Data Flows

1. **Keystone-first flow:** the vision tier's track-event contract is produced early and frozen; every downstream envelope carries it as a locked decision, so Buffer/DB/Backend/Frontend build against a stable shape rather than a moving target.
2. **Fan-out / fan-in symmetry:** the down-envelope's `deliverables` + `acceptance_criteria` must exactly match the up-receipt's `deliverables` + `status`, so aggregation is mechanical. Anthropic's guidance: enforce "a consistent schema across all parallel agents" for both directions.
3. **Conflict → decision promotion:** a resolved conflict flows from the adjudication ladder into the Locked Decisions artifact, then propagates forward through envelopes — one-way, never re-opened without escalation.

## Scaling Considerations

Here "scale" is roster size and request complexity, not user count.

| Scale | Architecture adjustments |
|-------|--------------------------|
| 1 domain, simple request | Skip decomposition — COORDINATOR routes to a single specialist (Anthropic: "just 1 agent"). Don't pay orchestration overhead. |
| Multi-domain (this project's norm) | Full orchestrator-worker with DAG + envelopes; fan out each unblocked layer in parallel. |
| Very large / many contracts | Introduce **tier sub-coordinators** (a vision-tier lead, a web-tier lead) under the COORDINATOR — hierarchical supervision — so the top coordinator's context and adjudication load stay bounded. Only add this when a flat roster's contracts exceed what one coordinator can hold coherently. |

### Scaling Priorities

1. **First bottleneck — coordinator context/attention.** As contracts multiply, the COORDINATOR's synthesis degrades. Fix by tightening envelopes (less prose, only decisions + contracts) and, if needed, spawning fresh coordinator context with "careful handoffs" that retrieve the stored plan from memory (Anthropic's documented long-run technique).
2. **Second bottleneck — synchronous serialization.** The synchronous fan-in blocks a whole layer on the slowest specialist. Fix by widening parallelism *within* a DAG layer (all zero-in-degree siblings at once), which is already the pattern — not by breaking dependency edges.

## Anti-Patterns

### Anti-Pattern 1: Vague or scope-less delegation

**What people do:** Hand a specialist a one-line objective ("design the tracking") with no boundaries or output format.
**Why it's wrong:** Anthropic observed exactly this — vague instructions meant "subagents misinterpreted the task," and without boundaries "agents duplicate work, leave gaps." Their chip-shortage run had two subagents duplicate 2025 supply-chain work while the actual gap went unfilled.
**Do this instead:** Every envelope carries `objective`, `deliverables`, `acceptance_criteria`, and `boundaries.out_of_scope`. No exceptions.

### Anti-Pattern 2: Peer-to-peer contract changes without the coordinator

**What people do:** BotSORT decides the detection schema is inconvenient and negotiates a change directly with YOLO.
**Why it's wrong:** The change never reaches the matrix or the locked-decisions log; Buffer and Backend, already building against the old contract, silently break. Direct swarm handoffs "sacrifice traceability."
**Do this instead:** Contract-change requests route *up* to the COORDINATOR as an `open_question`; the coordinator adjudicates, updates the matrix, and re-emits envelopes. Contracts change in one place or not at all.

### Anti-Pattern 3: Conflict resolution by authority or majority

**What people do:** Coordinator picks the "senior" agent's answer, or goes with whichever position two of three agents share.
**Why it's wrong:** Majority vote is documented to underperform evidence-based adjudication — popular answers are often the wrong ones, and authority isn't evidence.
**Do this instead:** Run the tiered ladder (evidence → precedence → escalation); decide on grounded warrants, and log the decision so it stays resolved.

### Anti-Pattern 4: Front-loading the low-risk, dependency-free work

**What people do:** Start with Frontend or DB schema because they feel concrete, deferring the "hard" vision feasibility.
**Why it's wrong:** It inverts risk-first ordering. The keystone contract (track events) is still unknown, so early Frontend/DB work is built on assumptions that the vision tier may invalidate — the exact rework risk-first sequencing exists to avoid.
**Do this instead:** Topologically valid order with risk as the tiebreaker on the critical path — vision tier and its keystone contract first, Frontend last.

## Integration Points

### External references (patterns adopted from)

| Source pattern | What we adopt | Notes |
|----------------|---------------|-------|
| Anthropic orchestrator-worker | Lead-plans/subagents-execute; four mandatory delegation fields (objective, output format, tool/source guidance, boundaries); scale-effort-to-complexity | HIGH — official engineering post |
| LangGraph supervisor vs swarm | Choose supervisor for traceability + central adjudication over swarm speed | HIGH — LangGraph docs |
| OpenAI Agents SDK handoffs | One registered handoff per destination (one-owner rule); typed input schema per handoff (envelope schema) | HIGH — SDK docs |
| PRAXIS schema-validated envelopes | Versioned envelope with from/to/provenance/schema-version rather than free text | MEDIUM — research paper |
| Evidence-driven debate / arbitrator agent | Toulmin claim+evidence+warrant adjudication; binding arbitration; human escalation | MEDIUM — multiple papers |
| DAG orchestration + CPM | Topological (Kahn) activation with risk-integrated critical-path ordering | MEDIUM-HIGH — well-established |

### Internal boundaries (the interface matrix — canonical, single-owner)

| Contract (interface) | Owner (produces) | Consumers (receive) |
|----------------------|------------------|---------------------|
| Frame/preprocessed stream | Image Processing | YOLO, DeepStream |
| Detection-event schema | YOLO | BotSORT, DeepStream |
| Track-event schema (**keystone**) | BotSORT | Buffer, Backend |
| Deployment/throughput envelope | DeepStream | Python, COORDINATOR (feasibility) |
| Runtime/packaging conventions | Python | YOLO, BotSORT, DeepStream, Image Processing |
| Event queue/stream envelope | Buffer | Backend, Microservices |
| DB schema | Database | Backend, Microservices |
| Service boundaries/protocols | Microservices | Backend, Buffer, Database |
| API contract | Backend | Frontend |
| UI/client contract | Frontend | (terminal consumer) |

> This matrix is the artifact that must be authored once in ORCHESTRATOR.md and quoted verbatim into each agent's `INTERFACES` section. Every row has exactly one owner; every consumer is named. Consistency of "A-delivers / B-receives" is guaranteed by this single-source construction, not by hoping ten prompts agree.

## Sources

- [How we built our multi-agent research system — Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system) — orchestrator-worker pattern; the four delegation-envelope fields ("an objective, an output format, guidance on the tools and sources to use, and clear task boundaries"); duplication/gap failure modes; scale-effort-to-complexity; 90.2% eval uplift; synchronous fan-out; long-run handoff via memory. HIGH.
- [Anthropic multi-agent write-up — Simon Willison notes](https://simonwillison.net/2025/Jun/14/multi-agent-research-system/) — independent corroboration. MEDIUM.
- [Multi-Agent Orchestration in LangGraph: Supervisor vs Swarm (Focused)](https://focused.io/lab/multi-agent-orchestration-in-langgraph-supervisor-vs-swarm-tradeoffs-and-architecture) and [DEV mirror](https://dev.to/focused_dot_io/multi-agent-orchestration-in-langgraph-supervisor-vs-swarm-tradeoffs-and-architecture-1b7e) — supervisor traceability vs swarm speed; "start with supervisor." HIGH.
- [Handoffs — OpenAI Agents SDK](https://openai.github.io/openai-agents-js/guides/handoffs/) and [Orchestration and handoffs — OpenAI](https://developers.openai.com/api/docs/guides/agents/orchestration) — one-handoff-per-destination; typed inputType schema as the handoff contract; input filtering. HIGH.
- [Hierarchical Process — CrewAI docs](https://docs.crewai.com/en/learn/hierarchical-process) and [Why CrewAI's Manager-Worker Architecture Fails — Towards Data Science](https://towardsdatascience.com/why-crewais-manager-worker-architecture-fails-and-how-to-fix-it/) — manager-delegates vs sequential-context-passing; failure mode when routing logic is weak (motivates explicit DAG + envelopes). MEDIUM.
- [Handoff Skill: Structured Context Transfer — AgentPatterns.ai](https://www.agentpatterns.ai/agent-design/handoff-skill-context-transfer/) and [What Is the Agent Handoff Pattern — MindStudio](https://www.mindstudio.ai/blog/what-is-agent-handoff-pattern) — decisions as non-negotiable constraints; status field in every output; fan-out/fan-in schema consistency; route errors to a handler. MEDIUM.
- [Agent Conflict Resolution Mechanisms — apxml](https://apxml.com/courses/multi-agent-llm-systems-design-implementation/chapter-3-agent-communication-coordination/multi-agent-conflict-resolution) and [Auditing Multi-Agent LLM Reasoning Trees Outperforms Majority Vote and LLM-as-Judge (arXiv 2602.09341)](https://arxiv.org/abs/2602.09341) — arbitrator/binding decision; evidence-based over majority; human escalation; Toulmin-style evidence inspection. MEDIUM.
- [DAG Orchestration — EmergentMind](https://www.emergentmind.com/topics/directed-acyclic-graph-dag-orchestration) and [Critical Path Method — Asana 2026 guide](https://asana.com/resources/critical-path-method) — topological sort (Kahn), parallel zero-in-degree execution, deadlock-at-planning-time; critical path + risk-integrated scheduling. MEDIUM-HIGH.

---
*Architecture research for: orchestration-level design of a documentation-only multi-agent LLM prompt suite (COORDINATOR + 10 specialists)*
*Researched: 2026-07-07*
