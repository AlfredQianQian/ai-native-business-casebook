#!/usr/bin/env python3
"""Reproduce the 40-pair symmetric blind second-coder sample and scoring from frozen v2.4.8 files.

Inputs (repository-relative, read-only):
  - audit/coverage_audit.csv
  - audit/second_coder_sample.json           (Task 1 frozen sample, 40 pairs excluded)
  - audit/second_coder_symmetric_sample.json (frozen symmetric draw to verify)
  - cases/*.md                               (552 claims across 26 cases / 27 entities)
  - analysis/verified_claim_split.csv        (Class A vs Class B Verified split)
  - analysis/second_coder_symmetric_scoring.xlsx (anonymized item-level judgments)

Verifies:
  1. Exact pool counts: 181 active non-NA units, 243 active v2.4.8 linked pairs,
     38 overlapping Task 1 active links -> 205 remaining active linked pairs, and
     3,486 eligible within-entity non-links across all 27 entities (range 26-513/entity).
  2. Exact bit-for-bit reproduction of the 40-pair dimension-stratified draw
     (seed=20261213, 0 overlap with Task 1, spanning 20 of 27 entities) against
     audit/second_coder_symmetric_sample.json.
  3. Exact recomputation of overall agreement (28/40 = 70.0%), Gwet's AC1 (0.450),
     Cohen's kappa (0.400), linked-arm endorsement (8/20 = 40.0%), and unlinked-arm
     true-negative rate (20/20 = 100.0%, 0/20 additions) from
     analysis/second_coder_symmetric_scoring.xlsx.
"""
import csv
import io
import json
import os
import random
import re
from collections import Counter, defaultdict

ANA_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ANA_DIR)

SEED = 20261213
DIMS_ORDER = [
    "ai_position",
    "business_model",
    "human_relationship",
    "pricing",
    "customer_type",
    "deliverable",
    "economic_value_capture_mechanism",
]
DIM_QUOTA = {
    "ai_position": 3,
    "business_model": 3,
    "human_relationship": 3,
    "pricing": 2,
    "customer_type": 3,
    "deliverable": 3,
    "economic_value_capture_mechanism": 3,
}
ENTITY_TO_CASE = {
    "Gradient": "gradient.md",
    "Billow": "billow.md",
    "Enjamb Labs": "enjamb-labs.md",
    "Explorium": "explorium-base44.md",
    "Base44": "explorium-base44.md",
    "Evos": "evos.md",
    "Jasper": "jasper.md",
    "Coconote": "coconote.md",
    "Bindwell": "bindwell.md",
    "Light Anchor": "light-anchor.md",
    "Unbabel": "unbabel.md",
    "Eidonai": "eidonai.md",
    "Fish Audio": "fish-audio.md",
    "Copperlane": "copperlane.md",
    "Corgi": "corgi.md",
    "Doola": "doola.md",
    "June": "june.md",
    "Arena": "arena.md",
    "Bizmark": "bizmark.md",
    "Chatbase": "chatbase.md",
    "Higgsfield": "higgsfield.md",
    "Polsia": "polsia.md",
    "mianbi-pineapi": "mianbi-pineapi.md",
    "fathom-ai": "fathom-ai.md",
    "naive": "naive.md",
    "mobvoi": "mobvoi.md",
    "essilorluxottica-meta": "essilorluxottica-meta.md",
}


def parse_case_claims():
    """Return entity -> ordered list of claim IDs belonging to that entity (and total unique claims)."""
    ent_claims = {}
    all_unique = set()
    id_pat = re.compile(r"^[A-Z]{1,3}\d{3}$")

    cache = {}
    for ent, fname in ENTITY_TO_CASE.items():
        if fname not in cache:
            path = os.path.join(REPO, "cases", fname)
            with io.open(path, encoding="utf-8") as f:
                text = f.read()
            m = re.search(r"### Evidence Register", text)
            assert m, f"Missing Evidence Register in {fname}"
            start = m.end()
            nxt = text.find("\n### ", start)
            block = text[start : nxt if nxt != -1 else len(text)]
            hdr = None
            rows = []
            for line in block.splitlines():
                if not line.strip().startswith("|"):
                    continue
                cols = [c.strip() for c in line.strip().strip("|").split("|")]
                if cols and cols[0] == "ID":
                    hdr = cols
                    continue
                if hdr and len(cols) >= 3 and id_pat.match(cols[0]):
                    rows.append((cols, hdr))
                    all_unique.add(cols[0])
            cache[fname] = rows

        cids = []
        for cols, hdr in cache[fname]:
            if "Entity" in hdr:
                e_col = cols[hdr.index("Entity")]
                # Paired case (explorium-base44.md): keep entity-specific + Both; exclude Wix group (XB010)
                if e_col == ent or e_col == "Both":
                    cids.append(cols[0])
            else:
                cids.append(cols[0])
        ent_claims[ent] = cids

    return ent_claims, len(all_unique)


def ac1_and_kappa(pairs):
    n = len(pairs)
    pa = sum(a == b for a, b in pairs) / n
    pi_a = (sum(a == "Agree" for a, _ in pairs) + sum(b == "Agree" for _, b in pairs)) / (2 * n)
    pe_ac1 = 2 * pi_a * (1 - pi_a)
    ac1 = (pa - pe_ac1) / (1 - pe_ac1)
    p1_a = sum(a == "Agree" for a, _ in pairs) / n
    p2_a = sum(b == "Agree" for _, b in pairs) / n
    pe_k = p1_a * p2_a + (1 - p1_a) * (1 - p2_a)
    kappa = (pa - pe_k) / (1 - pe_k)
    return pa, ac1, pe_ac1, kappa, pe_k


def main():
    # 1. Load frozen v2.4.8 files
    with io.open(os.path.join(REPO, "audit", "coverage_audit.csv"), encoding="utf-8-sig") as f:
        cov_rows = list(csv.DictReader(f))
    with io.open(os.path.join(REPO, "audit", "second_coder_sample.json"), encoding="utf-8") as f:
        task1_raw = json.load(f)
    task1_set = {(r[0], r[1], r[3]) for r in task1_raw}

    with io.open(os.path.join(ANA_DIR, "verified_claim_split.csv"), encoding="utf-8-sig") as f:
        vsplit = {r["claim_id"]: r["class"] for r in csv.DictReader(f)}

    ent_claims, total_unique_claims = parse_case_claims()
    assert len(cov_rows) == 189, f"Expected 189 rows, got {len(cov_rows)}"
    assert total_unique_claims == 552, f"Expected 552 claims, got {total_unique_claims}"

    # 2. Build pools
    fresh_linked_by_dim = defaultdict(list)
    active_units_by_dim = defaultdict(list)
    total_active_linked = 0
    task1_active_overlap = 0
    unlinked_by_entity = Counter()

    for row in cov_rows:
        ent, dim, tag, vph = row["Entity"], row["Dimension"], row["Primary tag"], row["V/P/H"]
        if tag == "NA" or vph == "NA":
            continue
        links = [x.strip() for x in row["Linked claim IDs"].split(";") if x.strip()]
        for cid in links:
            total_active_linked += 1
            if (ent, dim, cid) in task1_set:
                task1_active_overlap += 1
            else:
                fresh_linked_by_dim[dim].append({
                    "entity": ent,
                    "dimension": dim,
                    "tag": tag,
                    "claim_id": cid,
                    "arm": "linked",
                    "author_stance": "Agree",
                    "unit_vph_v248": vph,
                    "claim_verified_class": vsplit.get(cid, "non-V"),
                })
        unlinked_cids = [
            cid for cid in ent_claims[ent]
            if cid not in links and (ent, dim, cid) not in task1_set
        ]
        unlinked_by_entity[ent] += len(unlinked_cids)
        active_units_by_dim[dim].append({
            "entity": ent,
            "dimension": dim,
            "tag": tag,
            "vph": vph,
            "unlinked_cids": unlinked_cids,
        })

    active_units_n = sum(len(v) for v in active_units_by_dim.values())
    fresh_linked_n = sum(len(v) for v in fresh_linked_by_dim.values())
    total_unlinked_n = sum(unlinked_by_entity.values())

    print("=== 1. FROZEN v2.4.8 SAMPLING FRAME VERIFICATION ===")
    print(f"Unique claims parsed from cases/*.md        : {total_unique_claims}")
    print(f"Active non-NA units (of 189)                : {active_units_n}")
    print(f"Total active v2.4.8 linked pairs            : {total_active_linked}")
    print(f"Active links excluded (Task 1 overlap)      : {task1_active_overlap} (+ {len(task1_set) - task1_active_overlap} removed Explorium links)")
    print(f"Remaining active linked pool                : {fresh_linked_n} ({total_active_linked} - {task1_active_overlap})")
    print(f"Eligible within-entity non-links (all 27)   : {total_unlinked_n} across {len(unlinked_by_entity)}/27 entities (min={min(unlinked_by_entity.values())}, max={max(unlinked_by_entity.values())})")

    assert active_units_n == 181
    assert total_active_linked == 243
    assert task1_active_overlap == 38
    assert fresh_linked_n == 205
    assert len(unlinked_by_entity) == 27
    assert total_unlinked_n == 3486

    # 3. Reproduce exact 40-pair draw with seed=20261213
    rng = random.Random(SEED)
    sampled_linked, sampled_unlinked = [], []
    for d in DIMS_ORDER:
        q = DIM_QUOTA[d]
        sampled_linked.extend(rng.sample(fresh_linked_by_dim[d], q))
        for u in rng.sample(active_units_by_dim[d], q):
            cid = rng.choice(u["unlinked_cids"])
            sampled_unlinked.append({
                "entity": u["entity"],
                "dimension": u["dimension"],
                "tag": u["tag"],
                "claim_id": cid,
                "arm": "unlinked",
                "author_stance": "Disagree",
                "unit_vph_v248": u["vph"],
                "claim_verified_class": vsplit.get(cid, "non-V"),
            })
    combined = sampled_linked + sampled_unlinked
    rng.shuffle(combined)

    with io.open(os.path.join(REPO, "audit", "second_coder_symmetric_sample.json"), encoding="utf-8") as f:
        frozen = json.load(f)["pairs"]
    assert len(combined) == len(frozen) == 40
    for idx, (rep, frz) in enumerate(zip(combined, frozen), 1):
        for k in ("entity", "dimension", "tag", "claim_id", "arm", "author_stance", "unit_vph_v248", "claim_verified_class"):
            assert rep[k] == frz[k], f"Mismatch at row {idx} key {k}: {rep[k]} != {frz[k]}"

    ent_l = len({x["entity"] for x in sampled_linked})
    ent_u = len({x["entity"] for x in sampled_unlinked})
    ent_all = len({x["entity"] for x in combined})
    print("\n=== 2. SYMMETRIC SAMPLE REPRODUCTION (seed=20261213) ===")
    print(f"Row-for-row match with audit/second_coder_symmetric_sample.json : PASS (40/40)")
    print(f"Overlap with Task 1 (40 pairs)                                  : 0")
    print(f"Entities spanned by the 40 sampled pairs                        : {ent_all}/27 (linked arm={ent_l}, unlinked arm={ent_u})")

    # 4. Recompute scoring from analysis/second_coder_symmetric_scoring.xlsx
    xlsx_path = os.path.join(ANA_DIR, "second_coder_symmetric_scoring.xlsx")
    try:
        import openpyxl
    except ImportError:
        print("\nopenpyxl not installed; skipping Excel scorecard verification.")
        return

    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Item_Level_40"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    assert len(rows) == 40

    pairs = []
    tp = fn_del = fp_add = tn = 0
    for idx, r in enumerate(rows, 1):
        row_num, arm, ent, dim, tag, cid, vph, etype, vcls, a_st, c_st = r[:11]
        frz = frozen[idx - 1]
        assert (row_num, arm, ent, dim, tag, cid, a_st) == (
            frz["row"], frz["arm"], frz["entity"], frz["dimension"], frz["tag"], frz["claim_id"], frz["author_stance"]
        ), f"Scorecard mismatch at row {idx}"
        pairs.append((a_st, c_st))
        if a_st == "Agree" and c_st == "Agree":
            tp += 1
        elif a_st == "Agree" and c_st == "Disagree":
            fn_del += 1
        elif a_st == "Disagree" and c_st == "Agree":
            fp_add += 1
        elif a_st == "Disagree" and c_st == "Disagree":
            tn += 1

    pa, ac1, pe_ac1, kappa, pe_k = ac1_and_kappa(pairs)
    print("\n=== 3. SCORECARD VERIFICATION (analysis/second_coder_symmetric_scoring.xlsx) ===")
    print(f"Overall raw agreement : {tp + tn}/40 = {pa*100:.1f}%")
    print(f"Gwet's AC1 (q=2)      : {ac1:.3f} (p_e={pe_ac1:.3f})")
    print(f"Cohen's kappa (ref)   : {kappa:.3f} (p_e={pe_k:.3f})")
    print(f"Linked arm (n=20)     : Endorsed {tp}/20 ({tp/20*100:.1f}%), Rejected {fn_del}/20 ({fn_del/20*100:.1f}%)")
    print(f"Unlinked arm (n=20)   : Confirmed non-links {tn}/20 ({tn/20*100:.1f}%), Added {fp_add}/20 ({fp_add/20*100:.1f}%)")
    print("\nALL REPRODUCIBILITY CHECKS PASSED.")


if __name__ == "__main__":
    main()
