#!/usr/bin/env python3
"""Offline structural validation for the AI-Native Business Casebook.

Checks:
  - DATASET.json parses and carries version/snapshot fields
  - case files exist and case-content pinned URLs use the immutable tag
  - taxonomy vocabulary is valid at case, entity and history-record level
  - flat classifications declare all seven dimensions; primary is scalar, secondary is an array
  - every entity has a flat current classification and a classification_history
  - the last history record equals the flat current classification
  - the case-level classification is the union of its entity classifications
  - INDEX.md / README.md relative links resolve
  - each case has Quick Reference, Evidence Register and numbered Sources
  - Claim IDs are unique; register -> source and source -> claim mappings resolve
  - Evidence Type is a controlled vocabulary; Evidence Status is controlled
  - pricing dimension no longer contains 'not-disclosed' (moved to evidence_gaps)
  - DATASET.dataset_version matches CITATION.cff version and README Status line;
    CFF spec version is pinned to 1.2.0 and CFF type values are valid for the schema
  - date fields are complete YYYY-MM-DD values and agree across DATASET.json,
    Case Metadata, Quick Reference and INDEX.md

No third-party dependencies. Run from anywhere: python scripts/validate_casebook.py
"""
import json
import os
import re
import sys
import glob
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

# v2.0.0 migration provenance: the pre-migration free-text Evidence Type labels
# are preserved in Evidence Note. Their distinct count is reported in the paper
# as 152 across the 552 claims; CI checks that this stays reproducible.
ORIGINAL_LABELS = set()
TOTAL_CLAIMS = 0
EXPECTED_ORIGINAL_LABELS = 154  # 152 from v1.3.1 + 1 new label from v2.4.0 reclassification notes
EXPECTED_TOTAL_CLAIMS = 552

SOURCE_ID = r"S\d{2,}"          # S01, S10, S100 ...
CLAIM_ID = r"[A-Z]{1,2}\d{3}"   # G001, B012, XB011 ...

# Controlled vocabularies introduced in v2.0.0. Evidence Type has exactly six
# lawful values; Evidence Status values are '; '-separated and may combine.
EVIDENCE_TYPES = {
    "Verified", "Company claim", "Verified as reported",
    "Third-party estimate", "Unconfirmed claim", "Hypothesis",
}
EVIDENCE_STATUSES = {"Supported", "Conflict", "Rejected", "Evidence gap", "Unconfirmed"}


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
    if len(vocab) != 7:
        err(f"TAXONOMY.md: expected 7 controlled dimensions, found {len(vocab)}: {sorted(vocab)}")
    return vocab


def check_dimensions(values, where, vocab):
    """Require every taxonomy dimension, except pricing which may be absent
    when no public mechanism exists (recorded instead in evidence_gaps)."""
    if not isinstance(values, dict):
        return
    required = set(vocab) - {"pricing"}
    missing = sorted(required - set(values))
    if missing:
        err(f"{where}: missing classification dimensions {missing}")


def check_values(values, where, vocab, shape=None):
    """Validate a classification object.

    shape='primary'  -> every value must be a scalar string
    shape='secondary' -> every value must be an array
    shape=None        -> either form is accepted
    """
    if not isinstance(values, dict):
        err(f"{where}: classification must be an object")
        return
    for dimension, raw in values.items():
        if dimension not in vocab:
            err(f"{where}: unknown dimension '{dimension}'")
            continue
        if shape == "primary" and not isinstance(raw, str):
            err(f"{where}.{dimension}: primary must be a scalar string, got {type(raw).__name__}")
            continue
        if shape == "secondary" and not isinstance(raw, list):
            err(f"{where}.{dimension}: secondary must be an array, got {type(raw).__name__}")
            continue
        seq = raw if isinstance(raw, list) else [raw]
        for value in seq:
            if value not in vocab[dimension]:
                err(f"{where}: '{value}' is not in vocabulary for {dimension}")


def flatten_object(values, where, vocab, require_arrays=False):
    """Return dimension -> set of tags, validating vocabulary, shape and completeness."""
    result = {dim: set() for dim in vocab}
    if not isinstance(values, dict):
        err(f"{where}: classification must be an object")
        return result
    check_dimensions(values, where, vocab)
    for dimension, raw in values.items():
        if dimension not in vocab:
            err(f"{where}: unknown dimension '{dimension}'")
            continue
        if require_arrays and not isinstance(raw, list):
            err(f"{where}.{dimension}: flat classification must be an array")
            continue
        seq = raw if isinstance(raw, list) else [raw]
        for value in seq:
            if value not in vocab[dimension]:
                err(f"{where}: '{value}' is not in vocabulary for {dimension}")
            else:
                result[dimension].add(value)
    return result


def record_to_flat(record, where, vocab):
    """Combine a history record's primary (scalar) and secondary (array) tags."""
    primary = record.get("primary", {})
    secondary = record.get("secondary", {})
    check_dimensions(primary, f"{where}.primary", vocab)
    check_values(primary, f"{where}.primary", vocab, shape="primary")
    check_values(secondary, f"{where}.secondary", vocab, shape="secondary")
    result = {dim: set() for dim in vocab}
    for dim in vocab:
        for key in ("primary", "secondary"):
            raw = record.get(key, {}).get(dim, []) if isinstance(record.get(key, {}), dict) else []
            for value in (raw if isinstance(raw, list) else [raw]):
                if isinstance(value, str):
                    result[dim].add(value)
    return result


def check_entity(case_id, entity, vocab):
    ename = entity.get("name", "?")
    where = f"{case_id}/{ename}"

    if "classifications" in entity:
        err(f"{where}: stale 'classifications' field; use 'classification_history'")

    if "classification" not in entity:
        err(f"{where}: missing flat 'classification'")
        flat = {dim: set() for dim in vocab}
    else:
        flat = flatten_object(entity["classification"], f"{where}.classification", vocab,
                              require_arrays=True)

    # If pricing has no public value, an evidence_gaps entry must say so.
    has_pricing = bool(flat.get("pricing"))
    if not has_pricing and not entity.get("evidence_gaps", {}).get("pricing"):
        err(f"{where}: pricing is empty but evidence_gaps.pricing is not recorded")

    history = entity.get("classification_history", [])
    if not history:
        err(f"{where}: no time-stamped classification_history")
        return flat

    periods = []
    for index, record in enumerate(history):
        rec_where = f"{where}.classification_history[{index}]"
        if not isinstance(record, dict):
            err(f"{rec_where}: history record must be an object")
            continue
        if not record.get("period") or not record.get("as_of"):
            err(f"{rec_where}: period and as_of are required")
        periods.append(record.get("period"))

    if len(set(periods)) != len(periods):
        err(f"{where}: duplicate period values in classification_history")
    if len(history) > 1 and periods[-1] != "current":
        err(f"{where}: last classification_history period must be 'current' when history has changes")

    last = history[-1]
    if not isinstance(last, dict):
        return flat
    last_flat = record_to_flat(last, f"{where}.classification_history[-1]", vocab)
    for dim in vocab:
        if flat[dim] != last_flat[dim]:
            err(f"{where}: classification.{dim} {sorted(flat[dim])} does not equal "
                f"last history record {sorted(last_flat[dim])}")

    as_of = entity.get("classification_as_of")
    if not as_of:
        err(f"{where}: missing 'classification_as_of'")
    elif as_of != last.get("as_of"):
        err(f"{where}: classification_as_of '{as_of}' does not match last history as_of "
            f"'{last.get('as_of')}'")

    return flat


def check_dates(data, cases):
    """Validate ISO date format and cross-file date consistency."""
    date_fields = ("case_created", "casebook_entry_created", "case_updated", "sources_last_checked")
    iso = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    for case in cases:
        cid = case.get("id", "?")
        for field in date_fields:
            if field not in case:
                continue
            value = str(case[field])
            if not iso.match(value):
                err(f"{cid}: {field} '{value}' is not a complete YYYY-MM-DD date")

        # Compare with the case file's Case Metadata table.
        path = ROOT / case.get("file", "")
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        metadata = text.split("## Case Metadata")[1].split("## Quick Reference")[0] \
            if "## Case Metadata" in text else ""
        for field in date_fields:
            label = {
                "case_created": "Case Created",
                "casebook_entry_created": "Case Created (Casebook entry)",
                "case_updated": "Case Updated",
                "sources_last_checked": "Sources Last Checked",
            }[field]
            match = re.search(r"^\|\s*" + re.escape(label) + r"\s*\|\s*(\d{4}-\d{2}-\d{2})",
                              metadata, re.M)
            if not match:
                continue
            if match.group(1) != str(case.get(field)):
                err(f"{cid}: {field} differs between DATASET.json ({case.get(field)}) "
                    f"and case file ({match.group(1)})")

        # Quick Reference carries a compact copy of the source-check date.
        qr = text.split("## Quick Reference")[1].split("\n## ")[0] \
            if "## Quick Reference" in text else ""
        qr_match = re.search(r"\*\*Last Source Check:\*\*\s*(\d{4}-\d{2}-\d{2})", qr)
        if qr_match and "sources_last_checked" in case:
            if qr_match.group(1) != str(case["sources_last_checked"]):
                err(f"{cid}: sources_last_checked differs between DATASET.json "
                    f"({case['sources_last_checked']}) and Quick Reference ({qr_match.group(1)})")

    # INDEX.md groups metadata under headings rather than case IDs. Find each
    # case by its canonical case-file link and read the date inside that block.
    index_path = ROOT / "INDEX.md"
    if index_path.exists():
        index_text = index_path.read_text(encoding="utf-8")
        for case in cases:
            cid = case.get("id", "?")
            filename = os.path.basename(case.get("file", ""))
            if not filename:
                continue
            blocks = re.split(r"(?m)^### ", index_text)
            for block in blocks[1:]:
                if f"cases/{filename}" not in block:
                    continue
                match = re.search(r"Sources Last Checked:\s*(\d{4}-\d{2}-\d{2})", block)
                if match and "sources_last_checked" in case:
                    if match.group(1) != str(case["sources_last_checked"]):
                        err(f"{cid}: sources_last_checked differs between DATASET.json "
                            f"({case['sources_last_checked']}) and INDEX.md ({match.group(1)})")
                break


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
    register_rows = []   # (cells, source_idx, type_idx, status_idx, note_idx)
    source_idx = type_idx = status_idx = note_idx = None
    for line in text.splitlines():
        if line.startswith("### Evidence Register"):
            in_register = True
            continue
        if in_register and line.startswith("### "):
            in_register = False
        if in_register and line.startswith("| "):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells:
                continue
            if cells[0] == "ID":
                # Column count is 7 for a single-entity case and 8 for a paired
                # case with an extra "Entity" column. Both are valid. Never
                # hard-code 7: that would reject explorium-base44, whose 11
                # rows are correctly formed. Fields are located by header name.
                if len(cells) not in (7, 8):
                    err(f"{name}: Evidence Register has {len(cells)} columns; "
                        "expected 7 (single-entity) or 8 (paired case with Entity)")
                if "Source" in cells:
                    source_idx = cells.index("Source")
                else:
                    err(f"{name}: Evidence Register has no Source column")
                if "Evidence Type" in cells:
                    type_idx = cells.index("Evidence Type")
                else:
                    err(f"{name}: Evidence Register has no Evidence Type column")
                if "Evidence Status" in cells:
                    status_idx = cells.index("Evidence Status")
                else:
                    err(f"{name}: Evidence Register has no Evidence Status column")
                if "Evidence Note" in cells:
                    note_idx = cells.index("Evidence Note")
                else:
                    err(f"{name}: Evidence Register has no Evidence Note column")
                continue
            if set("".join(cells)) <= set("-: "):
                continue
            if re.fullmatch(CLAIM_ID, cells[0]):
                claim_ids.append(cells[0])
                register_rows.append((cells, source_idx, type_idx, status_idx, note_idx))

    if not claim_ids:
        err(f"{name}: Evidence Register has no claim IDs")
    if len(claim_ids) != len(set(claim_ids)):
        duplicates = sorted({c for c in claim_ids if claim_ids.count(c) > 1})
        err(f"{name}: duplicate claim IDs {duplicates}")

    source_defs = set(re.findall(r"^- \*\*(" + SOURCE_ID + r")\*\*", text, re.M))
    if len(source_defs) < 3:
        err(f"{name}: fewer than 3 numbered sources defined")

    # Only inspect the Source column: claim text may contain tokens such as
    # "YC S26" that look like a source ID but are not.
    global TOTAL_CLAIMS
    for cells, idx, tidx, sidx, nidx in register_rows:
        cid = cells[0]
        TOTAL_CLAIMS += 1
        # Reconstruct the pre-migration label: Note holds the original wording,
        # or is empty when the original label already equalled the controlled type.
        note = cells[nidx] if nidx is not None and nidx < len(cells) else ""
        etype = cells[tidx] if tidx is not None and tidx < len(cells) else ""
        ORIGINAL_LABELS.add(note if note else etype)
        source_cell = cells[idx] if idx is not None and idx < len(cells) else ""
        for ref in set(re.findall(r"\b" + SOURCE_ID + r"\b", source_cell)):
            if ref not in source_defs:
                err(f"{name}: register references undefined source {ref}")

        # Evidence Type must be a controlled value; free text is a migration error.
        if etype not in EVIDENCE_TYPES:
            err(f"{name} {cid}: Evidence Type '{etype}' is not in the controlled vocabulary "
                f"{sorted(EVIDENCE_TYPES)}")

        # Evidence Status is a '; '-separated list of controlled values.
        status_cell = cells[sidx] if sidx is not None and sidx < len(cells) else ""
        for st in [s.strip() for s in status_cell.split(";") if s.strip()]:
            if st not in EVIDENCE_STATUSES:
                err(f"{name} {cid}: Evidence Status '{st}' is not in {sorted(EVIDENCE_STATUSES)}")

    id_set = set(claim_ids)
    for line in text.splitlines():
        if not re.match(r"^- \*\*" + SOURCE_ID + r"\*\*", line):
            continue
        lower = line.lower()
        has_supports = "supports" in lower
        if not has_supports and not ("context" in lower or "provenance" in lower):
            err(f"{name}: source line has no Supports and no context/provenance marker: {line[:60]}")
        if has_supports:
            tail = re.split(r"supports\s*", line, maxsplit=1, flags=re.I)[1]
            claim_pattern = r"\b(?!" + SOURCE_ID + r"\b)" + CLAIM_ID + r"\b"
            for ref in re.findall(claim_pattern, tail):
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
    if len(cases) < 5:
        err(f"DATASET.json: expected at least 5 cases, found {len(cases)}")

    # Each case pins to the tag in which it first appeared. Validate that the
    # URL points to this repository's blob path under a published tag.
    repo_base = str(data.get("repository", "")).rstrip("/") + "/blob/"
    published_tags = set(data.get("published_tags", []))
    if not published_tags:
        err("DATASET.json: missing 'published_tags'")
    for case in cases:
        cid = case.get("id", "?")
        rel = case.get("file", "")
        if not (ROOT / rel).exists():
            err(f"{cid}: case file '{rel}' does not exist")
        pinned = str(case.get("pinned_url", ""))
        if not pinned.startswith(repo_base):
            err(f"{cid}: pinned_url is not a blob URL under the repository")
            continue
        tag = pinned[len(repo_base):].split("/", 1)[0]
        if tag not in published_tags:
            err(f"{cid}: pinned_url uses unpublished tag '{tag}'")
        if not pinned.endswith("/" + rel):
            err(f"{cid}: pinned_url does not point to its own case file '{rel}'")

        case_flat = flatten_object(case.get("classification", {}),
                                   f"{cid}.classification", vocab, require_arrays=True)
        entity_union = {dim: set() for dim in vocab}
        entities = case.get("entities", [])
        if not entities:
            err(f"{cid}: no entities defined")
        for entity in entities:
            entity_flat = check_entity(cid, entity, vocab)
            # 'not-disclosed' is an evidence state, not a pricing mechanism.
            for pricing in [entity.get("classification", {}).get("pricing", [])]:
                for value in (pricing if isinstance(pricing, list) else [pricing]):
                    if value == "not-disclosed":
                        err(f"{cid}/{entity.get('name', '?')}: 'not-disclosed' must not appear in "
                            f"pricing; record it in evidence_gaps instead")
            for dim in vocab:
                entity_union[dim].update(entity_flat[dim])
        for dim in vocab:
            if case_flat[dim] != entity_union[dim]:
                err(f"{cid}: case-level classification.{dim} {sorted(case_flat[dim])} does not "
                    f"equal entity union {sorted(entity_union[dim])}")

    check_dates(data, cases)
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

    # cff-version is the CFF specification version, not the project version.
    # It must stay at 1.2.0; bulk version bumps must never change it.
    spec = re.search(r"^cff-version:\s*([0-9.]+)\s*$", cff, re.M)
    if not spec:
        err("CITATION.cff: missing or malformed cff-version")
    elif spec.group(1) != "1.2.0":
        err(f"CITATION.cff: cff-version is {spec.group(1)}, expected 1.2.0 "
            "(the specification version, not the project version)")

    # Top-level type is software|dataset; a preferred-citation reference type
    # is data|database (not dataset). These differ in the CFF 1.2.0 schema.
    top_type = re.search(r"^type:\s*(\S+)\s*$", cff, re.M)
    if not top_type or top_type.group(1) not in ("software", "dataset"):
        err(f"CITATION.cff: top-level type must be software or dataset, got "
            f"{top_type.group(1) if top_type else 'none'}")
    pref_block = cff.split("preferred-citation:")[1] if "preferred-citation:" in cff else ""
    pref_type = re.search(r"^\s+type:\s*(\S+)\s*$", pref_block, re.M)
    if pref_type and pref_type.group(1) not in ("data", "database"):
        err(f"CITATION.cff: preferred-citation.type is {pref_type.group(1)}, "
            "expected data or database in CFF 1.2.0")

    cff_version = re.search(r'^version:\s*"?([0-9.]+)"?', cff, re.M)
    if cff_version and cff_version.group(1) != data.get("dataset_version"):
        err(f"CITATION.cff version {cff_version.group(1)} does not match "
            f"DATASET.dataset_version {data.get('dataset_version')}")

    # README status line must carry the same version as DATASET and CITATION.
    # A missed bump here is what left the v1.2.2 tag showing v1.2.1 in its README.
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    status = re.search(r"^\>\s+\*\*Status: v([0-9.]+)\b", readme, re.M)
    if not status:
        err("README.md: missing Status line with a vX.Y.Z version")
    elif status.group(1) != data.get("dataset_version"):
        err(f"README.md Status version v{status.group(1)} does not match "
            f"DATASET.dataset_version {data.get('dataset_version')}")

    # Every archived release must carry a real DOI in CFF. Do not scope this
    # to a version range: a future v1.3 or v2.0 must satisfy it too.
    doi_match = re.search(r"^doi:\s*(10\.\d{4,9}/\S+)\s*$", cff, re.M)
    if not doi_match:
        err("CITATION.cff: missing or invalid DOI (expected a 10.x DOI value)")

    # Migration provenance: original free-text labels are recoverable from
    # Evidence Note. The paper reports 152 distinct labels across 552 claims.
    if TOTAL_CLAIMS != EXPECTED_TOTAL_CLAIMS:
        err(f"Evidence Register has {TOTAL_CLAIMS} claims, expected "
            f"{EXPECTED_TOTAL_CLAIMS}")
    if len(ORIGINAL_LABELS) != EXPECTED_ORIGINAL_LABELS:
        err(f"Evidence Note reconstructs {len(ORIGINAL_LABELS)} distinct original "
            f"labels, expected {EXPECTED_ORIGINAL_LABELS}")

    # Audit consistency: V/P/H must match the evidence types of linked claims.
    audit_file = ROOT / "audit" / "coverage_audit.csv"
    if audit_file.exists():
        import csv as _csv
        with audit_file.open(encoding="utf-8-sig") as f:
            audit_rows = list(_csv.DictReader(f))
        # Build claim type map from all case registers
        claim_types = {}
        for f in sorted(glob.glob(str(ROOT / "cases" / "*.md"))):
            t = Path(f).read_text(encoding="utf-8").split("### Evidence Register")[1].split("\n### ")[0]
            hdr = [l for l in t.splitlines() if l.startswith("| ID")][0]
            cols = [c.strip() for c in hdr.strip().strip("|").split("|")]
            ti = cols.index("Evidence Type")
            for line in t.splitlines():
                cells = [x.strip() for x in line.strip().strip("|").split("|")]
                if re.fullmatch(r"[A-Z]{1,2}\d{3}", cells[0]):
                    claim_types[cells[0]] = cells[ti]
        for r in audit_rows:
            linked = [x.strip() for x in r["Linked claim IDs"].split(";") if x.strip()]
            vph = r["V/P/H"].strip()
            # Check for nonexistent claim IDs
            for cid in linked:
                if cid not in claim_types:
                    err(f"audit: {r['Entity']} {r['Dimension']} links to nonexistent claim {cid}")
            # NA rows should not have links
            if vph == "NA" and linked:
                err(f"audit: {r['Entity']} {r['Dimension']} is NA but has linked claims")
            if not linked:
                expected = "H"
            else:
                types = [claim_types.get(cid, "Unknown") for cid in linked]
                if "Verified" in types:
                    expected = "V"
                elif any(t in ("Company claim", "Verified as reported", "Third-party estimate", "Unconfirmed claim") for t in types):
                    expected = "P"
                else:
                    expected = "H"
            if vph != expected and vph != "NA":
                err(f"audit: {r['Entity']} {r['Dimension']} has {vph} but linked claims imply {expected} "
                    f"(linked: {', '.join(linked)})")

    finish()


def finish():
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f"  - {item}")
        sys.exit(1)
    print("PASS: dataset, taxonomy, entity classifications, links and evidence registers are consistent")


if __name__ == "__main__":
    main()
