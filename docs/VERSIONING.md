---
title: "VERSIONING"
description: "Immutable release tags and citation guidance."
---

# Versioning and Immutable Citations

`main` is a living branch. It may be updated after a release (fixes, new notes, workflow changes). If you cite this casebook in a paper, report, or AI prompt that needs to be reproducible, cite the **tag**, not `main`.

## Current published releases

| Version | Tag URL | Notes |
|---|---|---|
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

There are two citation targets, and they intentionally use different tags:

- **The original five case texts** — cite `v0.2.0`. Those five files have not changed since that release, and their Evidence Register IDs are stable.
- **Cases added in v0.3.0** (`jasper.md`, `coconote.md`) — cite `v0.3.0`.
- **Cases added in v1.0.0** (`bindwell.md`, `light-anchor.md`) — cite `v1.0.0`.
- **Cases added in v1.1.0** (twelve cases, including `unbabel.md`, `eidonai.md`, `fish-audio.md`, `copperlane.md`, `corgi.md`, `doola.md`, `june.md`, `arena.md`, `bizmark.md`, `chatbase.md`, `higgsfield.md`, `polsia.md`) — cite `v1.1.0`.
- **Cases added in v1.2.0** (`mianbi-pineapi.md`, `fathom-ai.md`, `naive.md`) — cite `v1.2.0`.
- **The casebook as a whole, `DATASET.json`, and entity classifications** — cite `v1.2.2`, the current default citation (`CITATION.cff` `preferred-citation`). Earlier tags do not carry the clarified research-boundary statement or the Zenodo DOI.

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

## Zenodo archive

- Version DOI (v1.2.2): https://doi.org/10.5281/zenodo.24703957
- Concept DOI: https://doi.org/10.5281/zenodo.24703956

Both were minted on 2026-12-01 by the Zenodo–GitHub integration. The archive contains the public Casebook only; no unpublished theoretical manuscript is deposited there.

## Zenodo readiness

`CITATION.cff` follows CFF specification **1.2.0** (a fixed specification version, not the project version). It declares top-level `type: dataset` and `preferred-citation.type: data`, the values the CFF 1.2.0 schema accepts for a research collection. The file passes `cffconvert --validate`, and `scripts/validate_casebook.py` checks the specification version and type values on every push.

No DOI is declared yet. A persistent DOI is planned after the JSIS submission has a decision, so that the archived casebook can be described as supporting research material for that paper rather than as a parallel theoretical contribution.

The GitHub–Zenodo automatic integration is deliberately **not** enabled. It mints a DOI for every release, including consistency patches such as v1.2.1. The intended path is a manual deposit of a stable snapshot, with DOI metadata added to `CITATION.cff` under `identifiers` and `doi` once assigned.

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). Licensed under [CC BY-NC 4.0](LICENSE).*
