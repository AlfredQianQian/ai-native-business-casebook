---
title: "README"
description: "Project positioning, evidence standard, case list, and how this project relates to Business & Investment Intelligence."
---

# AI-Native Business Casebook

> **Status: v2.4.8 — completed link-integrity adjudication.** Repository release v2.4.8; the three Explorium audit units flagged pending in v2.4.7 are adjudicated to H, and a second adjudication pass downgrades four claims (94 Verified remain). The v2.4.8 Zenodo version DOI is pending; the previous release v2.4.7 is archived at Zenodo DOI 10.5281/zenodo.25042276. The v2.4.6 archive is 10.5281/zenodo.24771391. Twenty-six researched cases, 27 AI products/businesses, 30 entity-period records; a ten-value economic value capture dimension within a seven-dimension controlled taxonomy; claim-level evidence registers with six controlled evidence types and CI-enforced validation; `pricing` evidence gaps recorded separately rather than as a value. `scripts/validate_casebook.py` runs on every push and pull request. Cross-case conclusions beyond description are deliberately deferred until the sample supports them. v2.4.5 records a source-level audit: A-level URLs added for four cases, Chatbase provenance and evidence type corrected, and Higgsfield financing reported as one 2026-08 round.

### Relationship to separate theoretical research

This repository documents AI products and businesses — the carrier that actually delivers AI capability to a paying customer — and how they capture economic value. That carrier may be a two-person venture, an AI hardware business inside a listed company, or an alliance between a model developer and a manufacturer. It is an empirical collection: case records, source registers, classification histories, and descriptive comparison. It does not publish the framework, propositions, or arguments developed in the author's separate academic manuscripts, and it makes no claim to establish them.

**Unit of analysis and sampling history.** The unit of analysis is the **AI product or business**, not the legal company: there are **26 cases, 27 entities (AI products/businesses), and 30 entity-period records**. Organisational form (independent venture / unit inside a listed company / cross-company arrangement) and the AI-native versus AI-enabled distinction are **coding variables**, not inclusion criteria. The collection was built iteratively: cases were accumulated first, and the scope was widened in v1.3.1 *after* Mobvoi and EssilorLuxottica × Meta were added. This was a post-hoc clarification of scope, not an ex ante sampling frame; a paper using this dataset must report that history rather than present the criteria as fixed in advance.

Those manuscripts share a research interest with the Casebook, but they have different questions and different contributions. Readers should not treat the public release of this collection as prior publication of any theoretical work conducted separately.

Cite the specific case, the repository version, and its `sources_last_checked` date. Attribution to QIAN QIAN is required; commercial reuse is not permitted under [CC BY-NC 4.0](LICENSE).

Each release tag and GitHub Release carries a public timestamp, so the availability date of a version can be checked independently of any later paper.

The current release (v2.4.8) will be archived at its own Zenodo version DOI once the GitHub Release is published; until then, the latest archived release (v2.4.7) is [10.5281/zenodo.25042276](https://doi.org/10.5281/zenodo.25042276). The concept DOI [10.5281/zenodo.24703956](https://doi.org/10.5281/zenodo.24703956) always resolves to the latest version. Earlier version DOIs are listed in [`VERSIONING.md`](VERSIONING.md). Cite the version DOI when reproducibility matters; use the concept DOI when referring to the project as a whole.


### Evidence-led research on AI products and businesses

## Research focus and unit of analysis

**AI-Native Business Casebook** studies the **AI product or business — the carrier that delivers AI capability to a paying customer**. The unit of study is whatever actually carries the capability, whether a two-person venture, an AI hardware business inside a listed company, or an alliance between a model developer and a manufacturer. Organisational form and the AI-native/AI-enabled distinction are coded as variables, not used as inclusion gates. The organising question is: **How do AI products and businesses position AI within value chains, organise human–AI work, and seek to capture economic value?** The collection was built iteratively: Mobvoi (a listed company's AI hardware segment) and EssilorLuxottica × Meta (a two-company arrangement) extended an initial focus on ventures, and the scope was widened in v1.3.1 *after* those cases were added — a post-hoc clarification, not an ex ante sampling frame.

The Casebook exists to study what conventional business analysis may overlook: new organisational forms, changing human–AI boundaries, emerging value-capture mechanisms, and the economic conditions under which AI businesses can succeed or fail. Method and cases still discipline each other — without cases, a method degenerates into a template; without method, cases degenerate into marketing copy.

## Evidence standard

Material facts, company-reported metrics, and analytical conclusions are explicitly distinguished. Key claims are traceable to their sources, and important limitations are recorded rather than silently resolved.

**Provenance:** the statement-class discipline used here was adapted from the author's earlier evidence standard developed for listed-company research. It is fully defined in this repository and its controlled vocabularies are enforced by CI; no external project is required to use or interpret the dataset. Unknowns are recorded as evidence gaps inside each case, not as a fourth kind of statement.

| Category | Meaning | Treatment |
|---|---|---|
| **Verified facts** | Confirmable from primary or reputable public sources — filings, regulator disclosures; or product facts (price, tier, feature, product form) published on the company's own page, which is the first-hand source for those facts | Stated as fact, with source and as-of date |
| **Company claims** | Capabilities, certifications, metrics, or plans reported by the company, founders, or their investors | Labelled as a claim; never silently upgraded to fact |
| **Analytical hypotheses** | Our inference from public information | Labelled as inference; supported or falsified rather than asserted |

**The verification boundary matters.** Confirming that a company website states "300+ integrations" verifies the *statement*, not the *capability*. Unless an integration, certification, or service level has been independently demonstrated, it is recorded as a company claim. The same applies to SOC 2 / ISO status and published efficiency figures.

**Evidence Register is a controlled vocabulary (v2.0.0).** Every claim row carries an `Evidence Type` from exactly six values — `Verified`, `Company claim`, `Verified as reported`, `Third-party estimate`, `Unconfirmed claim`, `Hypothesis` — plus an `Evidence Status` (`Supported`, `Conflict`, `Rejected`, `Evidence gap`, `Unconfirmed`) and an `Evidence Note` that preserves the original qualifier wording. **`Verified` is narrow**: it requires two independent public sources, or a regulatory filing / company-results disclosure, or a product fact (price, tier, feature, product form) published on the company's own page. A company page verifies that a fact was published on a given date; it does not verify that an advertised capability works as claimed in production. A phrase such as "Verified as reported" verifies only that a source said something; it is recorded as `Verified as reported` (not `Verified`) and is excluded from any Verified-only recoding. Third-party numbers that a company has not confirmed are `Third-party estimate` or `Unconfirmed claim`, never promoted to fact.

**What CI does and does not enforce.** `validate_casebook.py` enforces the structural integrity of the register, the controlled vocabularies, and source-to-claim traceability: it rejects out-of-vocabulary types or statuses, duplicate claim IDs, undefined source back-references and `not-disclosed` in `pricing`. It does **not** determine whether a claim typed `Verified` actually rests on two independent sources or a filing; that evidentiary qualification remains subject to documented researcher judgement. "Evidence-auditable" here means the register is structured and traceable enough for that judgement to be inspected and challenged, not that verification is automated.

Operational rules that apply across all cases:

- **Processing volume is never revenue.** Transaction volume reconciled, invoices processed, registrations, and ARR are four different things. ARR is a run rate, not audited revenue.
- **Conflicting sources are shown side by side.** Where a founding year, metric definition, or price differs between sources, the conflict is recorded rather than averaged or reconciled by guesswork.
- **A meaningful number without a denominator is not a result.** Accuracy, retention, and efficiency claims are quoted with the company's definition, or explicitly marked "definition not disclosed".
- **Group-level figures are not unit-level figures.** Parent-company margin, cash flow, or losses are never attributed to the subsidiary being studied.
- **Every case includes a falsifiability check** — `What Would Change My Assessment?` — so the research judgement can be revised rather than defended.
- **Public and internal sources are labelled separately.** References to the author's working notes are marked "not publicly distributed". They document provenance but are not evidence a reader can inspect.

## Case structure

Each case opens with a **Quick Reference** (company, industry, taxonomy tags, key finding, evidence limitation, last source check, canonical URL) and follows ten modules plus a falsifiability check, a post-launch watch note, and a source register:

1. **Company Profile** — entity, founders, stage, funding, team, status
2. **Problem & Market** — the actual job to be done, with the buyer's context
3. **Business Model** — what is sold, to whom, how it is priced and delivered
4. **AI Architecture (Division of Labor)** — where AI sits relative to the client and the human
5. **Human Capital** — who carries judgement, liability, and relationships
6. **Unit Economics** — what is known, what is not, and what must be verified
7. **Competitive Landscape** — alternatives compared on delivery model, not buzzwords
8. **Risks** — each tied to a basis and a level, with inference marked as such
9. **Strategic Insights** — the transferable judgement, stated narrowly
10. **Evidence Standard + Sources** — classification table, an **Evidence Register** with stable claim IDs, numbered sources with `Supports` back-references, and recorded conflicts

### Dates and status fields

| Field | Meaning |
|---|---|
| `case_created` | When research on the company first began, which may predate the Casebook |
| `casebook_entry_created` | When the case was added to this repository |
| `case_updated` | When this case file was last substantively revised |
| `sources_last_checked` | When the cited public sources were last actually re-checked — **not** the rewrite date |
| `company_status` | Operating status: `Active` / `Acquired` / `Shut Down` / `Pivoted` / `Unknown` |
| `verification_status` | Research freshness: `Current` / `Needs Re-verification` / `Historical Snapshot` |

Keeping content-editing dates separate from source-checking dates avoids treating a rewrite as a new fact check. Where a company has two entities with different outcomes, both statuses are recorded explicitly rather than merged.

## Case index

| Case | Sector | Core question | Company status | Verification status | Sources last checked |
|---|---|---|---|---|---|
| [Gradient](cases/gradient.md) | AI-native accounting services | Why put AI in the back office and a licensed CPA in front? | Active | Current | 2026-11-25 |
| [Billow](cases/billow.md) | AI-native accounting services | Can automation replace the work but not the signature? | Active | Needs Re-verification | 2026-11-30 (current positioning only) |
| [Enjamb Labs](cases/enjamb-labs.md) | Life-science R&D infrastructure | Why did the wedge shift from pharma workflows to Earned Intelligence? | Active | Current | 2026-11-30 |
| [Explorium × Base44](cases/explorium-base44.md) | Enterprise data / AI app generation | What actually differs between a shutdown and a near-$250m ARR? | Explorium: Shut Down / Base44: Acquired | Historical Snapshot | 2026-11-24 |
| [Evos](cases/evos.md) | AI operators for physical industries | How does an AI system earn autonomy from an experienced operator? | Active | Current | 2026-11-25 |
| [Jasper](cases/jasper.md) | AI marketing software / enterprise governance | What happens when the model you rent becomes your competitor? | Active (repositioned) | Needs Re-verification | 2026-11-30 |
| [Coconote](cases/coconote.md) | Consumer study subscription | How does a commodity capability become a paid workflow, and what does an acquirer buy? | Acquired by Quizlet | Needs Re-verification | 2026-11-30 |
| [Bindwell](cases/bindwell.md) | AI molecule discovery / IP licensing | Why sell the molecule instead of the tool that finds it? | Active | Needs Re-verification | 2026-11-30 |
| [Light Anchor](cases/light-anchor.md) | AI-native multi-brand operator | Can two people run ten brands on one shared operating memory? | Active | Needs Re-verification | 2026-11-30 |
| [Unbabel](cases/unbabel.md) | AI language operations | What remains when the capability you monetise becomes free elsewhere? | Acquired and wound down | Needs Re-verification |2026-11-30 |
| [EidonAI](cases/eidonai.md) | Robotics training data | Why did a data vendor close while its buyers kept raising? | Shut Down | Needs Re-verification |2026-11-30 |
| [Fish Audio](cases/fish-audio.md) | AI voice infrastructure | How does an open-source community become a paid API business? | Active | Needs Re-verification |2026-11-30 |
| [Copperlane](cases/copperlane.md) | Mortgage origination AI | What happens when two YC batches merge to remove the same review step? | Active | Needs Re-verification |2026-11-30 |
| [Corgi](cases/corgi.md) | AI-native insurance carrier | Can an AI carrier bind a custom policy in minutes? | Active | Needs Re-verification |2026-11-30 |
| [doola](cases/doola.md) | Formation and compliance SaaS | How does a commodity service become a recurring workflow? | Active | Needs Re-verification |2026-11-30 |
| [June](cases/june.md) | Product analytics | When analytics adds natural-language queries, who makes the decision? | Active | Needs Re-verification |2026-11-30 |
| [Arena](cases/arena.md) | AI model evaluation | How does a public leaderboard become a paid input? | Active | Needs Re-verification |2026-11-30 |
| [Bizmark](cases/bizmark.md) | Manufacturing AI | Can two people absorb a factory's quoting and scheduling work? | Active | Needs Re-verification |2026-11-30 |
| [Chatbase](cases/chatbase.md) | Customer service AI | What is sold when a bot is trained on a company website? | Active | Needs Re-verification |2026-11-30 |
| [Higgsfield](cases/higgsfield.md) | AI video generation | If the models are rented, what is the durable asset? | Active | Needs Re-verification | 2026-11-30 |
| [Polsia](cases/polsia.md) | Cross-border legal AI | How does cross-border legal work become a repeatable subscription? | Active | Needs Re-verification | 2026-11-30 |
| [Mobvoi](cases/mobvoi.md) | AI recording hardware | What happens when the device margin collapses to clear old stock? | Active | Current | 2026-12-01 |
| [EssilorLuxottica × Meta](cases/essilorluxottica-meta.md) | AI smart glasses | When the device sells at scale, who captures the value, and what do the share figures measure? | Active | Current | 2026-12-01 |
| [面壁 Pinea Pi](cases/mianbi-pineapi.md) | AI hardware / edge models | What happens when a model company builds the hardware itself? | Active | Needs Re-verification | 2026-11-30 |
| [Fathom AI](cases/fathom-ai.md) | Sales workflow agents | How do agents take over prospecting, and which Fathom is which? | Active | Needs Re-verification | 2026-11-30 |
| [Naive](cases/naive.md) | AI agent control layer | What does it mean to sell the layer between coding agents and business systems? | Active | Needs Re-verification | 2026-08-06 |

Two cases make an intentional pairing. **Gradient** and **Billow** operate in the same industry and at launch placed AI on opposite sides of the client relationship: Gradient kept the human in front and automated the back office; Billow sold automation to accounting firms. Billow's later "Hire your AI accountant" messaging means that contrast is now a **dated snapshot**, not a permanent taxonomy. The durable question is who owns the client relationship and who signs.

**Jasper** and **Coconote** were added in v0.3.0 to extend the value-capture comparison. Jasper monetised a temporary gap between model capability and user proficiency — a rent the model owner could and did close. Coconote took a commodity capability (transcription) and charged for the complete workflow around it. **Bindwell** and **Light Anchor** (v1.0.0) showed two further mechanisms: licensing an asset the model creates, and compounding a shared operating record across brands. **Twelve additional cases were added in v1.1.0**, drawn from the author's earlier published research — including three negative cases (Unbabel, EidonAI, and the Explorium side of the paired case), Chinese-outbound examples (Fish Audio, Polsia), and small-team operators (Bizmark, Chatbase, doola). Each is recorded with its source conflicts, rejected claims and disclosure gaps — none is presented as a template for success.

A note on provenance: the Billow case was reconstructed from the author's dated research logs and published note rather than from a standalone final draft. It is included because the underlying sources were captured at the time, but it carries a re-verification flag. This is stated in the case itself.

## Repository map

| File | Purpose |
|---|---|
| [`INDEX.md`](INDEX.md) | Compact case and entity index with classification tags, keywords and canonical case links |
| [`DATASET.json`](DATASET.json) | Structured metadata for programmatic retrieval: one flat current `classification`, one `classification_history` and `evidence_gaps` per AI product/business entity, plus `analysis_unit` and `evidence_standard` fields; two separate entities for the paired case |
| [`TAXONOMY.md`](TAXONOMY.md) | Seven-dimension controlled vocabulary: AI position, business model, human relationship, pricing, customer, deliverable, and economic value capture mechanism |
| [`llms.txt`](llms.txt) | Low-cost machine-reading entry point; not a guarantee of AI indexing |
| [`CROSS_CASE_ANALYSIS.md`](CROSS_CASE_ANALYSIS.md) | Descriptive comparison of the current cases, with explicit limits on what the sample supports |
| [`CASE_TEMPLATE.md`](CASE_TEMPLATE.md) | Standard case structure for new additions |
| [`docs/methodology/CONSTRUCT_AUDIT.md`](docs/methodology/CONSTRUCT_AUDIT.md) | Stage 1 construct audit of the seven dimensions: overlap findings, priorities and recorded decisions. Descriptive working document; does not change the schema. |
| [`docs/methodology/CODING_PROTOCOL.md`](docs/methodology/CODING_PROTOCOL.md) | Stage 2 re-coding rules per dimension, multi-label and conflict handling, and the test design that gates any schema change. Descriptive working document. |
| [`VERSIONING.md`](VERSIONING.md) | Immutable tag URLs and citation format for reproducible references |
| [`scripts/validate_casebook.py`](scripts/validate_casebook.py) | Offline structural checks: JSON, taxonomy vocabulary, dimension completeness, primary/secondary shape, entity classification consistency, links, claim IDs, evidence/source mapping, controlled evidence types and status, no `not-disclosed` in `pricing` |
| [`scripts/migrate_v2.py`](scripts/migrate_v2.py) | One-time, versioned v1.3.1→v2.0.0 migration of Evidence Register labels and pricing gaps; retained for provenance |
| [`scripts/build_pages.py`](scripts/build_pages.py) | Regenerates the GitHub Pages site under `docs/` from this repository's root files and `cases/`. `docs/` is generated output; edit the sources, not the copies. |
| [`.github/workflows/validate.yml`](.github/workflows/validate.yml) | Runs the validator on pushes to `main` and on pull requests |

## How to use this repository

- Read a case for the **evidence classification**, not only the conclusion. The classification is the durable part; the funding number is not.
- Use `CASE_TEMPLATE.md` when adding a case. Keep the module order so cases remain comparable.
- When a source contradicts a case, update the source register and the `sources_last_checked` date rather than silently changing a sentence.
- New cases should be added only when there is enough public evidence to support at least three *Verified facts* and a clearly labelled set of claims.
- For AI-assisted retrieval, start from `INDEX.md` or `DATASET.json`, then open the case's `Quick Reference` and `Evidence Register`. In `DATASET.json`, read an entity's `classification` for the present state and `classification_history` for any time comparison. Do not treat a company-reported capability as a verified fact.
- Cite the canonical case URL, not only the repository root. For the paired case, name the specific entity (Explorium or Base44).

## Scope and boundaries

- This is independent research for study and internal decision support. It is **not investment advice, a product recommendation, or a due diligence report**.
- The cases rely on public information. No non-public or confidential material is included.
- Companies evolve quickly. A case describes a company at its `sources_last_checked` date, not at the time you read it; `Post-Launch Developments` records known changes after that.
- The author has no known commercial relationship with the companies covered. Where a source is a paid or sponsored article, the case says so.
- The research text is licensed under [CC BY-NC 4.0](LICENSE). **Commercial reuse is not permitted.** Third-party names, logos, screenshots, and quoted media remain the property of their owners and are not covered by this licence.

## Citation

The permanent Zenodo archive of the latest published release (v2.4.7) is **[10.5281/zenodo.25042276](https://doi.org/10.5281/zenodo.25042276)**; the v2.4.8 version DOI will be added here after its GitHub Release is archived. GitHub generates APA and BibTeX formats from [`CITATION.cff`](CITATION.cff) via the **Cite this repository** button. The concept DOI, which resolves to the latest archived version, is [10.5281/zenodo.24703956](https://doi.org/10.5281/zenodo.24703956).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25042276.svg)](https://doi.org/10.5281/zenodo.25042276)

```
# Excerpt from CITATION.cff (CFF 1.2.0)
title: AI-Native Business Casebook
version: "2.4.8"
doi: 10.5281/zenodo.24703956
date-released: "2026-12-10"
```

If you reference a case in a paper or report, cite the specific case file together with its `sources_last_checked` date and, where useful, the relevant Evidence Register ID (for example `G005` for Gradient's reconciled transaction volume). For reproducible references, use the immutable tag URLs and format in [`VERSIONING.md`](VERSIONING.md); `main` is a living branch.

## Author

QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/)

Released under [CC BY-NC 4.0](LICENSE). Attribution required; commercial use reserved by the author.