---
title: "VERSIONING"
description: "Immutable release tags and citation guidance."
---

# Versioning and Immutable Citations

`main` is a living branch. It may be updated after a release (fixes, new notes, workflow changes). If you cite this casebook in a paper, report, or AI prompt that needs to be reproducible, cite the **tag**, not `main`.

## Current published releases

| Version | Tag URL | Notes |
|---|---|---|
| v2.4.8 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.4.8 | Zenodo DOI 10.5281/zenodo.25045312; completes the nine link-integrity corrections — the three Explorium units flagged pending in v2.4.7 (ai_position, customer_type, deliverable) are adjudicated to H; second adjudication pass downgrades EI001/EI019 to Company claim, MP025 to Hypothesis and NV020 to Unconfirmed claim (94 Verified remain); MP012 relabelled as syndicated event reporting; G003/DL005 evidence notes unified with other company-published product facts |
| v2.4.7 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.4.7 | Zenodo DOI 10.5281/zenodo.25042276; wording corrections for neutrality: EssilorLuxottica × Meta "failure sample" → "contrast case"; Jasper "user ignorance" → "information gap between users and model providers"; Explorium × Base44 title de-attributed from founder; EidonAI category "Failure and shutdown case" → "Shutdown case"; six cross-entity audit links reclassified, three flagged pending adjudication; `analysis/` claim-level Verified split added |
| v2.4.6 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.4.6 | Zenodo DOI 10.5281/zenodo.24771391; documentation site synced to v2.4.5 metadata; `build_pages.py` reads version and DOI from `CITATION.cff` instead of hardcoding; CI now fails if `docs/` is stale; `VERSIONING.md` default-citation line corrected |
| v2.4.5 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.4.5 | Zenodo DOI 10.5281/zenodo.24746922; publication readiness refinements: Unbabel asset-sale wording, EidonAI key finding, Explorium research question, CITATION preferred-citation |
| v2.4.4 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.4.4 | Zenodo DOI 10.5281/zenodo.24746606; publication readiness: risk wording corrections |
| v2.1.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.1.0 | Zenodo DOI 10.5281/zenodo.24736979; source audit: A-level URLs added for Arena S04, Explorium S05, Unbabel S04 and Mianbi S08/S09; Chatbase S01-S04 downgraded to `provenance only`, CB003 changed from Verified to Unconfirmed and CB006 corroboration note withdrawn; Higgsfield S05/S06 documented as one financing event; validator now accepts 7 or 8 Evidence Register columns |
| v2.0.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v2.0.0 | Evidence Register moved to a controlled vocabulary (six evidence types + status); `not-disclosed` removed from `pricing` and recorded in `evidence_gaps`; analysis unit clarified as AI product/business; Zenodo DOI 10.5281/zenodo.24716128 |
| v1.3.1 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.3.1 | Verification pass on the two hardware cases; research scope widened to cover product lines and partner arrangements; cross-case case count corrected |
| v1.3.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.3.0 | Two hardware cases added — Mobvoi and EssilorLuxottica × Meta; 26 cases total |
| v1.2.2 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.2.2 | Zenodo archival release — research boundary clarified and author name standardised; DOI 10.5281/zenodo.24703957 |
| v1.2.1 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.2.1 | Consistency patch — Naive source-check date unified across four files; validator checks Quick Reference and INDEX |
| v1.2.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.2.0 | Reconciled metadata and three more cases; 24 cases total; date consistency validator |
| v1.1.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.1.0 | Expanded case collection — twelve additional cases from earlier published research; 21 cases total |
| v1.0.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v1.0.0 | Stable research release — nine cases, ten value-capture values, positioning as an independent parallel research project |
| v0.3.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.3.0 | Research-content release — two new cases (Jasper, Coconote), `economic_value_capture_mechanism` taxonomy dimension, seven-case dataset |
| v0.2.3 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.2.3 | Consistency patch — Enjamb current classification aligned with human-facing files, version-reference fields split, stricter validator |
| v0.2.2 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.2.2 | Entity-level classification fix — flat current `classification` plus `classification_history` per company, with cross-field validation |
| v0.2.1 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.2.1 | Traceability hotfix — time-stamped classifications, pinned citations, CI validation |
| v0.2.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.2.0 | Infrastructure & Traceability Release — five cases, taxonomy, index, dataset, evidence registers |
| v0.1.0 | https://github.com/AlfredQianQian/ai-native-business-casebook/tree/v0.1.0 | Initial Public Release — five cases and evidence standard |

The tag points to a specific commit and does not move. `main` does.

After the v2.4.8 tag, `analysis/leave_one_entity_out.py` was added to `main` (reproduces the leave-one-entity-out sensitivity check from `audit/coverage_audit.csv` and `analysis/verified_claim_split.csv`; no data change). It ships with the next release tag; the check is also reproducible by hand from the two v2.4.8 files.

Also added to `main` after the v2.4.8 tag, with no change to any case, register, or audit data:

- `analysis/second_coder_scoring.xlsx` — the completed second-coder scoring workbook (summary plus per-row detail for the 40-pair link check and the 60-claim evidence-type re-adjudication, scored 2026-12-11 against the frozen v2.4.8 sample).
- `audit/second_coder_results_task1.csv` and `audit/second_coder_results_task2.csv` — the previously blank result templates, now filled with the completed judgments (row order and claim text unchanged from the frozen sample).
- `analysis/second_coder_results.md` — the scoring report: raw agreement 12/40 (30.0%, AC1 −0.346) for the link check and 41/60 (68.3%, AC1 0.626) for the type re-adjudication, with the disagreement tables and scoring conventions.
- `analysis/sensitivity_round10.py` / `analysis/sensitivity_round10.md` — the MP012-exclusion sensitivity check (strict coverage 9/189 = 4.8%; private group 1/168 = 0.6%).
- `analysis/conservative_link_round11.py` / `analysis/conservative_link_round11.md` — the conservative-link sensitivity scenarios (S6 contested-link removal, S7 plus EL020 downgrade, S8 plus MP012 exclusion) and the Task-1 AC1 audit, computed from released files only.

All of these are reproducible from the released v2.4.8 files plus the scoring workbook; they ship with the next release tag. The original v2.4.8 coding remains frozen — the sensitivity scenarios are alternative reporting lenses, not corrections.

There are two citation targets, and they intentionally use different tags:

- **The original five case texts** — cite `v0.2.0`. Those five files have not changed since that release, and their Evidence Register IDs are stable.
- **Cases added in v0.3.0** (`jasper.md`, `coconote.md`) — cite `v0.3.0`.
- **Cases added in v1.0.0** (`bindwell.md`, `light-anchor.md`) — cite `v1.0.0`.
- **Cases added in v1.1.0** (twelve cases, including `unbabel.md`, `eidonai.md`, `fish-audio.md`, `copperlane.md`, `corgi.md`, `doola.md`, `june.md`, `arena.md`, `bizmark.md`, `chatbase.md`, `higgsfield.md`, `polsia.md`) — cite `v1.1.0`.
- **Cases added in v1.3.0** (`mobvoi.md`, `essilorluxottica-meta.md`) — first published in `v1.3.0`; the current corrected text is in `v1.3.1` and later.
- **Cases added in v1.2.0** (`mianbi-pineapi.md`, `fathom-ai.md`, `naive.md`) — cite `v1.2.0`.
- **The casebook as a whole, `DATASET.json`, and entity classifications** — cite the current release, `v2.4.8` (DOI 10.5281/zenodo.25045312), which carries the controlled evidence vocabulary and the completed evidence-coverage audit. Earlier tags do not carry the clarified research-boundary statement or the Zenodo v2.0.0 DOI.

Each case's `pinned_url` in `DATASET.json` points to the tag in which it first appeared.

`DATASET.json` records both targets separately: `dataset_release_url` / `dataset_pinned_url` for the dataset, and `case_content_pinned_base_url` plus each case's `pinned_url` for case text. Do not read the case-content tag as the dataset version.

## How to cite a case

Use the pinned case URL under the tag:

```text
https://github.com/AlfredQianQian/ai-native-business-casebook/blob/v0.2.0/cases/gradient.md
```

The five v0.2.0 pinned case URLs are also recorded in `DATASET.json` under each case's `pinned_url`.

For the paired case, name the entity as well as the file:

```text
Explorium, in: Explorium × Base44 — Same Founder, Two Opposite Outcomes,
https://github.com/AlfredQianQian/ai-native-business-casebook/blob/v0.2.0/cases/explorium-base44.md
```

## What to include in a citation

- Case file (pinned URL)
- `sources_last_checked` date from the case metadata
- Relevant Evidence Register ID, for example `G005` for Gradient's $40m reconciled volume
- Version tag (`v0.2.0`)

Example:

```text
QIAN QIAN (Alfred), "Gradient — AI-Native Accounting with the Human in Front",
AI-Native Business Casebook, v0.2.0, sources last checked 2026-11-25,
https://github.com/AlfredQianQian/ai-native-business-casebook/blob/v0.2.0/cases/gradient.md
```

## Version policy

- **Patch version** (`v0.2.1`) — correction to an existing case, metadata, or validation tooling; no new cases.
- **Minor version** (`v0.3.0`) — new cases, new taxonomy dimension, or new cross-case analysis.
- **Major version** (`v1.0.0`) — reserved for a material change in evidence standard or scope.

A new release creates a new immutable tag. Older tags are not rewritten. If an error is found in a tagged version, the correction is published as a new patch tag and noted in the new Release Notes.

**Published releases are immutable.** Metadata or documentation corrections must be introduced through a subsequent release, never by moving or rewriting an existing published tag. This applies in particular once a tag is linked to a Zenodo DOI: moving the tag would break the archival citation. A known example is v1.2.2, whose tag still shows the v1.2.1 status line in its README; the tag stays as published, and later releases carry the corrected version metadata.

## Zenodo archive

- Version DOI (v2.4.8 — current): https://doi.org/10.5281/zenodo.25045312
- Version DOI (v2.4.7): https://doi.org/10.5281/zenodo.25042276
- Version DOI (v2.4.6): https://doi.org/10.5281/zenodo.24771391
- Version DOI (v2.4.5): https://doi.org/10.5281/zenodo.24746922
- Version DOI (v2.4.4): https://doi.org/10.5281/zenodo.24746606
- Version DOI (v2.1.0): https://doi.org/10.5281/zenodo.24736979
- Version DOI (v2.0.0): https://doi.org/10.5281/zenodo.24716128
- Version DOI (v1.3.1): https://doi.org/10.5281/zenodo.24715070
- Previous version DOI (v1.3.0): https://doi.org/10.5281/zenodo.24713305
- Previous version DOI (v1.2.2): https://doi.org/10.5281/zenodo.24703957
- Concept DOI: https://doi.org/10.5281/zenodo.24703956

The v1.3.1, v2.0.0 and earlier DOIs were minted by the Zenodo–GitHub integration on their release dates. The archive contains the public Casebook only; no unpublished theoretical manuscript is deposited there.

## Zenodo metadata standard

`CITATION.cff` follows CFF specification **1.2.0** (a fixed specification version, not the project version). It declares top-level `type: dataset` and `preferred-citation.type: data`, the values the CFF 1.2.0 schema accepts for a research collection. The author is recorded as `family-names: QIAN` and `given-names: QIAN`; Alfred is an English name and is not part of the academic name. The file passes `cffconvert --validate`, and `scripts/validate_casebook.py` checks the specification version, type values, and DOI on every push.

The GitHub–Zenodo integration is enabled. Publishing a GitHub Release mints a new version DOI and keeps a stable concept DOI. Because the integration assigns the `Software` resource type by default, the Casebook record was corrected to `Dataset` after publication; Zenodo allows metadata changes on a published record without changing its DOI. The archived file set is the public Casebook only. Unpublished theoretical manuscripts, model diagrams, and proposition lists are never deposited here.

A Zenodo DOI establishes when a public version of the Casebook existed. It does not establish priority over unpublished theoretical work. The author keeps a separate, dated research archive for manuscript drafts, submission receipts, reviewer reports, and revision history.

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). Licensed under [CC BY-NC 4.0](LICENSE).*

## Erratum

- The v2.4.5 tag contains README and CITATION.cff references to DOI 10.5281/zenodo.24746606, which is the v2.4.4 record. The correct DOI for v2.4.5 is 10.5281/zenodo.24746922. The tag itself is not modified; this note serves as the correction.