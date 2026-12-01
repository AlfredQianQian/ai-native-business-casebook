---
title: "README"
description: "Project positioning, evidence standard, case list, and how this project relates to Business & Investment Intelligence."
---

# AI-Native Business Casebook

> **Status: v2.0.0 — controlled evidence vocabulary and analysis-unit clarification.** Twenty-six researched cases, 27 AI products/businesses, 30 entity-period records; a ten-value economic value capture dimension within a seven-dimension controlled taxonomy; claim-level evidence registers with six controlled evidence types and CI-enforced validation; `pricing` evidence gaps recorded separately rather than as a value. `scripts/validate_casebook.py` runs on every push and pull request. Cross-case conclusions beyond description are deliberately deferred until the sample supports them.

### Relationship to separate theoretical research

This repository documents AI products and businesses — the carrier that actually delivers AI capability to a paying customer — and how they capture economic value. That carrier may be a two-person venture, an AI hardware business inside a listed company, or an alliance between a model developer and a manufacturer. It is an empirical collection: case records, source registers, classification histories, and descriptive comparison. It does not publish the framework, propositions, or arguments developed in the author's separate academic manuscripts, and it makes no claim to establish them.

**Unit of analysis and sampling history.** The unit of analysis is the **AI product or business**, not the legal company: there are **26 cases, 27 entities (AI products/businesses), and 30 entity-period records**. Organisational form (independent venture / unit inside a listed company / cross-company arrangement) and the AI-native versus AI-enabled distinction are **coding variables**, not inclusion criteria. The collection was built iteratively: cases were accumulated first, and the scope was widened in v1.3.1 *after* Mobvoi and EssilorLuxottica × Meta were added. This was a post-hoc clarification of scope, not an ex ante sampling frame; a paper using this dataset must report that history rather than present the criteria as fixed in advance.

Those manuscripts share a research interest with the Casebook, but they have different questions and different contributions. Readers should not treat the public release of this collection as prior publication of any theoretical work conducted separately.

Cite the specific case, the repository version, and its `sources_last_checked` date. Attribution to QIAN QIAN is required; commercial reuse is not permitted under [CC BY-NC 4.0](LICENSE).

Each release tag and GitHub Release carries a public timestamp, so the availability date of a version can be checked independently of any later paper.

The archived v1.3.1 release has a Zenodo DOI: [10.5281/zenodo.24715070](https://doi.org/10.5281/zenodo.24715070). Earlier archives: [v1.3.0](https://doi.org/10.5281/zenodo.24713305). The previous archived version is [10.5281/zenodo.24703957](https://doi.org/10.5281/zenodo.24703957). The concept DOI, which resolves to the latest archived version, is [10.5281/zenodo.24703956](https://doi.org/10.5281/zenodo.24703956). Cite the version DOI when reproducibility matters; use the concept DOI when referring to the project as a whole.

> **v2.0.0 DOI pending.** The controlled-vocabulary changes in this release are on `main`. The version DOI above still points to v1.3.1 until a GitHub Release for v2.0.0 is published; `CITATION.cff` should be updated to the new version DOI at that point. Do not cite v2.0.0 by DOI before its release is archived.

### Evidence-led research on AI products and businesses

## How This Project Fits into a Broader Research Practice

**AI-Native Business Casebook** and [**Business & Investment Intelligence**](https://github.com/AlfredQianQian/Business-Investment-Intelligence) are two complementary research projects within an evidence-driven approach to understanding businesses. They focus on different company populations, development stages, and analytical questions — they are **not** a method and its subordinate database.

- **[Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence)** focuses primarily on **established businesses, listed companies, and investment or M&A targets** — including private targets where sufficient financial and operating evidence exists. It examines industry dynamics, competitive positioning, business fundamentals, earnings quality, cash flow, valuation, and investment risk. Its central question is: **How does an established business perform, sustain its competitive position, and create financial value?**
- **AI-Native Business Casebook** focuses on **AI products and businesses — the carrier that delivers AI capability to a paying customer**. The unit of study is whatever actually carries the AI capability, whether that is a two-person venture, an AI hardware business inside a listed company, or an alliance between a model developer and a manufacturer. Organisational form and the AI-native/AI-enabled distinction are coded as variables rather than used as inclusion gates. It examines operating models, human–AI division of labor, value creation and capture, monetisation, unit economics, and scalability, from concept validation through scaling, repositioning, acquisition, and failure. Its central question is: **Where does economic value accumulate when AI changes how the work is delivered, and can that position hold as the product and its competitors change?** Recent cases extended this scope: Mobvoi is a listed company whose AI hardware segment reports its own gross margin, and EssilorLuxottica × Meta is a two-company arrangement in which one partner manufactures and sells while the other supplies the model and the assistant.
- **Boundary with BII.** Both projects may study the same listed company, including Mobvoi. The distinction is the **unit of analysis and question**, not the company's size or listing status: BII analyses the company as a whole (financial performance, earnings quality, valuation, investment risk), whereas the Casebook analyses the specific AI product or business carrying the capability and asks where value accumulates in that arrangement. A listed company can therefore appear in both projects for different analytical purposes; this is not a duplication of scope.
- **Shared research principles.** Both projects follow an evidence-first discipline: verified facts, company-reported claims, analytical hypotheses, and evidence gaps are explicitly distinguished; every material conclusion is traceable to its sources and reasoning. The evidence requirements are adapted to each information environment — filings and data rooms for established businesses, published product/pricing evidence and founder disclosures for early-stage ventures.

The two projects are **complementary, not hierarchical**. The Casebook studies emerging business models and organisational forms; BII examines business performance and financial value where a more mature operating record exists. Insights from either may inform the other, but neither is a module of the other. **Xiaohongshu @做战略的Ray** is the communication channel through which selected findings are shared with a broader Chinese-speaking audience.

The Casebook exists to study what conventional business analysis may overlook: new organisational forms, changing human–AI boundaries, emerging value-capture mechanisms, and the economic conditions under which AI-native businesses can succeed or fail. Method and cases still discipline each other — without cases, a method degenerates into a template; without method, cases degenerate into marketing copy.

## Evidence standard

Material facts, company-reported metrics, and analytical conclusions are explicitly distinguished. Key claims are traceable to their sources, and important limitations are recorded rather than silently resolved.

**Canonical definition:** the three statement classes below, the separate Value Type and Statement Class fields, the independent Unknowns / evidence-gap register, and the date semantics are defined once in the [BII Evidence Standard](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/docs/evidence-standard.md). This repository follows that definition; it does not extend it separately. Unknowns are recorded as evidence gaps inside each case, not as a fourth kind of statement.

| Category | Meaning | Treatment |
|---|---|---|
| **Verified facts** | Confirmable from primary or reputable public sources — filings, published interviews, regulator disclosures; or the fact that a company page says something on a given date | Stated as fact, with source and as-of date |
| **Company claims** | Capabilities, certifications, metrics, or plans reported by the company, founders, or their investors | Labelled as a claim; never silently upgraded to fact |
| **Analytical hypotheses** | Our inference from public information | Labelled as inference; supported or falsified rather than asserted |

**The verification boundary matters.** Confirming that a company website states "300+ integrations" verifies the *statement*, not the *capability*. Unless an integration, certification, or service level has been independently demonstrated, it is recorded as a company claim. The same applies to SOC 2 / ISO status and published efficiency figures.

**Evidence Register is a controlled vocabulary (v2.0.0).** Every claim row carries an `Evidence Type` from exactly six values — `Verified`, `Company claim`, `Verified as reported`, `Third-party estimate`, `Unconfirmed claim`, `Hypothesis` — plus an `Evidence Status` (`Supported`, `Conflict`, `Rejected`, `Evidence gap`, `Unconfirmed`) and an `Evidence Note` that preserves the original qualifier wording. **`Verified` is narrow**: it requires two independent public sources, or a regulatory filing / company-results disclosure. A phrase such as "Verified as reported" verifies only that a source said something; it is recorded as `Verified as reported` (not `Verified`) and is excluded from any Verified-only recoding. Third-party numbers that a company has not confirmed are `Third-party estimate` or `Unconfirmed claim`, never promoted to fact. `validate_casebook.py` rejects any value outside these vocabularies, so "evidence-auditable" is enforced by CI rather than asserted.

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
| [Unbabel](cases/unbabel.md) | AI language operations | What remains when the capability you monetise becomes free elsewhere? | Entity wound up | Needs Re-verification |2026-11-30 |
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

## How the Projects Interact

The two projects share an evidence-first research discipline but retain independent analytical purposes.

[Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence) provides a structured approach to evaluating established businesses and investment targets. The Casebook documents emerging AI-native business models, organisational forms, and their economic foundations.

Research insights may flow in both directions: emerging business models can inform how established businesses are evaluated, while established-business analysis can provide reference points for assessing early-stage ventures. Neither project is a module, database, or subordinate component of the other.

## Citation

A machine-readable [`CITATION.cff`](CITATION.cff) is included. If you reference a case in a paper or report, cite the specific case file together with its `sources_last_checked` date and, where useful, the relevant Evidence Register ID (for example `G005` for Gradient's reconciled transaction volume). For reproducible references, use the immutable tag URLs and format in [`VERSIONING.md`](VERSIONING.md); `main` is a living branch.

## Author

QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/)

Released under [CC BY-NC 4.0](LICENSE). Attribution required; commercial use reserved by the author.