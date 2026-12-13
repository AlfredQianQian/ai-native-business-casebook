# -*- coding: utf-8 -*-
"""Conservative-link sensitivity analysis from released v2.4.8 repository files.

Inputs (read-only, repository-relative paths):
  audit/coverage_audit.csv
  cases/*.md                         (claim -> evidence type registers)
  analysis/verified_claim_split.csv
  analysis/second_coder_results.md   (28 contested links, frozen)

Scenarios (original v2.4.8 coding always frozen; alternative reporting lenses):
  S0 baseline replication (broad 30/189, strict 10/189)
  S6 contested-link removal: drop all 28 links rejected by the second coder;
     recompute V/P/H mechanically; report broad/strict pooled and by regime.
  S7 = S6 + EL020 downgraded per second coder's Task-2 challenge (Verified -> VaR).
  S8 = S7 + MP012 excluded from externally accountable class (syndicated reporting).
  S9 = S8 + drop Base44/business_model (XB008, legacy charging-label overlap) and
     Mobvoi/pricing (MV054, launch disclosed in filing while price is media-reported).
  LOEO under S6, S7, S8, and S9 (strict), pooled + by regime, min group gap.
  AC1 audit: Task-1 full sample (40, incl. 2 corrected rows) vs endorsement-only
  design (38 author-established links, main position constant Agree).
"""
import csv, io, os, re, glob

ANA = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ANA)
OUT = os.path.join(ANA, "conservative_link_round11.md")
REGULATED = {"mobvoi", "essilorluxottica-meta", "Base44"}

# 28 contested links, transcribed from analysis/second_coder_results.md (rows 1..40)
CONTESTED = [
    ("Chatbase", "pricing", "CB014"), ("Gradient", "deliverable", "G004"),
    ("Polsia", "deliverable", "PS007"), ("Light Anchor", "human_relationship", "LA012"),
    ("Bindwell", "ai_position", "BD008"), ("Polsia", "deliverable", "PS005"),
    ("naive", "economic_value_capture_mechanism", "NV019"), ("Arena", "ai_position", "AR012"),
    ("Enjamb Labs", "customer_type", "E006"), ("Bizmark", "business_model", "BZ008"),
    ("Copperlane", "business_model", "CP003"), ("Gradient", "economic_value_capture_mechanism", "G012"),
    ("Enjamb Labs", "deliverable", "E005"), ("Coconote", "ai_position", "C003"),
    ("Coconote", "deliverable", "C015"), ("Bizmark", "customer_type", "BZ018"),
    ("Arena", "pricing", "AR009"), ("Jasper", "business_model", "J004"),
    ("Polsia", "human_relationship", "PS003"), ("Polsia", "ai_position", "PS004"),
    ("mobvoi", "economic_value_capture_mechanism", "MV004"), ("Copperlane", "economic_value_capture_mechanism", "CP003"),
    ("Bizmark", "ai_position", "BZ009"), ("Light Anchor", "customer_type", "LA005"),
    ("fathom-ai", "human_relationship", "FH009"), ("Gradient", "ai_position", "G005"),
    ("mianbi-pineapi", "business_model", "MP001"), ("fathom-ai", "business_model", "FH013"),
]

# Two additional Table B1 boundary exclusions tested in S9
S9_EXTRA_DROPS = [
    ("Base44", "business_model", "XB008"),  # legacy charging-label overlap with Base44/pricing
    ("mobvoi", "pricing", "MV054"),         # filing covers launch; RMB 699 price is media-reported
]


def load_units():
    with io.open(os.path.join(REPO, "audit", "coverage_audit.csv"), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load_split():
    with io.open(os.path.join(ANA, "verified_claim_split.csv"), encoding="utf-8-sig") as f:
        return {r["claim_id"]: r for r in csv.DictReader(f)}


def load_types():
    """claim_id -> evidence type, parsed from released case registers (markdown tables)."""
    types = {}
    pat = re.compile(r"^\|\s*([A-Z]{1,3}\d{3})\s*\|")
    for path in glob.glob(os.path.join(REPO, "cases", "*.md")):
        with io.open(path, encoding="utf-8") as f:
            for line in f:
                m = pat.match(line)
                if m:
                    cols = [c.strip() for c in line.split("|")]
                    if len(cols) > 4 and cols[3]:
                        types[m.group(1)] = cols[3]
    return types


def linked(u):
    return [x.strip() for x in u["Linked claim IDs"].split(";") if x.strip()]


def vph(links, types):
    if not links:
        return "H"
    if any(types.get(c) == "Verified" for c in links):
        return "V"
    if all(types.get(c) == "Hypothesis" for c in links):
        return "H"
    return "P"


def apply(units, types, drop=(), downgrade=None):
    dropset = {(e.lower(), d, c) for e, d, c in drop}
    out = []
    for u in units:
        if u["V/P/H"] == "NA":
            out.append(dict(u, _links=[], _vph="NA"))
            continue
        links = linked(u)
        keep = [c for c in links if (u["Entity"].lower(), u["Dimension"], c) not in dropset]
        t = dict(types)
        if downgrade:
            t.update(downgrade)
        out.append(dict(u, _links=keep, _vph=vph(keep, t)))
    return out


def rates(us, a_set, group=None, strict=True):
    sel = [u for u in us if group is None or (u["Entity"] in REGULATED) == (group == "regulated")]
    n = len(sel)
    if strict:
        v = sum(1 for u in sel if u["_vph"] == "V" and any(c in a_set for c in u["_links"]))
    else:
        v = sum(1 for u in sel if u["_vph"] == "V")
    return v, n


def pct(v, n):
    return f"{100.0 * v / n:.1f}%" if n else "n/a"


def ac1_binary(pairs):
    n = len(pairs)
    pa = sum(a == b for a, b in pairs) / n
    pi_a = (sum(a == "Agree" for a, b in pairs) + sum(b == "Agree" for a, b in pairs)) / (2 * n)
    pi_d = 1 - pi_a
    pe = pi_a * (1 - pi_a) + pi_d * (1 - pi_d)
    return pa, (pa - pe) / (1 - pe), pe


def main():
    units, split, types = load_units(), load_split(), load_types()
    for cid in split:
        types[cid] = "Verified"
    A = {cid for cid, r in split.items() if r["class"] == "A"}
    missing = sorted({c for u in units for c in linked(u) if c not in types})
    if missing:
        raise SystemExit("claims without parsed type: " + ", ".join(missing))

    L = []
    def p(s=""):
        L.append(s)

    # Verify contested and S9 drop lists against coverage audit
    problems = []
    for e, d, c in CONTESTED + S9_EXTRA_DROPS:
        match = [u for u in units if u["Entity"].lower() == e.lower() and u["Dimension"] == d]
        if not match or c not in linked(match[0]):
            problems.append(f"drop link not found: {e}/{d}/{c}")
    if problems:
        raise SystemExit("\n".join(problems))

    p("# Conservative-link sensitivity analysis (frozen v2.4.8 inputs; original coding untouched)")
    p()
    p("## AC1 audit (Task 1)")
    full = [("Disagree", "Disagree")] * 2 + [("Agree", "Agree")] * 10 + [("Agree", "Disagree")] * 28
    pa, g, pe = ac1_binary(full)
    p(f"- Full scored sample (40, incl. 2 corrected rows): raw {pa:.1%}, AC1 {g:.3f}, p_e {pe:.3f} (matches reported 30.0% / -0.346)")
    endorse = [("Agree", "Agree")] * 10 + [("Agree", "Disagree")] * 28
    pa2, g2, pe2 = ac1_binary(endorse)
    p(f"- Endorsement-only design (38 author-established links, main position constant Agree): raw {pa2:.1%}, AC1 {g2:.3f}")
    p("- Design note: 38 of 40 pairs are links the author accepted; main position is constant Agree on them. The statistic is second-coder endorsement under a literal reading, not symmetric blind double-coding. Two corrected rows are scored against the amended audit (both Disagree/Disagree).")

    p()
    p("## S0 baseline replication")
    base = apply(units, types)
    vb, nb = rates(base, A, strict=False)
    vs, ns = rates(base, A)
    vr, nr = rates(base, A, "regulated")
    vp, np_ = rates(base, A, "private")
    vrb, _ = rates(base, A, "regulated", strict=False)
    vpb, _ = rates(base, A, "private", strict=False)
    p(f"- broad {vb}/{nb} = {pct(vb, nb)} (expect 30/189=15.9%); strict {vs}/{ns} = {pct(vs, ns)} (expect 10/189=5.3%)")
    p(f"- regulated strict {vr}/{nr} = {pct(vr, nr)} (38.1%); private strict {vp}/{np_} = {pct(vp, np_)} (1.2%)")
    p(f"- regulated broad {vrb}/{nr} (52.4%); private broad {vpb}/{np_} (11.3%)")

    def report(tag, us, a_set):
        vb, nb = rates(us, a_set, strict=False)
        vs, ns = rates(us, a_set)
        vr, nr = rates(us, a_set, "regulated")
        vp, npr = rates(us, a_set, "private")
        vrb, _ = rates(us, a_set, "regulated", strict=False)
        vpb, _ = rates(us, a_set, "private", strict=False)
        p(f"- {tag}: broad {vb}/{nb} = {pct(vb, nb)}; strict {vs}/{ns} = {pct(vs, ns)}")
        p(f"  - regulated: broad {vrb}/{nr} = {pct(vrb, nr)}, strict {vr}/{nr} = {pct(vr, nr)}")
        p(f"  - private: broad {vpb}/{npr} = {pct(vpb, npr)}, strict {vp}/{npr} = {pct(vp, npr)}")
        p(f"  - group strict gap {100.0 * vr / nr - 100.0 * vp / npr:.1f} pp")
        return us

    p()
    p("## S6 contested-link removal (all 28 links dropped; V/P/H recomputed mechanically)")
    s6 = report("S6", apply(units, types, CONTESTED), A)
    changed = [(u["Entity"], u["Dimension"], u0["_vph"], u["_vph"]) for u, u0 in
               zip(s6, apply(units, types)) if u["_vph"] != u0["_vph"]]
    p(f"- units whose broad code changes: {len(changed)}")
    for e, d, a, b in changed:
        p(f"  - {e} / {d}: {a} -> {b}")

    p()
    p("## S7 = S6 + EL020 downgraded (second coder Task-2 challenge: Verified -> Verified as reported)")
    s7 = report("S7", apply(units, types, CONTESTED, {"EL020": "Verified as reported"}), A)

    p()
    p("## S8 = S7 + MP012 out of externally accountable class")
    s8 = report("S8", apply(units, types, CONTESTED, {"EL020": "Verified as reported"}), A - {"MP012"})

    p()
    p("## S9 = S8 + exclude Base44/business_model (XB008 overlap) and Mobvoi/pricing (MV054 media price)")
    s9 = report("S9", apply(units, types, CONTESTED + S9_EXTRA_DROPS, {"EL020": "Verified as reported"}), A - {"MP012"})

    p()
    p("## LOEO under S6, S7, S8, and S9 (strict)")
    ents = sorted({u["Entity"] for u in units})
    for tag, us, a_set in (
        ("S6", s6, A),
        ("S7", s7, A),
        ("S8", s8, A - {"MP012"}),
        ("S9", s9, A - {"MP012"}),
    ):
        pooled, reg, priv, gaps = [], [], [], []
        for e in ents:
            sub = [u for u in us if u["Entity"] != e]
            v, n = rates(sub, a_set)
            pooled.append(100.0 * v / n)
            vr, nr = rates(sub, a_set, "regulated")
            vp, npr = rates(sub, a_set, "private")
            reg.append(100.0 * vr / nr)
            priv.append(100.0 * vp / npr)
            gaps.append(100.0 * vr / nr - 100.0 * vp / npr)
        p(f"- {tag}: pooled strict {min(pooled):.1f}-{max(pooled):.1f}%")
        p(f"  - regulated {min(reg):.1f}-{max(reg):.1f}%; private {min(priv):.1f}-{max(priv):.1f}%")
        p(f"  - min group gap {min(gaps):.1f} pp")

    p()
    p("## Strict-support detail under S9 (6 surviving strict units)")
    for u in s9:
        if u["_vph"] == "V" and any(c in (A - {"MP012"}) for c in u["_links"]):
            p(f"- {u['Entity']} / {u['Dimension']}: {[c for c in u['_links'] if c in (A - {'MP012'})]}")

    text = "\n".join(L) + "\n"
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
