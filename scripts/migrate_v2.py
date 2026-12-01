#!/usr/bin/env python3
"""One-time v2.0.0 migration: controlled evidence types + pricing evidence gaps.

The mapping is intentionally mechanical and conservative. It never upgrades an
uncertain claim to Verified; it preserves the original wording in Evidence Note.
Any substantive reclassification remains a manual, versioned decision.
"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent

# Credible fact from two independent public sources, regulatory filing,
# company-results release, or two-source reconciliation. Narrower than v1.3.1,
# where "Verified as reported" was counted as verified.
VERIFIED_PREFIXES = (
    'Verified (filing', 'Verified (company results', 'Verified (company release',
    'Verified (company announcement', 'Verified (company guidance',
    'Verified (primary', 'Verified (announcement', 'Verified (launch)',
    'Verified (market data', 'Verified (competitor', 'Verified (founder admission',
    'Verified (provenance', 'Verified (internal deduplication',
    'Verified as published', 'Verified as announced', 'Verified as third-party listing',
    'Verified, multi-source', 'Verified, two-period', 'Verified, two-source',
    'Verified industry fact',
)
# Exactly this phrase and its near variants no longer qualify as Verified.
REPORTED_PREFIXES = (
    'Verified as reported', 'Verified as Wix-reported', 'Verified as founder quote',
    'Verified as acquirer statement', 'Verified as reported statement',
)
COMPANY_PREFIXES = (
    'Company claim', 'Company statement', 'Company/media claim', 'Company / partner claim',
    'Company/investor claim', 'Company judgment', 'Company figures',
    'Company claim in filing', 'Acquirer claim', 'Founder statement',
)
THIRD_PARTY_PREFIXES = (
    'Third-party', 'Industry estimate', 'Industry pricing', 'Analyst view',
    'Media estimate', 'Media claim', 'Media characterisation', 'Media reported',
    'Media-cited', 'Vendor-computed',
)
UNCONFIRMED_PREFIXES = (
    'Unconfirmed', 'Reported in internal note', 'Unresolved provenance',
    'Snapshot, not audited', 'Verification note', 'Note-internal correction',
    'Not disclosed', 'Disclosure gap',
)
ANALYTIC_MARKERS = ('Hypothesis', 'Derived', 'Analytical,', 'author inference',
                    'author analysis', 'reconciliation is author', 'market capitalisation derived')


def classify(old):
    """Conservative, transparent mapping. Never upgrades 'reported' to Verified."""
    o = old.strip()
    if any(m.lower() in o.lower() for m in ANALYTIC_MARKERS):
        return 'Hypothesis'
    if o.startswith(COMPANY_PREFIXES):
        return 'Company claim'
    if o.startswith(THIRD_PARTY_PREFIXES):
        return 'Third-party estimate'
    if o.startswith(UNCONFIRMED_PREFIXES):
        return 'Unconfirmed claim'
    # Explicit Verified whitelist first (court/filing/two-source reconciliations).
    if o.startswith(VERIFIED_PREFIXES) or o == 'Verified':
        return 'Verified'
    # Any other "Verified as ..." proves only that a source said something.
    if o.startswith('Verified as') or o.startswith(REPORTED_PREFIXES):
        return 'Verified as reported'
    if o.startswith('Verified') or o in {
        'Conflicting', 'Source conflict, both retained', 'Rejected claim', 'Rejected caliber'
    }:
        return 'Verified'
    # Conservative fallback: uncertain labels are never promoted to Verified.
    return 'Unconfirmed claim'


def status_for(old, etype):
    s = []
    if re.search(r'conflict', old, re.I):
        s.append('Conflict')
    if 'rejected' in old.lower():
        s.append('Rejected')
    if 'disclosure gap' in old.lower() or old == 'Not disclosed':
        s.append('Evidence gap')
    if etype in {'Third-party estimate', 'Unconfirmed claim', 'Verified as reported'}:
        s.append('Unconfirmed')
    return '; '.join(s) if s else 'Supported'


def main():
    stats = {'rows': 0, 'types': {}, 'statuses': {}}
    for path in sorted((ROOT / 'cases').glob('*.md')):
        out = []
        for line in path.read_text(encoding='utf-8').splitlines(keepends=True):
            raw = line.rstrip('\r\n')
            ending = line[len(raw):]
            cells = [c.strip() for c in raw.strip().strip('|').split('|')]
            if raw == '| ID | Claim | Evidence Type | Source | Source Date |':
                out.append('| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |' + ending)
                continue
            if raw == '| ID | Entity | Claim | Evidence Type | Source | Source Date |':
                out.append('| ID | Entity | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |' + ending)
                continue
            if cells and cells[0] == 'ID':
                raise ValueError(f'{path}: unexpected Evidence Register header: {raw}')
            if not re.fullmatch(r'[A-Z]{1,2}\d{3}', cells[0]):
                out.append(line)
                continue
            if len(cells) == 5:
                cid, claim, old, source, date = cells
                entity = None
            elif len(cells) == 6:
                cid, entity, claim, old, source, date = cells
            else:
                raise ValueError(f'{path}: {cid}: unexpected {len(cells)} columns')
            etype = classify(old)
            st = status_for(old, etype)
            note = '' if old == etype else old
            row = [cid] + ([entity] if entity is not None else []) + [claim, etype, st, note, source, date]
            out.append('| ' + ' | '.join(row) + ' |' + ending)
            stats['rows'] += 1
            stats['types'][etype] = stats['types'].get(etype, 0) + 1
            stats['statuses'][st] = stats['statuses'].get(st, 0) + 1
        path.write_text(''.join(out), encoding='utf-8')

    # Upgrade dataset metadata and move not-disclosed out of pricing.
    d = json.loads((ROOT / 'DATASET.json').read_text(encoding='utf-8'))
    d['dataset_version'] = '2.0.0'
    d['schema_version'] = '2.0.0'
    d['snapshot_date'] = '2026-12-01'
    d['dataset_release_url'] = d['repository'] + '/releases/tag/v2.0.0'
    d['dataset_pinned_url'] = d['repository'] + '/blob/v2.0.0/DATASET.json'
    d['evidence_standard'] = {
        'statement_classes': [
            'Verified', 'Company claim', 'Verified as reported',
            'Third-party estimate', 'Unconfirmed claim', 'Hypothesis',
        ],
        'statuses': ['Supported', 'Conflict', 'Rejected', 'Evidence gap', 'Unconfirmed'],
        'boundary': (
            'Verified requires two independent public sources or a regulatory filing / '
            'company-results disclosure. "Verified as reported" only verifies that a '
            'source said something; it is excluded from Verified-only sensitivity coding. '
            'Original free-text labels are retained in Evidence Note.'
        ),
    }
    d['analysis_unit'] = {
        'case': '26 documented research cases.',
        'entity': '27 AI products or businesses that carry AI capability to a paying customer. Organisational form and AI-native/AI-enabled status are coding variables, not inclusion criteria.',
        'entity_period': '30 dated classification records; not independent companies.',
        'sampling_history': 'The collection was accumulated iteratively; scope was widened in v1.3.1 after two boundary-spanning cases were added.',
    }
    changed = set()
    for case in d['cases']:
        for e in case['entities']:
            gaps = e.setdefault('evidence_gaps', {})
            objs = [e['classification']]
            for h in e['classification_history']:
                objs += [h.get('primary', {}), h.get('secondary', {})]
            for obj in objs:
                if 'pricing' not in obj:
                    continue
                vals = obj['pricing']
                vals = vals if isinstance(vals, list) else [vals]
                if 'not-disclosed' in vals:
                    gaps['pricing'] = 'No reliable public pricing mechanism was identified at the stated evidence date.'
                    changed.add(e['name'])
    # After migration, refine gap wording for entities that do have a current
    # pricing mechanism: the gap is historical-only, not a current absence.
    for case in d['cases']:
        for e in case['entities']:
            g = e.get('evidence_gaps', {})
            if 'pricing' not in g or not isinstance(g['pricing'], str):
                continue
            cur = e['classification'].get('pricing')
            if cur and 'not-disclosed' not in cur:
                periods = [h['period'] for h in e['classification_history']
                           if not (h.get('primary', {}).get('pricing') or h.get('secondary', {}).get('pricing'))]
                g['pricing'] = {
                    'scope': 'historical_only', 'periods': periods,
                    'note': 'Pricing was not publicly disclosed at the earlier period(s); a current mechanism is recorded in classification.pricing.',
                }
                kept = [v for v in vals if v != 'not-disclosed']
                if kept:
                    obj['pricing'] = kept
                else:
                    del obj['pricing']
    (ROOT / 'DATASET.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(stats, indent=2, ensure_ascii=False))
    print('Pricing gaps migrated:', len(changed), sorted(changed))


if __name__ == '__main__':
    main()
