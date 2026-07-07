---
name: Agent / interface proposal
about: Propose a new specialist agent or a new/changed interface between existing agents
title: "[proposal] "
labels: enhancement
---

## What and why

<!-- The domain gap: which real task cannot be routed to any existing agent (or which artifact exchange is missing from the canonical matrix)? -->

## Roster fit

<!-- Why this can't live inside an existing agent's ROLE. Check the 16 current agents in README.md first. -->

## Matrix impact

<!-- Proposed interface rows in canonical form:
| I-xx | FROM | TO | Artifact | Core contents |
Both directions considered — what does each endpoint receive AND deliver? Which existing agents' INTERFACES sections change? -->

## Perishability

<!-- How fast does this domain decay? If months (like SEO/GEO/ASO/DevOps/Mobile/Security), the prompt must carry the Currency Protocol + audit-before-prescribe pattern. -->

## Checklist

- [ ] Not routable to an existing agent
- [ ] Interface rows drafted with both endpoints
- [ ] I'm aware every endpoint file (source + harness copy) must be updated and `scripts/validate_suite.py` must pass
