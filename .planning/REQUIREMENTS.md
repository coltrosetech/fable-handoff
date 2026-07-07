# Requirements: Fable Handoff — v1.1 Executable Harness

**Defined:** 2026-07-07
**Core Value:** Any capable LLM, given only these documents, can plan and execute software projects indistinguishably from Fable 5's working style.
**Milestone goal:** The v1.0 prompt suite becomes directly executable in Claude Code — subagents + coordinator skill + usage guide — without forking the source documents' content.

## v1.1 Requirements

### Harness

- [ ] **HARN-01**: `.claude/agents/` contains 10 subagent definitions (fable-frontend, fable-backend, fable-database, fable-microservices, fable-buffer, fable-python, fable-yolo, fable-deepstream, fable-botsort, fable-imageproc) with valid frontmatter: unique kebab-case `name`, one-line delegation-ready `description`
- [ ] **HARN-02**: Each subagent body preserves its source AGENT_*.md six-section system prompt with content parity — the only permitted changes are the frontmatter addition and path-reference adaptation ("same directory" → repository-root paths)
- [ ] **HARN-03**: `.claude/skills/fable-team/SKILL.md` implements the COORDINATOR protocol as an invocable project skill: wave activation order, handoff envelope enforcement, conflict adjudication, delegation to the 10 subagents by name
- [ ] **HARN-04**: HARNESS.md at project root documents installation, invocation, and the harness↔source-document relationship
- [ ] **HARN-05**: Verification pass — every harness file parses (valid YAML frontmatter), no stale relative references, six sections + interface rows intact in all 10 subagent bodies

## v2 Requirements

### Extensions

- **EXT-01**: Additional agent prompts (DevOps, Mobile, Security) following the same template

## Out of Scope

| Feature | Reason |
|---------|--------|
| Modifying v1.0 source documents' substance | Harness derives from them; source stays canonical (single source of truth) |
| Tool/model restrictions in subagent frontmatter | Operational tuning is deployment-specific; defaults inherit everything — restrict per project later |
| CI or automated test infrastructure for the harness | Verification is a one-shot audit here; CI belongs to a consuming project |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| HARN-01 | Phase 4 | Pending |
| HARN-02 | Phase 4 | Pending |
| HARN-03 | Phase 4 | Pending |
| HARN-04 | Phase 4 | Pending |
| HARN-05 | Phase 4 | Pending |

**Coverage:**
- v1.1 requirements: 5 total
- Mapped to phases: 5
- Unmapped: 0 ✓

---
*Requirements defined: 2026-07-07*
*Last updated: 2026-07-07 after v1.0 completion*
