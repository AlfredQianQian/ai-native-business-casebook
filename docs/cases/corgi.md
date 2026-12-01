---
title: "Corgi — An AI-native insurance carrier"
description: "Can an AI carrier bind a custom policy in minutes, and at what human cost?"
---

# Corgi — Buying the Licence, Then Rewriting the Insurer with LLMs

## Case Metadata

| Field | Value |
|---|---|
| Category | AI-native full-stack insurance carrier · Regulated capital-intensive business · Growth-stage |
| Company Status | Active |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-10 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (funding and licence verified across trade press; ARR, valuation, churn and headcount company-reported or single-source and unconfirmed) |
| Research Question | Why did two twenty-something founders abandon selling AI software to insurers and instead buy a licensed carrier, and what does that choice buy and cost them? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-10-10). Non-public notes are labelled below. |

## Quick Reference

- **Company:** Corgi (Corgi Insurance)
- **Industry:** AI-native full-stack insurance carrier for startups
- **Business Model:** AI-native carrier selling insurance policies; premium pricing **not disclosed** as a rate card
- **AI Position:** `end-to-end` — AI takes a startup's data to a bound, customised policy in minutes; `execution-layer` as secondary (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `operational-outcome` — charged against an operational result completed on the customer's behalf (a bound policy) (see TAXONOMY §7)
- **Key Finding:** The moat is the licence, not the model. A roughly $35m acquisition plus about 18 months of regulatory approval bought a 49-state carrier licence with a captive reinsurer — something a competitor cannot copy with code. The AI then compresses underwriting, claims and compliance into minutes.
- **Evidence Limitation:** No audited revenue. ARR of ~$6m to $40m+, ~40% MoM growth, churn and the customer count are founder- or investor-reported and unaudited. Valuation (~$6.3bn) is a single source. Headcount figures conflict (~70 vs ~100+) and are unconfirmed. The licence-timing account differs across sources.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/corgi.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Corgi — AI-native full-stack insurance carrier for startups | Verified (trade press) |
| Founders | Nico Laqua (CEO, about 25, son of Lithuanian immigrants; father a USAA lawyer; Columbia computational biology/CS; former game publisher at Basket Entertainment/Picnic) and Emily Yuan (COO, Stanford dropout, Forbes 30 Under 30 2024) | Verified as reported |
| Founded | 2024, Y Combinator Summer batch (S24); SF headquartered | Verified as reported |
| Pivot | Started as a plan to sell AI software to insurers; changed inside YC to becoming a carrier — bought a licensed legacy insurer for roughly $35m and spent about 18 months in regulatory approval | Verified as reported |
| Licence | Full-stack underwriting licence across 49 states plus captive reinsurer; commonly dated July 2025, with a differing "late 2025" account | Verified as reported; timing conflict retained |
| Team | ~70 reported by one source; other sources put it at ~100+. Figures conflict and are unconfirmed | Conflicting, unconfirmed |
| Funding | $108m total (Seed + Series A); Kindred Ventures, Y Combinator, Contrary, Oliver Jung, SV Angel and others reported | Verified as reported |
| Valuation | ~$6.3bn reported by a single source | Unconfirmed |
| Customers | 40,000+ startups reported across 49 states; precise figure unconfirmed | Company claim, unconfirmed |
| Revenue | ARR ~$6m (May 2025) rising to $40m+ by end-2025; founder-reported, unaudited | Company claim |

## 2. Problem & Market

Traditional startup insurance is slow and document-heavy: a broker reviews, a human underwrites, and a policy can take weeks. Corgi's thesis is that insurance is among the most text-intensive industries (policies, claims, risk assessment and compliance filings), and text is what large language models handle well. The company first tried to sell that capability to incumbents, then concluded that rebuilding the industry required owning the licence. It bought a licensed carrier for roughly $35m and spent about 18 months in regulatory approval; its LLM agents now turn a startup's data into a bound, customised policy in minutes.

The market served is US startup insurance across 49 states. The sources do not independently quantify the addressable market. The reported customer count and ARR trajectory are the available demand signals, both unaudited.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | Insurance policies to startups, underwritten and administered by an AI-native carrier; modular coverage tiers |
| What is NOT sold | Software licences to insurers — the original plan was dropped inside YC |
| Structure | Carrier, not broker: the company holds the licence, reserves and reinsurance; heavier, but with a defensible position once running |
| Pricing | Premium-based; no public rate card in the sources — **not disclosed** as a comparable SaaS price |
| Revenue | ARR reported from ~$6m (2025-05) to $40m+ (end-2025); founder-reported, unaudited |
| Cost structure | AI replaces underwriting, claims and document review; a small team relative to a traditional carrier supports a high revenue-per-head figure |

The unit of sale is an operational result — a bound policy — rather than software or a decision input. Becoming the carrier is what lets the company capture that result directly; a broker model would have been lighter but without the licence moat.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Underwriting | LLM agent ingests a startup's data and issues a customised policy in minutes | Company claim |
| Claims, policy administration, risk assessment | "Human-meat" back-office processes replaced by LLM agents | Company claim |
| Product iteration | Insurance contracts treated as software objects, shipped like code; modular tiers Pre-Seed/Seed, Series A, Growth, Custom | Company claim |
| AI Liability / AI Malpractice | Coverage for model hallucination, algorithmic bias, training-data disputes and agentic autonomous action — risks traditional carriers exclude via ISO forms CG 40 47/48 and CG 35 08 | Company claim |
| Human role | Licence accountability, reserves, reinsurance and regulatory relations remain human/institutional | Verified as necessary |

Corgi's application layer replaces the document-and-judgement back office with LLM agents: underwriting, claims, policy administration and risk assessment. It also writes coverage for model hallucination, bias, training-data disputes and agentic action, which traditional ISO forms exclude. The scarce inputs are the licence and the capital; neither can be produced by writing code.

## 5. Human Capital

- Two founders in their mid-twenties; one is the son of Lithuanian immigrants and a USAA lawyer, with a computational-biology background and a prior game-publishing venture; the other is a Stanford dropout and Forbes 30 Under 30 honouree.
- Headcount is reported inconsistently: ~70 in one profile, ~100+ in other accounts. Both figures are unconfirmed and retained side by side rather than reconciled.
- The founder narrative — watching a parent type insurance documents character by character, then recognising that text-heavy insurance was a target for LLMs — is part of the company story, not a verified capability.
- A high revenue-per-head figure (~$40m ARR against a reported ~70 people) is an analytical calculation on an unaudited ARR and an unconfirmed headcount.

## 6. Unit Economics

> **The company has not disclosed audited revenue, gross margin, loss ratio or a premium rate card. The ARR series is founder- and investor-reported and unaudited. Headcount is reported as ~70 by one source and ~100+ by others; churn as "zero churn" by an investor and "sub-1%" by a company profile. Both pairs are retained.**

- The reported trajectory is ~$6m ARR (May 2025) to $40m+ by end-2025, at roughly 40% month-over-month growth — investor- and founder-reported, unaudited.
- Churn is reported inconsistently: "zero churn" by one investor source, "sub-1%" by a company profile. Both are retained; the conservative sub-1% figure is used in the assessment.
- The claimed unit economics are a scissors gap: AI inference cost falls while US underwriter and claims-adjuster wages rise. A policy that traditionally took three or more days of human underwriting is quoted in minutes, which the source reads as a fundamental redefinition of a policy's cost structure rather than an operating-expense saving.
- The counterweight is capital intensity: a carrier needs reserves and reinsurance. The ~$35m licence acquisition and $108m raised are material, so the "tiny team" framing does not remove the capital requirement.

**Verification needed:** audited ARR and loss ratio; the churn definition behind both figures; the customer count; the headcount; whether the ~$35m acquisition and $108m raise are audited; the survival of the ~$6.3bn valuation; and whether AI Liability claims have been tested.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Corgi** | AI-native full-stack carrier; owns licence and reinsurance | Licence plus data flywheel; captures the bound policy directly |
| **Traditional insurers / brokers** | Human underwriting, weeks-long cycles | High labour cost; slow; ISO exclusions leave agentic risks uncovered |
| **Insurtech brokers** | Light-weight broker model | Lower capital, but no licence moat |
| **General LLM / inference vendors** | Models anyone can call | The model is not the moat; licence, capital and data are |

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Capital intensity | Carrier status requires reserves and reinsurance; ~$35m plus $108m raised is not small | High (analytical) |
| Regulatory pace | Each new state and product line requires fresh approval, gating expansion | High (analytical) |
| Untested AI-liability pool | AI Malpractice covers model hallucination, bias and agentic action; no disclosed claim history validates the loss model | Medium-High (analytical) |
| Unverified metrics | ARR, growth, churn, customer count and headcount are unaudited or conflicting | Disclosure gap |
| Valuation fragility | ~$6.3bn rests on a single source | Unconfirmed |

## 9. Strategic Insights

1. **The licence was the asset to own.** Corgi dropped the plan to sell AI software to insurers and bought a licensed carrier instead. Competitors cannot reproduce the licence, regulatory relationships or capital base in code.
2. **Owning the carrier captures the whole outcome.** A broker model is lighter and has no licence moat. A carrier holds reserves and reinsurance, and once approvals are in place it captures the bound policy directly.
3. **Insurance runs on documents.** Policies, claims and filings are text, which lets an LLM-native operator reprice the whole cost structure.
4. **The data flywheel remains a claim.** More policies should produce thicker claims data, better underwriting and sharper pricing. The disclosed figures are unaudited, and no source demonstrates the loop.
5. **Regulation is both the barrier and the ceiling.** The same approvals that keep competitors out also set the pace of expansion and keep the company tied to capital.

## Post-Launch Developments

> **Checked:** 2026-11-30 across company-profile, investor and trade-press sources.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Model | Sell AI software to insurers | Own a full-stack carrier, 49 states plus captive reinsurer | Investor and trade press |
| Licence | — | Acquired for ~$35m; ~18 months of approval; commonly dated July 2025 | Company profile and trade press; timing differs |
| Revenue | — | ~$6m → $40m+ ARR reported; unaudited | Investor and founder reports |
| Funding | — | $108m total (Seed + Series A) | Multiple trade-press reports |

## What Would Change My Assessment?

- **Audited financials** (ARR, loss ratio and a defined churn measure) would move this from a claim-based case to an observable business model.
- **A confirmed headcount** resolving the ~70 vs ~100+ conflict would make the revenue-per-head thesis testable.
- **A disclosed claim history for AI Liability / AI Malpractice** would validate or break the new-risk-pool thesis.
- **Expansion to additional states or product lines on a stated timeline** would test the regulatory-pace constraint.
- **A second source for the ~$6.3bn valuation** would upgrade it from unconfirmed to reported fact.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | YC S24 founding; founders' identities; $108m funding across Seed and Series A; the full-stack carrier and captive-reinsurer licence; the pivot from selling software to owning a carrier |
| **Company claims** | ARR ~$6m to $40m+; ~40% MoM growth; churn figures; 40,000+ customers; product features; AI Malpractice coverage; ~$35m acquisition cost and ~18-month approval |
| **Analytical hypotheses** | Licence and capital as the moat; data flywheel; the inference-cost-vs-wage scissors gap; regulation as both barrier and ceiling |

**Source conflicts (all retained):**
- **Headcount:** ~70 in one company profile versus ~100+ in other accounts. Both unconfirmed; neither treated as settled.
- **Churn:** "zero churn" (investor source) versus "sub-1%" (company profile). Both retained; sub-1% used conservatively.
- **Licence timing:** most trade press dates approval/opening to July 2025; one profile says 49-state plus captive-reinsurer approval was completed in late 2025; Chinese-language coverage says July 2025 opening. July 2025 is adopted for approval/opening, with the regulatory wrap-up difference flagged.
- **Valuation:** ~$6.3bn from a single source — unconfirmed, not corroborated.
- **ARR trajectory:** ~$6m (May 2025) to $40m+ (end-2025) from investor/founder reports — unaudited.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| CG001 | Founded 2024 in YC Summer batch; founders Nico Laqua and Emily Yuan | Verified as reported | Unconfirmed |  | S03, S08 | 2024 |
| CG002 | ~$35m acquisition of a licensed legacy insurer; ~18 months of regulatory approval | Verified as reported | Unconfirmed |  | S03, S08 | 2024–2025 |
| CG003 | 49-state full-stack underwriting licence plus captive reinsurer; July 2025 vs "late 2025" accounts retained | Verified as reported | Conflict; Unconfirmed | Verified as reported conflict | S04, S07, S03 | 2025 |
| CG004 | ARR ~$6m (2025-05) rising to $40m+ by end-2025 | Company claim | Supported | Company claim, unaudited | S02 | 2025 |
| CG005 | ~40% month-over-month growth | Company claim | Supported | Company/investor claim | S02 | 2025 |
| CG006 | Churn: "zero churn" vs "sub-1%", both retained | Verified as reported | Conflict; Unconfirmed | Verified as reported conflict | S02, S03 | 2025 |
| CG007 | 40,000+ startup customers across 49 states; precise figure unconfirmed | Company claim | Supported | Company claim, unconfirmed | S08 | 2026 |
| CG008 | $108m total funding (Seed + Series A); Kindred Ventures, YC, Contrary, Oliver Jung, SV Angel reported | Verified as reported | Unconfirmed |  | S04, S05, S06 | 2025 |
| CG009 | ~$6.3bn valuation from a single source | Unconfirmed claim | Unconfirmed | Unconfirmed | S03 | 2025 |
| CG010 | Headcount ~70 vs ~100+, conflicting and unconfirmed | Verified as reported | Conflict; Unconfirmed | Verified as reported conflict, unconfirmed | S03 | 2025–2026 |
| CG011 | Under-10-minute quote and same-day bind; modular coverage tiers | Company claim | Supported |  | S01 | 2026 |
| CG012 | AI Liability / AI Malpractice covering hallucination, bias, training data and agentic action; ISO exclusion context | Company claim | Supported |  | S01, S03 | 2026 |
| CG013 | AI agents replace underwriting, claims, policy administration and risk assessment; contracts treated as software | Company claim | Supported |  | S03, S08 | 2025 |
| CG014 | Carrier rather than broker structure | Verified as reported | Unconfirmed |  | S02, S03 | 2025 |
| CG015 | Licence, capital and data flywheel — not the model — are the barriers | Hypothesis | Supported |  | Derived | 2026-11-30 |
| CG016 | Regulation and capital are both the moat and the growth ceiling | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Corgi, company website and product pages — https://www.corgi.insure/ — primary-source company claims on products and coverage — supports CG011, CG012
- **S02** — Quadri, "Why we invested in Corgi" — https://quadri.vc/insights/why-we-invested-in-corgi/ — investor perspective on ARR trajectory, growth and churn — supports CG004, CG005, CG006, CG014
- **S03** — Today in AI, Corgi company profile — https://www.todayin-ai.com/p/corgi — profile covering team, culture, licence timing, valuation and AI products — supports CG001, CG002, CG003, CG006, CG009, CG010, CG012, CG013, CG014
- **S04** — ReInsurance News, "Corgi secures $108m to expand AI-native insurance platform for startups" — https://www.reinsurancene.ws/corgi-secures-108m-to-expand-ai-native-insurance-platform-for-startups/ — trade press — supports CG003, CG008
- **S05** — Beinsure, "Insurtech Corgi raises $108mn" — https://beinsure.com/news/insurtech-corgi-raises-108mn — trade press — supports CG008
- **S06** — IIReporter, "Corgi raises $108m, launches AI-driven full-stack carrier for startups" — https://iireporter.com/corgi-raises-108m-launches-ai-driven-full-stack-carrier-for-startups/ — trade press — supports CG008
- **S07** — Insurance Business Mag, "Corgi lands carrier approval to scale AI-powered startup insurance" — https://www.insurancebusinessmag.com/us/news/breaking-news/corgi-lands-carrier-approval-to-scale-aipowered-startup-insurance-561619.aspx — trade press — supports CG003
- **S08** — Koipayment, founder-background and culture feature (Chinese-language) — https://koipayment.com/2026/06/04/ — secondary source — supports CG001, CG002, CG007, CG013
- **S09** — Author's internal Chinese research notes (2026-10-10), including the four-part strategic framing (not publicly distributed; retained for provenance) — provenance only

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
