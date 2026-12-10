#!/usr/bin/env python3
"""Claim-level split of the 94 Verified claims (v2.4.8 adjudication).

Class A = externally accountable support: a regulatory filing or company-results
  disclosure; syndicated event reporting (several outlets carrying one company
  announcement); an independent market-data record; an explicitly multi-source-
  verified claim; >=2 independent public sources; or a single independent
  press/research/database source corroborating an event/dated fact (not a
  company-published product fact).
Class B = primary-source-only: company-published product facts (price/tier/
  feature/form/commitment) and company-controlled publications without
  independent public support. Internal-only records were downgraded out of
  Verified in v2.4.8.

Paths are resolved relative to this script's parent repository. Reads cases/*.md
and audit/coverage_audit.csv; writes verified_claim_split.csv in this directory
and prints the strict V/P/H/NA re-computation.
"""
import csv, re, glob, collections, json
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parent
ROOT = ANALYSIS.parent
OUT = ANALYSIS

INTERNAL_MARKERS = ["provenance only", "not publicly distributed", "url not retained"]
DISCLOSURE = ["filing", "hkex", "sec.gov", "results announcement", "interim results",
              "annual results", "profit warning", "revenue presentation", "earnings",
              "company release", "company results", "company guidance",
              "investor relations", "investor.atmeta", "results filed", "disclosure gap",
              "10-k", "20-f"]
COMPANY = ["primary source", "primary company", "primary-source", "company website",
           "official website", "pricing page", "product page", "company page", "homepage",
           "official blog", "company blog", "official pricing", "official api",
           "github repository", "company-authored", "company statement",
           "company content", "official company data", "official announcement",
           "launch reporting", "press room", "farewell letter", "x post", "company post",
           "company announcement", "primary company announcement"]
INDEPENDENT = ["third-party", "third party", "techcrunch", "fortune", "reuters", "press",
               "news", "media", "database", "pitchbook", "dealroom", "contrary", "research",
               "market data", "westock", "encyclopaedia", "baike", "directory", "aggregation",
               "profile", "reporting", "analysis", "state-media", "xinhuanet", "pulse",
               "calcalist", "thenextweb", "get.tech", "the paper", "teamday", "aventure",
               "gpagent", "techstartupslist", "腾讯", "搜狐", "东方财富", "it之家", "aing",
               "多知", "百度百科"]
PRODUCT_NOTE = ["as published", "published text", "launch", "primary"]
MULTI_NOTE = ["multi-source", "two-source", "two-period"]
DISC_NOTE = ["filing", "company release", "company results", "company guidance", "disclosure"]
MARKET_NOTE = ["market data"]


def classify_source(text):
    t = text.lower()
    for k in INTERNAL_MARKERS:
        if k in t:
            return "internal"
    for k in DISCLOSURE:
        if k in t:
            return "disclosure"
    for k in COMPANY:
        if k in t:
            return "company"
    for k in INDEPENDENT:
        if k in t:
            return "independent"
    return "unclassified"


def parse_sources(text):
    sources = {}
    sm = re.search(r"### Sources", text)
    if not sm:
        return sources
    sstart = sm.end()
    snxt = re.search(r"\n## |\n---|\Z", text[sstart:])
    src_text = text[sstart:sstart + snxt.start()] if snxt else text[sstart:]
    for line in src_text.splitlines():
        mm = re.match(r"\s*[-*]\s*\*\*(S\d+)\*\*\s*(?:[—\-:]+)\s*(.*)", line)
        if mm:
            sources[mm.group(1)] = mm.group(2).strip()
    return sources


def parse_verified(text):
    out = []
    for m in re.finditer(r"### Evidence Register", text):
        start = m.end()
        nxt = text.find("\n### ", start)
        reg = text[start:nxt if nxt != -1 else len(text)]
        hdr = [l for l in reg.splitlines() if l.startswith("| ID")]
        if not hdr:
            continue
        cols = [c.strip() for c in hdr[0].strip().strip("|").split("|")]
        ti = cols.index("Evidence Type"); si = cols.index("Source")
        ni = cols.index("Evidence Note") if "Evidence Note" in cols else None
        ci = cols.index("Claim")
        for line in reg.splitlines():
            if not line.strip().startswith("|"):
                continue
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) <= max(ti, si, ci) or not re.fullmatch(r"[A-Z]{1,3}\d{3}", c[0]):
                continue
            if c[ti] == "Verified":
                out.append({"id": c[0], "claim": c[ci], "src": c[si],
                            "note": c[ni] if ni is not None and len(c) > ni else ""})
    return out


def adjudicate(claim, sources):
    note = claim["note"].lower()
    sids = re.findall(r"S\d+", claim["src"])
    classes = {sid: classify_source(sources.get(sid, "")) for sid in sids}
    n_ind = sum(1 for v in classes.values() if v == "independent")
    has_disc = any(v == "disclosure" for v in classes.values()) or any(k in note for k in DISC_NOTE)
    has_market = any(k in note for k in MARKET_NOTE) or any("market data" in sources.get(s, "").lower() for s in sids)
    note_multi = any(k in note for k in MULTI_NOTE)
    note_syndicated = "syndicated" in note
    product_fact = any(k in note for k in PRODUCT_NOTE)
    if has_disc or has_market or note_multi or note_syndicated or n_ind >= 2:
        cls, basis = "A", ("disclosure" if has_disc else "market-data" if has_market else
                           "multi-source" if note_multi else
                           "syndicated event reporting (single announcement)" if note_syndicated
                           else ">=2 independent")
    elif n_ind >= 1 and not product_fact:
        cls, basis = "A", "independent press/research/database"
    else:
        cls = "B"
        if product_fact:
            basis = "company-published product fact"
        elif classes and all(v == "internal" for v in classes.values()):
            basis = "internal-only, no retained public source"
        else:
            basis = "company-controlled publication, no independent public support"
    return cls, basis, classes


def main():
    rows = []
    for f in sorted(glob.glob(str(ROOT / "cases" / "*.md"))):
        case = Path(f).stem
        text = Path(f).read_text(encoding="utf8")
        sources = parse_sources(text)
        for c in parse_verified(text):
            cls, basis, classes = adjudicate(c, sources)
            rows.append({"case": case, "claim_id": c["id"], "claim": c["claim"],
                         "sources": c["src"], "source_classes": json.dumps(classes, ensure_ascii=False),
                         "class": cls, "basis": basis, "note": c["note"]})
    cnt = collections.Counter(r["class"] for r in rows)
    print("Verified total:", len(rows), "| A (externally accountable):", cnt["A"],
          "| B (primary-only):", cnt["B"])
    print("A basis distribution:", dict(collections.Counter(r["basis"] for r in rows if r["class"] == "A")))
    print("B basis distribution:", dict(collections.Counter(r["basis"] for r in rows if r["class"] == "B")))
    percase = collections.Counter(r["case"] for r in rows)
    allcases = sorted(Path(p).stem for p in glob.glob(str(ROOT / "cases" / "*.md")))
    few = [c for c in allcases if percase[c] < 3]
    print("cases:", len(allcases), "| fewer than 3 Verified:", len(few), "|", ", ".join(f"{c}({percase[c]})" for c in few))

    amap = {r["claim_id"]: r["class"] for r in rows}
    with (ROOT / "audit" / "coverage_audit.csv").open(encoding="utf-8-sig") as fh:
        audit = list(csv.DictReader(fh))
    dims = ["ai_position", "business_model", "human_relationship", "pricing",
            "customer_type", "deliverable", "economic_value_capture_mechanism"]
    broad = {d: collections.Counter() for d in dims}
    strict = {d: collections.Counter() for d in dims}
    for r in audit:
        d = r["Dimension"]; code = r["V/P/H"].strip()
        broad[d][code] += 1
        if code == "V":
            linked = re.findall(r"[A-Z]{1,3}\d{3}", r.get("Linked claim IDs", "") or "")
            keep = any(amap.get(l) == "A" for l in linked)
            strict[d]["V" if keep else "P"] += 1
        else:
            strict[d][code] += 1
    print("\n== Strict re-computation (V uses only class-A claims) ==")
    print("| Dimension | V broad | V strict | P strict | H | NA |")
    tv = tp = th = tn = tb = 0
    for d in dims:
        b = broad[d]; s = strict[d]
        tv += s["V"]; tp += s["P"]; th += s["H"]; tn += s["NA"]; tb += b["V"]
        print(f"| {d} | {b['V']} | {s['V']} | {s['P']} | {s['H']} | {s['NA']} |")
    print(f"| TOTAL | {tb} | {tv} | {tp} | {th} | {tn} |  sum={tv+tp+th+tn}")

    with (OUT / "verified_claim_split.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["case", "claim_id", "claim", "sources",
                                           "source_classes", "class", "basis", "note"])
        w.writeheader(); w.writerows(rows)
    print("\nwrote", OUT / "verified_claim_split.csv")


if __name__ == "__main__":
    main()
