#!/usr/bin/env python3
"""Leave-one-entity-out sensitivity check for the evidence-coverage audit.

Reproduces the check reported in Section 4.1 of the accompanying paper from two
released files only: audit/coverage_audit.csv and analysis/verified_claim_split.csv
(the latter produced by split_verified_claims.py). For each of the 27 entities,
the entity's seven assignment units are removed and coverage is recomputed on
the remaining 182 units, pooled and within disclosure-regime groups.

Disclosure-regime grouping (entity-level, from case metadata): an entity belongs
to the regulated-disclosure group when a regulated filing covers it — Mobvoi
(HKEX filings of the listed company), EssilorLuxottica x Meta (the listed
partner's results presentation) and Base44 (the acquirer's SEC filing). All
other entities are private businesses. The grouping is descriptive; with three
entities in the regulated group its rate supports no population inference.

Strict V = a unit coded V whose linked claims include at least one class-A
(externally accountable) claim in the split file. Run: python leave_one_entity_out.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGULATED_KEYS = ("mobvoi", "base44", "essilor")


def is_regulated(entity):
    e = entity.lower()
    return any(k in e for k in REGULATED_KEYS)


def load():
    with (ROOT / "audit" / "coverage_audit.csv").open(encoding="utf-8-sig") as fh:
        audit = list(csv.DictReader(fh))
    with (ROOT / "analysis" / "verified_claim_split.csv").open(encoding="utf-8-sig") as fh:
        amap = {r["claim_id"]: r["class"] for r in csv.DictReader(fh)}
    units = []
    for r in audit:
        code = r["V/P/H"].strip()
        linked = re.findall(r"[A-Z]{1,3}\d{3}", r.get("Linked claim IDs", "") or "")
        if code == "V":
            strict = "V" if any(amap.get(l) == "A" for l in linked) else "P"
        else:
            strict = code
        units.append((r["Entity"], code, strict))
    return units


def main():
    units = load()
    entities = sorted({e for e, _, _ in units})
    assert len(entities) == 27 and len(units) == 189, "expected 27 entities x 7 units"
    reg = [e for e in entities if is_regulated(e)]
    assert len(reg) == 3, f"expected 3 regulated entities, got {reg}"

    def counts(us):
        n = len(us)
        bv = sum(b == "V" for _, b, _ in us)
        sv = sum(s == "V" for _, _, s in us)
        return n, bv, sv

    n0, b0, s0 = counts(units)
    print(f"Full sample: {n0} units | broad V {b0} ({b0/n0*100:.1f}%) | strict V {s0} ({s0/n0*100:.1f}%)")
    print("\n| Removed entity | Pooled broad V | Pooled strict V | Regulated strict V | Private strict V |")
    print("|---|---|---|---|---|")
    pooled_b, pooled_s, reg_s, priv_s, gaps = [], [], [], [], []
    for e in entities:
        rest = [u for u in units if u[0] != e]
        n, bv, sv = counts(rest)
        if is_regulated(e):
            rn, _, rsv = counts([u for u in rest if is_regulated(u[0])])
            pn, _, psv = counts([u for u in rest if not is_regulated(u[0])])
        else:
            rn, _, rsv = counts([u for u in units if is_regulated(u[0])])
            pn, _, psv = counts([u for u in rest if not is_regulated(u[0])])
        rp, pp = rsv / rn * 100, psv / pn * 100
        pooled_b.append(bv / n * 100)
        pooled_s.append(sv / n * 100)
        reg_s.append(rp)
        priv_s.append(pp)
        gaps.append(rp - pp)
        print(f"| {e} | {bv}/{n} ({bv/n*100:.1f}%) | {sv}/{n} ({sv/n*100:.1f}%) "
              f"| {rsv}/{rn} ({rp:.1f}%) | {psv}/{pn} ({pp:.1f}%) |")
    print(f"\nPooled strict range: {min(pooled_s):.1f}% to {max(pooled_s):.1f}%")
    print(f"Pooled broad range:  {min(pooled_b):.1f}% to {max(pooled_b):.1f}%")
    print(f"Regulated-group strict range: {min(reg_s):.1f}% to {max(reg_s):.1f}%")
    print(f"Private-group strict range:   {min(priv_s):.1f}% to {max(priv_s):.1f}%")
    print(f"Minimum regulated-minus-private gap across removals: {min(gaps):.1f} percentage points")


if __name__ == "__main__":
    main()