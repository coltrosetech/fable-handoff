#!/usr/bin/env python3
"""Fable Handoff suite validator — the CI gate.

Enforces the suite's structural invariants deterministically:

  1. MATRIX    — every canonical interface (ORCHESTRATOR.md §1) appears in the
                 INTERFACES section of exactly its endpoint agents (mirror rule).
  2. SECTIONS  — every AGENT_*.md contains the six mandatory H2 sections in order.
  3. HARNESS   — every agent has a .claude/agents/ counterpart whose frontmatter
                 is valid (exactly `name` + `description`, unique kebab-case name)
                 and whose body from "## ROLE" onward is byte-identical to the
                 source (parity rule: only frontmatter + preamble may differ).
  4. HYGIENE   — no placeholder filler, no stale "same directory" references.

Exit code 0 = suite consistent; 1 = violations (printed).
Run from anywhere: paths resolve relative to the repository root.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []

REQUIRED_HEADINGS = [
    "## ROLE",
    "## METHODOLOGY",
    "## DECISION TREE",
    "## OUTPUT FORMAT",
    "## INTERFACES WITH OTHER AGENTS",
    "## QUALITY GATE",
]

PLACEHOLDER_PATTERNS = ["similar to above", "as before", "TBD", "[insert", "[fill"]


def err(msg: str) -> None:
    ERRORS.append(msg)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


# --------------------------------------------------------------------------
# Load the canonical matrix from ORCHESTRATOR.md §1
# --------------------------------------------------------------------------
def load_matrix(orch_text: str) -> dict[str, tuple[set[str], bool]]:
    """Return {interface_id: (endpoint_agent_tokens, is_universal)}."""
    matrix: dict[str, tuple[set[str], bool]] = {}
    for line in orch_text.splitlines():
        m = re.match(r"^\|\s*(I-\d{2})\s*\|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) < 3:
            err(f"ORCHESTRATOR.md: malformed matrix row: {line!r}")
            continue
        iid, frm, to = cells[0], cells[1], cells[2]
        universal = "ALL" in frm or "ALL" in to
        endpoints: set[str] = set()
        for cell in (frm, to):
            if "ALL" in cell:
                continue
            for token in cell.split(","):
                token = token.strip()
                if token and token != "COORDINATOR":
                    endpoints.add(token)
        if iid in matrix:
            err(f"ORCHESTRATOR.md: duplicate matrix row for {iid}")
        matrix[iid] = (endpoints, universal)
    return matrix


# --------------------------------------------------------------------------
# Per-agent parsing
# --------------------------------------------------------------------------
def interfaces_section(text: str, fname: str) -> str:
    start = text.find("## INTERFACES WITH OTHER AGENTS")
    if start < 0:
        err(f"{fname}: INTERFACES WITH OTHER AGENTS section missing")
        return ""
    rest = text[start + len("## INTERFACES WITH OTHER AGENTS"):]
    nxt = rest.find("\n## ")
    return rest if nxt < 0 else rest[:nxt]


def check_headings(text: str, fname: str) -> None:
    found = [l.rstrip() for l in text.splitlines() if l.startswith("## ")]
    if found != REQUIRED_HEADINGS:
        err(f"{fname}: H2 headings are {found}, expected exactly {REQUIRED_HEADINGS}")


def parse_frontmatter(text: str, fname: str) -> dict[str, str] | None:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{fname}: missing or malformed YAML frontmatter block")
        return None
    block = m.group(1)
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(block)
        if not isinstance(data, dict):
            err(f"{fname}: frontmatter is not a mapping")
            return None
        return {str(k): str(v) for k, v in data.items()}
    except ImportError:
        data = {}
        for line in block.splitlines():
            kv = re.match(r"^(\w+):\s*(.+)$", line)
            if kv:
                data[kv.group(1)] = kv.group(2).strip().strip('"')
        return data


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------
def main() -> int:
    orch_path = ROOT / "ORCHESTRATOR.md"
    if not orch_path.exists():
        print("FATAL: ORCHESTRATOR.md not found — wrong repository root?")
        return 1
    matrix = load_matrix(read(orch_path))
    if not matrix:
        err("ORCHESTRATOR.md: no canonical matrix rows found")

    agent_files = sorted(ROOT.glob("AGENT_*.md"))
    agents = {p.stem.replace("AGENT_", ""): p for p in agent_files}
    if not agents:
        err("no AGENT_*.md files found at repository root")

    # 1+2 — matrix mirror + section contract
    section_ids: dict[str, set[str]] = {}
    for name, path in agents.items():
        text = read(path)
        check_headings(text, path.name)
        ids = set(re.findall(r"I-\d{2}", interfaces_section(text, path.name)))
        section_ids[name] = ids
        for iid in ids:
            if iid not in matrix:
                err(f"{path.name}: references {iid} which is not in the canonical matrix")
            else:
                endpoints, universal = matrix[iid]
                if not universal and name not in endpoints:
                    err(f"{path.name}: lists {iid} but is not an endpoint (endpoints: {sorted(endpoints)})")

    for iid, (endpoints, universal) in matrix.items():
        if universal:
            continue
        for token in endpoints:
            if token not in agents:
                err(f"matrix {iid}: endpoint {token} has no AGENT_{token}.md file")
            elif iid not in section_ids.get(token, set()):
                err(f"AGENT_{token}.md: missing {iid} in INTERFACES (matrix says it is an endpoint)")

    # 3 — harness parity
    seen_names: set[str] = set()
    for name, path in agents.items():
        harness = ROOT / ".claude" / "agents" / f"fable-{name.lower()}.md"
        if not harness.exists():
            err(f"{harness.relative_to(ROOT)}: missing harness counterpart for {path.name}")
            continue
        htext = read(harness)
        fm = parse_frontmatter(htext, str(harness.relative_to(ROOT)))
        if fm is not None:
            if set(fm) != {"name", "description"}:
                err(f"{harness.name}: frontmatter keys {sorted(fm)} != ['description', 'name']")
            expected = f"fable-{name.lower()}"
            if fm.get("name") != expected:
                err(f"{harness.name}: frontmatter name {fm.get('name')!r} != {expected!r}")
            if fm.get("name") in seen_names:
                err(f"{harness.name}: duplicate subagent name {fm.get('name')!r}")
            seen_names.add(fm.get("name", ""))
            if not fm.get("description") or "\n" in fm.get("description", ""):
                err(f"{harness.name}: description missing or not single-line")
        src_body_at = read(path).find("\n## ROLE")
        tgt_body_at = htext.find("\n## ROLE")
        if src_body_at < 0 or tgt_body_at < 0:
            err(f"{harness.name}: cannot locate '## ROLE' in source or target for parity check")
        elif read(path)[src_body_at:] != htext[tgt_body_at:]:
            err(f"{harness.name}: body from '## ROLE' differs from {path.name} (parity rule broken)")

    skill = ROOT / ".claude" / "skills" / "fable-team" / "SKILL.md"
    if not skill.exists():
        err(".claude/skills/fable-team/SKILL.md missing")
    else:
        stext = read(skill)
        sfm = parse_frontmatter(stext, "SKILL.md")
        if sfm is not None and sfm.get("name") != "fable-team":
            err(f"SKILL.md: frontmatter name {sfm.get('name')!r} != 'fable-team'")
        roster_rows = re.findall(r"^\| fable-[a-z0-9-]+ \|", stext, re.M)
        if len(roster_rows) != len(agents):
            err(f"SKILL.md: roster lists {len(roster_rows)} subagents, repo has {len(agents)} agents")

    # 4 — hygiene
    # CLAUDE.md is generated by gsd-tools and legitimately *quotes* forbidden
    # placeholder phrases as documentation, so it is excluded from this scan.
    hygiene_targets = [p for p in ROOT.glob("*.md") if p.name != "CLAUDE.md"]
    hygiene_targets += list((ROOT / ".claude").rglob("*.md"))
    for path in hygiene_targets:
        text = read(path)
        rel = path.relative_to(ROOT)
        for pat in PLACEHOLDER_PATTERNS:
            if pat in text:
                err(f"{rel}: placeholder pattern {pat!r} found")
        if str(rel).startswith(".claude") and "same directory" in text:
            err(f"{rel}: stale 'same directory' reference (must say repository root)")

    # ----------------------------------------------------------------------
    if ERRORS:
        print(f"FAIL — {len(ERRORS)} violation(s):\n")
        for e in ERRORS:
            print(f"  ✗ {e}")
        return 1
    print(
        f"PASS — {len(agents)} agents, {len(matrix)} canonical interfaces mirrored, "
        f"harness parity + frontmatter valid, hygiene clean."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
