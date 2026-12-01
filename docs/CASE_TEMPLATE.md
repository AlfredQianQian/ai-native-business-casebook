---
title: "CASE_TEMPLATE"
description: "The ten-module structure used by every case."
---

# Case Template

Copy this file to `cases/<company-slug>.md` and replace every bracketed placeholder. Keep the ten modules in order so cases stay comparable. Do not delete a module because the evidence is thin — state that the evidence is thin inside the module.

---

# [Company] — [one-line characterisation of the business]

## Case Metadata

| Field | Value |
|---|---|
| Category | [Sector · Business model, e.g. AI-native professional services · Accounting] |
| Company Status | [Active / Acquired / Shut Down / Pivoted / Unknown] |
| Verification Status | [Current / Needs Re-verification / Historical Snapshot] |
| Case Created | [YYYY-MM-DD — when research first began] |
| Case Updated | [YYYY-MM-DD — last substantive revision to this file] |
| Sources Last Checked | [YYYY-MM-DD — last date cited sources were actually re-checked] |
| Research Question | [the single question this case is designed to answer, not a company overview] |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | [Original research / Reconstructed from dated work records / Converted from original Chinese research] |

Dates describe different things: a rewrite is not a fact check. If only part of the source set was re-checked, say which part in `Post-Launch Developments`.

## Quick Reference

- **Company:** [Entity name; for paired cases, list both and say "cite separately"]
- **Industry:** [...]
- **Business Model:** [`taxonomy` value — see TAXONOMY.md]
- **AI Position:** [`taxonomy` value]
- **Economic Value Capture Mechanism:** [`taxonomy` value — where the money is actually made, e.g. `professional-augmentation`, `borrowed-capability-arbitrage`, `workflow-completion`]
- **Key Finding:** [one or two sentences; a judgement that can be wrong]
- **Evidence Limitation:** [what is not disclosed or not verified]
- **Last Source Check:** [YYYY-MM-DD]
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/[file].md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | [Legal or trading name, what it does] | [Verified / Company claim / Analytical hypothesis] |
| Founders | [Names, prior roles relevant to the business] | [...] |
| Founded | [Year — flag conflicting sources explicitly] | [...] |
| Stage / funding | [Round, date, investors; "not disclosed" where applicable] | [...] |
| Team | [Headcount **at the stated date**] | [...] |
| Headquarters | [Location] | [...] |

## 2. Problem & Market

[Describe the buyer's actual job to be done, in the buyer's context. What fails today, who absorbs the cost, and why existing tools do not solve it.]

[Market context, if used, must name the source and date. Third-party forecasts are labelled as such and are not used as evidence of this company's opportunity.]

## 3. Business Model

| Element | Detail |
|---|---|
| Product / service | [What is delivered] |
| Buyer | [Who pays — distinct from who uses] |
| Pricing | [Price, unit, billing basis, as-of date] |
| Delivery | [How the work actually gets done] |
| Commitment | [Any service-level promise — label as company claim] |

## 4. AI Architecture (Division of Labor)

| Layer | Who / what | Evidence |
|---|---|---|
| Back office | [What AI performs away from the client] | [Company claim / Verified / Hypothesis] |
| Front office | [Who the client actually interacts with] | [...] |
| Data policy | [Training, retention, access, compliance claims] | [...] |

[State the strategic placement of AI relative to the client and the human. If a comparison case places it differently, name that case.]

## 5. Human Capital

- [Who carries judgement, professional liability, and client trust?]
- [Which human roles are the scaling constraint?]
- [Founder intensity not visible in headcount — note it if sources describe it.]

## 6. Unit Economics

> **Explicitly state what the company has NOT disclosed** before writing any inference.

- [What the pricing implies about cost structure — labelled as inference.]
- [The one variable that would decide whether the model works.]
- [Numbers frequently misread: registrations, processing volume, ARR, group figures — clarify each if present.]

**Verification needed before any economic conclusion:** [list the specific missing data points].

## 7. Competitive Landscape

| Player | Model | AI position | Human role |
|---|---|---|---|
| **[Company]** | [...] | [...] | [...] |
| [Alternative] | [...] | [...] | [...] |
| [Alternative] | [...] | [...] | [...] |

[Compare on delivery model and who carries responsibility, not on feature lists.]

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| [Risk] | [Source or reasoning — be specific] | [High / Medium / Low / Disclosure gap], [Verified or Analytical] |

## 9. Strategic Insights

1. [A transferable judgement, stated narrowly.]
2. [A second judgement that qualifies or constrains the first.]
3. [Where the analysis stops — what cannot be concluded.]

## Post-Launch Developments

> **Checked:** [YYYY-MM-DD]. Record changes in public positioning after the original research. Do not silently rewrite the historical analysis — preserve the delta so positioning evolution becomes research material.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| [Product / buyer / channel] | [...] | [...] | [Company page / YC page — accessed date] |

If no material change was identified in the sources checked, say so explicitly rather than leaving this section blank.

## What Would Change My Assessment?

- [A specific, observable event or data point that would make the central judgement wrong.]
- [A second one, preferably pointing in the opposite direction.]
- [A disclosure that would materially strengthen the case.]

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | [...] |
| **Company claims** | [...] |
| **Analytical hypotheses** | [...] |

**Source conflicts (do not resolve by guessing):**

- [Metric / fact] — [source A says X as of date; source B says Y as of date; we retain both.]

### Evidence Register

Give every material claim a stable ID so a reader or AI system can trace it. Evidence Type is a **controlled vocabulary** of exactly six values: `Verified`, `Company claim`, `Verified as reported`, `Third-party estimate`, `Unconfirmed claim`, `Hypothesis`. `Verified` requires two independent public sources or a regulatory filing; `Verified as reported` only confirms that a source said something and is **excluded** from Verified-only analysis. Evidence Status is `; `-separated from {`Supported`, `Conflict`, `Rejected`, `Evidence gap`, `Unconfirmed`}. Preserve any original qualifier wording in Evidence Note rather than inventing a new type. For paired cases add an `Entity` column.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|---|---|
| X001 | [specific claim, with number/date] | Company claim | Unconfirmed | [original qualifier, if any] | S01 | YYYY-MM-DD |

### Sources — numbered, with `Supports` back-references:

- **S01** — [Company page / filing / interview — URL — accessed YYYY-MM-DD — source type] — supports X001, X002
- **S02** — [Press or trade source — URL — published YYYY-MM-DD — source type] — supports X003
- **S03** — [Original Chinese research note — retained by the author, not publicly distributed — written YYYY-MM-DD] — provenance only
- **S04** — [Author's internal research notes (not publicly distributed; retained for provenance). Do not present local file paths as reader-accessible evidence.] — context only

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
