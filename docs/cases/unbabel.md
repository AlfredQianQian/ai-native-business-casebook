---
title: "Unbabel — A translation pioneer defeated by the technology it pioneered"
description: "When the capability you monetise becomes free elsewhere, what remains?"
---

# Unbabel — When the Quality Gap You Sell Into Closes: An Acquisition Case

## Case Metadata

| Field | Value |
|---|---|
| Category | Enterprise machine translation (LangOps) · Human-in-the-loop MT · Acquisition and wind-down case |
| Company Status | Defunct — declared bankrupt 2026-03-10, liquidated 2026-07 |
| Verification Status | Needs Re-verification (creditor count and funding total conflict across media-transcribed sources; no audited accounts located) |
| Case Created | 2026-10-16 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (court dates and acquisition corroborated across press; all financial figures are media transcriptions of court files or aggregator estimates) |
| Research Question | What happened when a company whose product sat inside the AI-to-human quality gap faced closure of that gap? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes: a cloud draft (2026-10-16) and a local final draft v2.1 (2026-10-18). Non-public notes are labelled below. |

## Quick Reference

- **Company:** Unbabel
- **Industry:** Enterprise machine translation and language operations (LangOps)
- **Business Model:** `ai-enabled-service` — AI first-pass translation plus human post-editing, billed per word
- **AI Position:** `workflow` — the plugin sat inside the support agent's existing Zendesk / Salesforce workflow (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `borrowed-capability-arbitrage` — the moat depended on a machine-translation quality gap that neural MT and LLMs closed (see TAXONOMY §7)
- **Key Finding:** The company charged for a human buffer between a model and a customer. When general-purpose models made the buffer unnecessary, customers did not switch to a competitor — they called an API directly.
- **Evidence Limitation:** Revenue, valuation, debt and creditor counts are all media transcriptions of court files or aggregator figures; no audited accounts were located. The creditor count conflicts (about 36 versus 31) and the funding total conflicts ($91m versus over $100m). Both conflicts are retained, not reconciled.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/unbabel.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Unbabel — enterprise translation / LangOps, Lisbon | Verified (press + company integration documentation) |
| Founded | 2013, Lisbon; reported as the first Portuguese company admitted to Y Combinator (W14) | Verified as reported |
| Founders | Vasco Pedro (CEO) plus four others; five founders at formation | Verified as reported (aggregator) |
| Founder age | Not disclosed in any located source | Disclosure gap, not estimated |
| Funding | About $91m cumulative, including a $23m Series B (2018) and a $60m Series C (2019) led by Point72; a separate account says over $100m | Conflicting — see §10 |
| Peak valuation | About €300m (2025) | Verified as reported |
| Product shape | Plugin embedded in Zendesk, Salesforce and Intercom; per-segment quality score routes output either straight to the customer or to a human post-editor | Verified as published |
| Customers | Booking.com, Microsoft, easyJet; one account also lists Facebook / Oculus | Verified as reported |
| Status | Sold to TransPerfect 2025-08-22; bankrupt 2026-03-10; liquidation approved 2026-07 | Verified as reported |

## 2. Problem & Market

In 2013 machine translation was cheap and unreliable. Professional translation was accurate and expensive. Enterprises running multilingual support could not ship raw MT output to customers, so they paid for a human layer to sit between the two. Unbabel built its business on measuring that gap segment by segment: each piece of text was machine-translated, scored, and either sent straight to the customer or routed to a human post-editor.

The company's bet rested on a prediction the founder made in public. In 2023 he told industry media that human involvement in translation would fall from 95% to zero within three years. That figure is his forecast, reproduced here as a reported statement, not a measured industry statistic. Events moved close to it. By 2024 and 2025 general-purpose LLMs were producing support copy that was good enough for routine tickets, and any enterprise could call a model API for a small fraction of Unbabel's per-word rate. The work Unbabel charged for was the correction step, and that was the first thing the models removed.

## 3. Business Model

| Element | Detail |
|---|---|
| What was sold | Per-word translated content delivered through a human-in-the-loop pipeline inside the customer's helpdesk |
| Pricing | Metered by translation volume; enterprise contracts won through direct enterprise sales |
| Cost structure | Human post-editing was the dominant cost line; translators were paid by the hour; machine translation itself was near-free |
| Buyer | Multinational enterprises with high-volume multilingual support (Booking.com, Microsoft, easyJet) |
| What was not monetised | COMET, an open-source quality metric available to everyone; TowerLLM, a model whose lead over general models was described as temporary |
| Stated peak scale | A network of 55,000 freelance translators (company claim); about €300m valuation (2025) |

What Unbabel sold was neither software nor model access. It sold a labour buffer between a model's output and a customer's tolerance for error. The margin came from that buffer, and so did the vulnerability when the buffer narrowed.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| First-pass MT | Neural machine translation, later TowerLLM; the company claimed TowerLLM outperformed GPT-4o | Company claim |
| Quality scoring and routing | Each translation received a score; high-score output was delivered automatically and low-score output was routed to a human editor | Verified as published |
| COMET | Open-source translation quality metric, reported as adopted in industry and WMT-style competitions | Verified as published (free academic contribution) |
| Human post-editing | Freelance translators corrected the flagged segments; 55,000 at peak | Company claim |
| Human role | The paid, scalable-by-headcount layer that carried the chargeable margin | Verified as structurally necessary to the model |

The routing logic worked for its period. Machines handled the volume, and humans were paid only where the model failed. The design was sound; its assumption was not. Each improvement in model quality reduced the share of segments a human had to touch. At a high enough share of clean output, the pipeline had nothing left to do. COMET, the quality metric Unbabel released as open source, made the entire industry better at judging which model translates well. It functioned as a scoreboard for model iteration. The company helped build the measuring stick that closed its own gap, an observation drawn from the sequence of events rather than a disclosed fact.

## 5. Human Capital

- Vasco Pedro served as CEO throughout; his age is not disclosed in any located source and is deliberately not estimated.
- Five founders at formation; identities beyond Pedro are not consistently reported across sources.
- The 55,000 translators at peak were contractors, not employees. That kept the line variable in form, though the rates stayed fixed while volume fell.
- No full-time employees remained at liquidation (reported by two sources).
- No headcount-efficiency multiple is calculated: there are no audited accounts, and the network's size is a company claim.

## 6. Unit Economics

> **No audited accounts were located. All financial figures below are media transcriptions of court files or aggregator estimates and are labelled accordingly.**

- Revenue went from about €15.7m in June 2024 to €8.541m in June 2025, a 45.6% fall. ECO News reported the figures from court files.
- A different outlet described the customer count as "nearly halved" over the same period. Revenue and customer count moved in the same direction but measure different things, so both wordings stay here.
- Peak valuation was about €300m in 2025. TransPerfect bought the technology in August 2025 for an undisclosed price that several sources described as low.
- Liquidation debt was €15.5m. Sources disagree on the creditor count: Lusa / AMAN reported about 36, while another transcription of the court documents lists 31. Both are media transcriptions rather than the court file itself, and neither is confirmed. The gap comes from the same Lusa report describing "about 36 creditors" in one passage and naming a list of 31 in another, with IAPMEI appearing on the shorter list as a preferential creditor.
- The creditors' committee was proposed by the two largest holders, Iberis Bluetech Fund II and III, with claims of €4.2m and €7.2m. Wuessen, a Luxembourg financial firm holding a €2.4m claim and a pledge over a Unbabel bank account, contested both the committee composition and the preferential status given to IAPMEI.
- Buenavista Equity Partners filed a *pauliana* claim in December 2025 for €12.75m, arguing the TransPerfect sale undervalued the company and harmed creditors. The claim also sought to void the asset transfer. Wuessen argued Buenavista was not itself a creditor, while the insolvency practitioner recognised its claim. No ruling was located.
- The company had received €14.1m from Portugal's Recovery and Resilience Plan for an AI translation project. Reporting says the certified spend fell short of the contracted amount, leaving roughly €1.3m to return. IAPMEI managed part of the funds.
- Reporting before the bankruptcy described four consecutive quarters of negative EBITDA and debt linked to Silicon Valley Bank.
- Roughly $91m of financing went into a translator network and an enterprise sales force. Both were built for a per-word margin that disappeared. This is a reading of the funding and cost descriptions, not a company post-mortem.

**Verification needed:** the original court file resolving the creditor count; the TransPerfect sale price and audited accounts to 2025; the outcome of the *pauliana* claim; the RRP public-fund audit referenced in liquidation reporting; and a primary source for the $91m versus over-$100m funding discrepancy.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Unbabel** | Machine translation plus paid human post-editing, per word | Occupied the quality gap between model and enterprise acceptance |
| **General-purpose LLM APIs** | Direct translation, "good enough" for standard support | No rival won the accounts; customers left on their own |
| **TransPerfect** | The world's largest human language-services firm | Acquired the technology, not the operating business |
| **Other LangOps vendors** | Similar human-in-the-loop pipelines | Shared the same structural exposure to model improvement |
| **In-house enterprise localisation teams** | Buy API capacity directly | Removed the intermediary entirely |

No rival took the customer list. Customers left because a model API did the work more cheaply. That separates this case from a normal competitive loss: the displacement came from the supply side of the model.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Capability-gap dependency | The product existed only while MT quality was below enterprise tolerance | Realised |
| Cost-structure inversion | Inference cost fell while translator wages in North America and Europe rose | Realised |
| Free asset, paid layer | COMET was given away; the chargeable layer was the one LLMs removed | Realised |
| Financing amplified the fall | About $91m funded a fixed cost base that could not be unwound quickly | Realised (analytical) |
| Sale-undervaluation litigation | €12.75m *pauliana* claim, outcome not located | Unresolved |
| Claim hygiene | Creditor count, funding total and duration descriptors all conflict across sources | Disclosure gap |
| Public-fund audit | RRP audit referenced in liquidation reporting, unquantified | Unquantified |

## 9. Strategic Insights

1. **Which side of model capability is the business on?** Work that exists because the model is not good enough gets shorter-lived with every model release. Work that exists because the model is powerful gets longer-lived. Unbabel was on the first side.
2. **COMET was a genuine contribution and a weak moat at the same time.** It was useful to the industry precisely because it was free and open. That same openness meant it could not defend the revenue line.
3. **Watch the share of segments still routed to humans.** That share was the whole business. As it approached zero, the chargeable layer lost its purpose even though the customers were unchanged.
4. **Funding set the size of the loss.** The money bought translator scale and an enterprise sales force. When per-word revenue fell, that same scale became the base the creditors were chasing.

## Post-Launch Developments

> **Checked:** 2026-11-30 against ECO News, devs.com.pt, Lusa / AMAN and the TransPerfect acquisition announcement.

| Area | At peak | Current public record | Evidence |
|---|---|---|---|
| Ownership | Independent, about €300m valuation | Acquired by TransPerfect, 2025-08-22; technology and team into GlobalLink | TransPerfect announcement |
| Revenue | About €15.7m annualised (2024-06) | €8.541m (2025-06), −45.6% | ECO News, 2026-01-08 |
| Customers | Enterprise accounts including Booking.com, Microsoft, easyJet | "Nearly halved" year over year; no current count disclosed | devs.com.pt, 2026-07 |
| Legal status | Operating | Bankrupt 2026-03-10; liquidation approved 2026-07; debt €15.5m | devs.com.pt / Lusa |
| Legal exposure | None disclosed | €12.75m *pauliana* claim pending at reporting | Author's research notes |

## What Would Change My Assessment?

- **A disclosed sale price with audited accounts** would allow the "relatively low price" description to be tested rather than repeated.
- **A primary court document resolving 36 versus 31 creditors** would remove the most concrete open conflict in the record.
- **The outcome of the *pauliana* claim** would establish whether the acquisition was a distressed technology purchase or a voidable transaction.
- **Evidence that COMET or TowerLLM produced licensing revenue** would weaken the "free asset, paid layer" thesis.
- **A reliable source resolving $91m versus over $100m in funding** would change the scale of the financing-amplification claim.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | 2013 Lisbon founding and YC W14 admission; 2025-08-22 TransPerfect acquisition; 2026-03-10 bankruptcy declaration; 2026-07 liquidation approval — each reported across multiple outlets |
| **Company claims** | TowerLLM outperforming GPT-4o; 55,000 freelance translators at peak; the 2023 "95% to zero" prediction is a reported founder statement, not an audited forecast |
| **Analytical hypotheses** | The moat was a rented quality gap; COMET accelerated the commoditisation it depended on; financing converted a model failure into a larger creditor pool |

**Source conflicts and rejected claims (retained, not reconciled):**

- Creditor count: about 36 (Lusa / AMAN) versus 31 (a separate transcription of court documents). Both are media-transcribed, neither is primary, and neither is confirmed. The case does not adopt either number.
- Funding total: about $91m (aggregator and local final draft) versus over $100m (devs.com.pt). Both retained; the case uses $91m with the alternative noted.
- Duration descriptors: the cloud draft describes twelve years on AI translation; the local final draft describes thirteen years of cumulative funding. Both descriptions exist; the case records the founding year (2013) instead of choosing between them.
- Revenue decline versus customer decline: −45.6% revenue (ECO News) and "nearly halved" customers (devs.com.pt) are different measures with the same direction. Both original wordings are kept.
- **Date of the founder's court statement** — court reporting spans the March 2026 bankruptcy declaration and the July 2026 liquidation; the precise date of "I am defeated by Artificial Intelligence" is not confirmed.
- Undisclosed items: founder age; TransPerfect sale price; current team destination; COMET citation count. None is estimated.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| UB001 | Founded 2013 in Lisbon; first Portuguese company in Y Combinator (W14) | Verified as reported | Unconfirmed |  | S05 | 2026-10-16 |
| UB002 | Five founders at formation; Vasco Pedro as CEO | Verified as reported | Unconfirmed |  | S05 | 2026-10-16 |
| UB003 | Founder age not disclosed | Unconfirmed claim | Evidence gap; Unconfirmed | Disclosure gap | S07 | 2026-10-18 |
| UB004 | About $91m cumulative funding, incl. $23m Series B (2018) and $60m Series C (2019, Point72-led) | Verified as reported | Unconfirmed |  | S05 | 2026-10-16 |
| UB005 | Alternative funding figure "over $100m" | Unconfirmed claim | Conflict; Unconfirmed | Unconfirmed — conflicting | S02 | 2026-07 |
| UB006 | COMET open-source quality metric adopted as an industry standard | Verified as reported | Supported | Verified as published | S05 | 2026-10-16 |
| UB007 | TowerLLM claimed to outperform GPT-4o | Company claim | Supported |  | S05 | 2026-10-16 |
| UB008 | 55,000 freelance translators at peak | Company claim | Supported |  | S05 | 2026-10-16 |
| UB009 | Product is a plugin embedded in Zendesk / Salesforce / Intercom with per-segment MT Score routing | Verified as reported | Supported | Verified as published | S07 | 2026-10-18 |
| UB010 | Customers Booking.com, Microsoft, easyJet; one account adds Facebook / Oculus | Verified as reported | Unconfirmed |  | S05 | 2026-10-16 |
| UB011 | 2023 prediction: human involvement in translation to fall from 95% to zero in three years | Verified as reported | Unconfirmed | Verified as reported statement | S06 | 2023 |
| UB012 | Revenue about €15.7m (2024-06) to €8.541m (2025-06), −45.6% | Verified as reported | Unconfirmed | Verified as reported (court files via press) | S01 | 2026-01-08 |
| UB013 | Customer count "nearly halved" over the same period | Verified as reported | Unconfirmed |  | S02 | 2026-07 |
| UB014 | Peak valuation about €300m (2025) | Verified as reported | Unconfirmed |  | S01 | 2026-01-08 |
| UB015 | Sold to TransPerfect 2025-08-22 at an undisclosed, "relatively low" price; Pedro stayed for integration | Verified as reported | Unconfirmed |  | S04 | 2025-08-22 |
| UB016 | Buenavista €12.75m *pauliana* claim filed 2025-12, outcome not located | Verified as reported | Unconfirmed |  | S07 | 2026-10-18 |
| UB017 | Lisbon court declared bankruptcy 2026-03-10 | Verified as reported | Unconfirmed |  | S02 | 2026-03-10 |
| UB018 | Liquidation approved 2026-07; debt €15.5m | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |
| UB019 | Creditor count conflict: about 36 (Lusa / AMAN) versus 31 (other court transcription) | Unconfirmed claim | Conflict; Unconfirmed | Unconfirmed — conflicting | S03 / S07 | 2026-07-02 |
| UB020 | "I am defeated by Artificial Intelligence" — founder statement reported in court coverage | Verified as reported | Unconfirmed |  | S02 | 2026-07 |
| UB021 | No full-time employees remained at liquidation; four quarters of negative EBITDA; SVB-linked debt | Verified as reported | Unconfirmed |  | S01 / S02 | 2026-07 |
| UB022 | Value capture was a rent on the gap between MT quality and enterprise trust; the gap closed | Hypothesis | Supported |  | Derived | 2026-11-30 |
| UB023 | COMET helped accelerate the commoditisation the business depended on | Hypothesis | Supported |  | Derived | 2026-11-30 |
| UB024 | Creditors' committee proposed by Iberis Bluetech Fund II and III with claims of €4.2m and €7.2m | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |
| UB025 | Wuessen held €2.4m claim and a pledge over a Unbabel bank account; contested committee and IAPMEI status | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |
| UB026 | IAPMEI listed as preferential creditor on the 31-creditor list | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |
| UB027 | €14.1m RRP grant received; certified spend short, about €1.3m to return | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |
| UB028 | Buenavista was not a creditor per Wuessen; insolvency practitioner recognised its claim | Verified as reported | Unconfirmed |  | S03 | 2026-07-02 |

### Sources

- **S01** — ECO News (econews.pt), report on Unbabel's financials — published 2026-01-08 — third-party reporting citing court files — supports UB012, UB014, UB021
- **S02** — devs.com.pt, report on the bankruptcy and liquidation — published 2026-07 — third-party reporting — supports UB005, UB013, UB017, UB020, UB021
- **S03** — Lusa / AMAN, report on the creditors' liquidation vote — published 2026-07-02 — third-party reporting citing court documents — supports UB018, UB019, UB024–UB028
- **S04** — TransPerfect announcement of the acquisition of key Unbabel assets, consideration undisclosed — https://www.transperfect.com/press/unbabel-acquisition/ — published 2025-08-22 — primary-source company statement — supports UB015
- **S05** — getmacha.com company profile and a LinkedIn long-form account by Arthur Wetzel — checked 2026-10-16 — third-party aggregator and secondary account — supports UB001, UB002, UB004, UB006, UB007, UB008, UB010
- **S06** — Slator and industry media coverage of the 2023 founder prediction — 2023 — third-party reporting — supports UB011
- **S07** — Author's internal Chinese research notes: cloud draft (2026-10-16) and local final draft v2.1 (2026-10-18), including the data-caliber tables, the 31-versus-36 creditor conflict and the rejected figures (not publicly distributed; retained for provenance) — provenance only — supports UB003, UB009, UB016, UB019

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
