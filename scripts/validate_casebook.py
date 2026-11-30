#!/usr/bin/env python3
"""Offline structural validation for the AI-Native Business Casebook.

Checks:
  - DATASET.json parses and carries version/snapshot fields
  - case files exist and pinned URLs use the immutable tag
  - taxonomy vocabulary is valid across case-level and entity-level records
  - INDEX.md / README.md relative links resolve
  - each case has Quick Reference, Evidence Register and numbered Sources
  - Claim IDs are unique; register -> source and source -> claim mappings resolve

No third-party dependencies. Run from anywhere: python scripts/validate_casebook.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def err(message):
    errors.append(message)


def parse_taxonomy():
    vocab = {}
    current = None
    text = (ROOT / "TAXONOMY.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        section = re.match(r"^## \d+\..*?\(`([a-z_]+)`\)", line)
        if section:
            current = section.group(1)
            vocab[current] = set()
            continue
        if line.startswith("## "):
            current = None
            continue
        if current and line.startswith("|"):
            value = re.match(r"^\| `([a-z0-9-]+)` \|", line)
            if value:
                vocab[current].add(value.group(1))
    if len(vocab) != 6:
        err(f"TAXONOMY.md: expected 6 controlled dimensions, found {len(vocab)}: {sorted(vocab)}")
    return vocab


def check_values(values, where, vocab):
    if not isinstance(values, dict):
        err(f"{where}: classification must be an object")
        return
    for dimension, raw in values.items():
        if dimension not in vocab:
            err(f"{where}: unknown dimension '{dimension}'")
            continue
        seq = raw if isinstance(raw, list) else [raw]
        for value in seq:
            if value not in vocab[dimension]:
                err(f"{where}: '{value}' is not in vocabulary for {dimension}")


def check_links(markdown_file):
    text = (ROOT / markdown_file).read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (ROOT / clean).exists():
            err(f"{markdown_file}: broken link '{target}'")


def check_case(path, vocab):
    text = path.read_text(encoding="utf-8")
    name = path.name
    for marker in (
        "## Quick Reference",
        "**Canonical Source:**",
        "## Case Metadata",
        "### Evidence Register",
        "### Sources",
        "## What Would Change My Assessment?",
        "## Post-Launch Developments",
    ):
        if marker not in text:
            err(f"{name}: missing '{marker}'")

    claim_ids = []
    in_register = False
    register_rows = []
    for line in text.splitlines():
        if line.startswith("### Evidence Register"):
            in_register = True
            continue
        if in_register and line.startswith("### "):
            in_register = False
        if in_register and line.startswith("| "):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or cells[0] in ("ID", "---"):
                continue
            if re.fullmatch(r"[A-Z]{1,2}\d{3}", cells[0]):
                claim_ids.append(cells[0])
                register_rows.append(line)

    if not claim_ids:
        err(f"{name}: Evidence Register has no claim IDs")
    if len(claim_ids) != len(set(claim_ids)):
        duplicates = sorted({c for c in claim_ids if claim_ids.count(c) > 1})
        err(f"{name}: duplicate claim IDs {duplicates}")

    source_defs = set(re.findall(r"^- \*\*(S0\d)\*\*", text, re.M))
    if len(source_defs) < 3:
        err(f"{name}: fewer than 3 numbered sources defined")

    for line in register_rows:
        for ref in set(re.findall(r"\bS0\d\b", line)):
            if ref not in source_defs:
                err(f"{name}: register references undefined source {ref}")

    id_set = set(claim_ids)
    for line in text.splitlines():
        if not re.match(r"^- \*\*S0\d\*\*", line):
            continue
        lower = line.lower()
        has_supports = "supports" in lower
        if not has_supports and not ("context" in lower or "provenance" in lower):
            err(f"{name}: source line has no Supports and no context/provenance marker: {line[:60]}")
        if has_supports:
            tail = re.split(r"supports\s*", line, maxsplit=1, flags=re.I)[1]
            for ref in re.findall(r"\b[A-Z]{1,2}\d{3}\b", tail):
                if ref not in id_set:
                    err(f"{name}: source references undefined claim {ref}")


def main():
    if not (ROOT / "DATASET.json").exists():
        err("DATASET.json is missing")
        return finish()

    try:
        data = json.loads((ROOT / "DATASET.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        err(f"DATASET.json is not valid JSON: {exc}")
        return finish()

    for key in ("dataset_version", "schema_version", "snapshot_date"):
        if not data.get(key):
            err(f"DATASET.json: missing '{key}'")

    vocab = parse_taxonomy()
    cases = data.get("cases", [])
    if len(cases) != 5:
        err(f"DATASET.json: expected 5 cases, found {len(cases)}")

    pinned_base = data.get("pinned_base_url", "").rstrip("/") + "/"
    for case in cases:
        cid = case.get("id", "?")
        rel = case.get("file", "")
        if not (ROOT / rel).exists():
            err(f"{cid}: case file '{rel}' does not exist")
        if not str(case.get("pinned_url", "")).startswith(pinned_base):
            err(f"{cid}: pinned_url does not use pinned_base_url")
        check_values(case.get("classification", {}), f"{cid}.classification", vocab)
        for entity in case.get("entities", []):
            ename = entity.get("name", "?")
            records = entity.get("classifications", [])
            if not records:
                err(f"{cid}/{ename}: no time-stamped classifications")
            for rec in records:
                where = f"{cid}/{ename}[{rec.get('period', '?')}]"
                if not rec.get("period") or not rec.get("as_of"):
                    err(f"{where}: period and as_of are required")
                check_values(rec.get("primary", {}), f"{where}.primary", vocab)
                check_values(rec.get("secondary", {}), f"{where}.secondary", vocab)

    check_links("INDEX.md")
    check_links("README.md")
    for path in sorted((ROOT / "cases").glob("*.md")):
        check_case(path, vocab)

    for md in ROOT.glob("*.md"):
        if "last_verified" in md.read_text(encoding="utf-8"):
            err(f"{md.name}: stale 'last_verified' field; use sources_last_checked")

    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    if "version:" not in cff or "preferred-citation:" not in cff:
        err("CITATION.cff: missing version or preferred-citation")

    finish()


def finish():
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f"  - {item}")
        sys.exit(1)
    print("PASS: dataset, taxonomy, links, metadata and evidence registers are consistent")


if __name__ == "__main__":
    main()
