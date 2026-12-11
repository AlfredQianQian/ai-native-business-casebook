# -*- coding: utf-8 -*-
"""Round-10 sensitivity recomputation from released v2.4.8 files only.

Inputs (read-only, relative to this script in the repository):
  ../audit/coverage_audit.csv
  verified_claim_split.csv

Scenarios:
  S0 baseline replication (must match frozen v2.4.8 numbers)
  S1 MP012 downgrade (syndicated single-announcement reporting not externally accountable)
  S2 independent-only limb (class A minus disclosure-basis claims), by group
  S3 Base44 moved to private group (acquirer's SEC filing = related-party disclosure)
  S4 181 denominator (exclude 8 NA pricing units)
  S5 EL results presentation not externally accountable (EL004 removed from A)
  LOEO ranges under S0 and S1.

Run: python sensitivity_round10.py   (prints the report; writes sensitivity_round10.md)
"""
import csv, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(BASE, "..", "audit", "coverage_audit.csv")
SPLIT = os.path.join(BASE, "verified_claim_split.csv")
OUT = os.path.join(BASE, "sensitivity_round10.md")

REGULATED = {"mobvoi", "essilorluxottica-meta", "Base44"}

def load():
    with io.open(AUDIT, encoding="utf-8-sig") as f:
        units = list(csv.DictReader(f))
    with io.open(SPLIT, encoding="utf-8-sig") as f:
        claims = {r["claim_id"]: r for r in csv.DictReader(f)}
    return units, claims

def linked(u):
    return [x.strip() for x in u["Linked claim IDs"].split(";") if x.strip()]

def strict_v(u, claims, a_set):
    return u["V/P/H"] == "V" and any(c in a_set for c in linked(u))

def a_set_default(claims):
    return {cid for cid, r in claims.items() if r["class"] == "A"}

def rates(units, claims, a_set, group=None):
    us = [u for u in units if group is None or (u["Entity"] in REGULATED) == (group == "regulated")]
    n = len(us)
    b = sum(1 for u in us if u["V/P/H"] == "V")
    s = sum(1 for u in us if strict_v(u, claims, a_set))
    na = sum(1 for u in us if u["V/P/H"] == "NA")
    return n, b, s, na

def pct(x, n):
    return f"{100.0*x/n:.1f}%" if n else "n/a"

def loeo(units, claims, a_set):
    ents = sorted({u["Entity"] for u in units})
    rows = []
    for e in ents:
        sub = [u for u in units if u["Entity"] != e]
        n, b, s, na = rates(sub, claims, a_set)
        nr, br, sr, _ = rates(sub, claims, a_set, "regulated")
        np_, bp, sp, _ = rates(sub, claims, a_set, "private")
        rows.append((e, n, b, s, nr, sr, np_, sp))
    return rows

def main():
    units, claims = load()
    A = a_set_default(claims)
    L = []
    def p(s=""):
        L.append(s)

    n, b, s, na = rates(units, claims, A)
    nr, br, sr, _ = rates(units, claims, A, "regulated")
    np_, bp, sp, _ = rates(units, claims, A, "private")
    p("# Round-10 sensitivity recomputation (released v2.4.8 inputs)")
    p()
    p("## S0 baseline replication")
    p(f"- units={n} (expect 189), broad V={b} (30), strict V={s} (10), NA={na} (8)")
    p(f"- broad {pct(b,n)} (15.9%), strict {pct(s,n)} (5.3%)")
    p(f"- regulated: {nr} units, broad {br} ({pct(br,nr)}), strict {sr} ({pct(sr,nr)})")
    p(f"- private: {np_} units, broad {bp} ({pct(bp,np_)}), strict {sp} ({pct(sp,np_)})")
    priv_ents = sorted({u["Entity"] for u in units if u["Entity"] not in REGULATED})
    zero_broad = [e for e in priv_ents if not any(u["Entity"]==e and u["V/P/H"]=="V" for u in units)]
    priv_broad_ents = [e for e in priv_ents if e not in zero_broad]
    priv_strict_ents = [e for e in priv_broad_ents if any(u["Entity"]==e and strict_v(u,claims,A) for u in units)]
    p(f"- private entities with zero broad V: {len(zero_broad)}/24 (expect 15)")
    p(f"- private entities with broad V: {len(priv_broad_ents)} (9); retaining strict V: {priv_strict_ents} (expect only mianbi-pineapi)")
    b_set = {cid for cid,r in claims.items() if r["class"]=="B"}
    b_supported = sum(1 for u in units if u["V/P/H"]=="V" and any(c in b_set for c in linked(u)))
    p(f"- broad V units supported by >=1 class-B claim: {b_supported} (expect 21; B-only units that downgrade = 20, since EL ai_position also has class-A claim EL004)")

    p()
    p("## LOEO under S0")
    rows = loeo(units, claims, A)
    pooled = [100.0*r[3]/r[1] for r in rows]
    reg = [100.0*r[5]/r[4] for r in rows]
    priv = [100.0*r[7]/r[6] for r in rows]
    gaps = [100.0*r[5]/r[4] - 100.0*r[7]/r[6] for r in rows]
    p(f"- pooled strict range {min(pooled):.1f}-{max(pooled):.1f}% (expect 2.7-5.5)")
    p(f"- regulated {min(reg):.1f}-{max(reg):.1f}% (21.4-50.0); private {min(priv):.1f}-{max(priv):.1f}% (0.0-1.2)")
    p(f"- min group gap {min(gaps):.1f} pp (expect 20.2)")
    for r in rows:
        if r[0] in ("mobvoi","essilorluxottica-meta","Base44","mianbi-pineapi"):
            p(f"  - drop {r[0]}: pooled {r[3]}/{r[1]}={pct(r[3],r[1])}, regulated {r[5]}/{r[4]}, private {r[7]}/{r[6]}")

    p()
    p("## S1 MP012 downgrade (syndicated single-announcement not externally accountable)")
    A1 = A - {"MP012"}
    n1,b1,s1,_ = rates(units, claims, A1)
    nr1,_,sr1,_ = rates(units, claims, A1, "regulated")
    np1,_,sp1,_ = rates(units, claims, A1, "private")
    p(f"- pooled strict {s1}/{n1} = {pct(s1,n1)} (expect 9/189=4.8%)")
    p(f"- regulated {sr1}/{nr1} = {pct(sr1,nr1)}; private {sp1}/{np1} = {pct(sp1,np1)} (expect 1/168=0.6%)")
    rows1 = loeo(units, claims, A1)
    pooled1 = [100.0*r[3]/r[1] for r in rows1]
    gaps1 = [100.0*r[5]/r[4] - 100.0*r[7]/r[6] for r in rows1]
    priv1 = [100.0*r[7]/r[6] for r in rows1]
    p(f"- LOEO pooled strict {min(pooled1):.1f}-{max(pooled1):.1f}%; private {min(priv1):.1f}-{max(priv1):.1f}%; min gap {min(gaps1):.1f} pp")

    p()
    p("## S2 independent-only limb (class A with basis != 'disclosure')")
    A2 = {cid for cid in A if claims[cid]["basis"].strip() != "disclosure"}
    nr2,_,sr2,_ = rates(units, claims, A2, "regulated")
    np2,_,sp2,_ = rates(units, claims, A2, "private")
    n2,_,s2,_ = rates(units, claims, A2)
    p(f"- regulated {sr2}/{nr2} = {pct(sr2,nr2)} (expect 0/21); private {sp2}/{np2} = {pct(sp2,np2)} (expect 2/168); pooled {s2}/{n2} = {pct(s2,n2)}")
    p("- rule note: split by the released 'basis' field; MV054 basis=disclosure (filing records the launch; the price is media-reported within the same claim), so it stays in the disclosure limb. MP012 (syndicated) and MP013 (multi-source) are the only independent-limb strict supports.")

    p()
    p("## S3 Base44 moved to private (related-party disclosure)")
    global REGULATED
    REGULATED = {"mobvoi", "essilorluxottica-meta"}
    nr3,br3,sr3,_ = rates(units, claims, A, "regulated")
    np3,bp3,sp3,_ = rates(units, claims, A, "private")
    p(f"- regulated {sr3}/{nr3} = {pct(sr3,nr3)} (expect 6/14=42.9%); private {sp3}/{np3} = {pct(sp3,np3)} (expect 4/175=2.3%)")
    p(f"- broad: regulated {br3}/{nr3} = {pct(br3,nr3)}; private {bp3}/{np3} = {pct(bp3,np3)}")
    REGULATED = {"mobvoi", "essilorluxottica-meta", "Base44"}

    p()
    p("## S4 181 denominator (exclude NA units)")
    p(f"- broad {b}/{n-na} = {pct(b,n-na)} (expect 16.6%); strict {s}/{n-na} = {pct(s,n-na)} (expect 5.5%)")

    p()
    p("## S5 EL results presentation not externally accountable (EL004 out of A)")
    A5 = A - {"EL004"}
    nr5,_,sr5,_ = rates(units, claims, A5, "regulated")
    n5,_,s5,_ = rates(units, claims, A5)
    p(f"- regulated {sr5}/{nr5} = {pct(sr5,nr5)} (expect 7/21=33.3%); pooled {s5}/{n5} = {pct(s5,n5)}")

    text = "\n".join(L) + "\n"
    with io.open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
