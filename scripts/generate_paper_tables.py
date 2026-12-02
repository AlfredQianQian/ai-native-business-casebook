#!/usr/bin/env python3
"""Generate every numeric table used in the SSRN working paper from DATASET.json
and the case evidence registers. Run this against a frozen tag so the paper's
figures and the archived dataset always agree.
"""
import json, re, glob, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def claims_by_type_and_status():
    cell = collections.Counter(); tt = collections.Counter()
    for f in sorted(glob.glob(str(ROOT / 'cases' / '*.md'))):
        t = Path(f).read_text(encoding='utf8').split('### Evidence Register')[1].split('\n### ')[0]
        hdr = [l for l in t.splitlines() if l.startswith('| ID')][0]
        cols = [c.strip() for c in hdr.strip().strip('|').split('|')]
        ti = cols.index('Evidence Type'); si = cols.index('Evidence Status')
        for line in t.splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if re.fullmatch(r'[A-Z]{1,2}\d{3}', c[0]):
                typ = c[ti]; tt[typ] += 1
                for s in c[si].split(';'):
                    if s.strip(): cell[(typ, s.strip())] += 1
    return cell, tt

def entity_pricing():
    d = json.loads((ROOT / 'DATASET.json').read_text(encoding='utf8'))
    tags = collections.Counter(); has = no = 0; gap = 0
    for c in d['cases']:
        for e in c['entities']:
            pr = e['classification'].get('pricing', [])
            pr = pr if isinstance(pr, list) else ([pr] if pr else [])
            for v in pr: tags[v] += 1
            if pr: has += 1
            else: no += 1
            if e.get('evidence_gaps', {}).get('pricing'): gap += 1
    return tags, has, no, gap

def case_disclosure():
    d = json.loads((ROOT / 'DATASET.json').read_text(encoding='utf8'))
    claims = {}
    for c in d['cases']:
        t = Path(c['file']).read_text(encoding='utf8').split('### Evidence Register')[1].split('\n### ')[0]
        n = sum(1 for l in t.splitlines() if re.fullmatch(r'[A-Z]{1,2}\d{3}', [x.strip() for x in l.strip().strip('|').split('|')][0]))
        claims[c['id']] = n
    byform = collections.Counter(); ncase = collections.Counter()
    for c in d['cases']:
        cid = c['id']
        form = 'listed-company unit' if cid == 'mobvoi' else ('cross-company arrangement' if cid == 'essilorluxottica-meta' else 'independent venture')
        byform[form] += claims[cid]; ncase[form] += 1
    return byform, ncase

def main():
    cell, tt = claims_by_type_and_status()
    types = ['Verified', 'Company claim', 'Verified as reported', 'Third-party estimate', 'Unconfirmed claim', 'Hypothesis']
    statuses = ['Supported', 'Conflict', 'Rejected', 'Evidence gap', 'Unconfirmed']
    print('## Table 1: evidence type by status')
    print('| Type | ' + ' | '.join(statuses) + ' | Claims |')
    print('|---|' + '---|' * (len(statuses) + 1))
    for ty in types:
        print('| ' + ty + ' | ' + ' | '.join(str(cell[(ty, s)]) for s in statuses) + f' | {tt[ty]} |')
    print('| **Total** | ' + ' | '.join(f'**{sum(cell[(ty, s)] for ty in types)}**' for s in statuses) + f' | **{sum(tt.values())}** |')
    print()
    tags, has, no, gap = entity_pricing()
    print('## Entity-level pricing')
    print(f'  has pricing: {has}, none: {no}, gap records: {gap}')
    print('  tags:', dict(tags), 'sum', sum(tags.values()))
    print()
    byform, ncase = case_disclosure()
    print('## Table 2: disclosure by case-level form')
    tot = sum(byform.values())
    for form in ['independent venture', 'listed-company unit', 'cross-company arrangement']:
        print(f'  {form}: cases {ncase[form]}, claims {byform[form]}, share {byform[form]/tot*100:.1f}%')
    print('  total claims:', tot)

    print()
    print('## Table 3: evidence coverage by dimension (V/P/H/NA)')
    audit_file = ROOT / 'audit' / 'coverage_audit.csv'
    if audit_file.exists():
        import csv as _csv
        with audit_file.open(encoding='utf-8-sig') as f:
            rows = list(_csv.DictReader(f))
        dims = ['ai_position','business_model','human_relationship','pricing','customer_type','deliverable','economic_value_capture_mechanism']
        cnt = {dim: {'V':0,'P':0,'H':0,'NA':0} for dim in dims}
        for r in rows:
            dim = r['Dimension']
            v = r['V/P/H'].strip()
            if dim in cnt and v in cnt[dim]:
                cnt[dim][v] += 1
        print('| Dimension | V | P | H | NA | Total |')
        print('|---|---:|---:|---:|---:|---:|')
        tv=tp=th=tn=0
        for dim in dims:
            c = cnt[dim]; tot = sum(c.values())
            tv+=c['V']; tp+=c['P']; th+=c['H']; tn+=c['NA']
            print(f'| {dim} | {c["V"]} | {c["P"]} | {c["H"]} | {c["NA"]} | {tot} |')
        print(f'| **Total** | **{tv}** | **{tp}** | **{th}** | **{tn}** | **{sum(cnt[d]["V"]+cnt[d]["P"]+cnt[d]["H"]+cnt[d]["NA"] for d in dims)}** |')
    else:
        print('  audit/coverage_audit.csv not found; run the audit first')

if __name__ == '__main__':
    main()
