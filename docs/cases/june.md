---
title: "June — Product analytics with the model behind the interface"
description: "When analytics adds natural-language queries, who actually makes the decision?"
---

# June — The Product Manager Who Could Not Write SQL, and the Team Amplitude Bought

## Case Metadata

| Field | Value |
|---|---|
| Category | Product analytics · Natural-language-to-SQL · Acqui-hire |
| Company Status | Acquired / operations ceased (acqui-hire by Amplitude, August 2025) |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-11 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (acquisition, shutdown and funding verified; financial and usage figures founder-reported and unaudited) |
| Research Question | How did a small, B2B-SaaS-only product analytics tool turn "no SQL required" into an asset a Nasdaq-listed incumbent chose to acquire rather than out-compete? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-11-30). Non-public notes are labelled below. |

## Quick Reference

- **Company:** June (june.so; legal name June, Inc.)
- **Industry:** Product analytics for B2B SaaS
- **Business Model:** Subscription SaaS product analytics, augmented from 2023 by LLM-driven natural-language queries — **financials not audited**
- **AI Position:** `front-office` — non-technical users query data directly in natural language
- **Economic Value Capture Mechanism:** `decision-input` — analytics output feeds product-team decisions; the AI is not the asset sold (see TAXONOMY §7)
- **Key Finding:** June's durable value was not the text-to-SQL feature but a deliberately narrow company-level analytical unit plus founder-led community distribution; the acquirer's own public characterisation named product, brand and community, not technology.
- **Evidence Limitation:** ARR and revenue undisclosed; profitability claimed in two conflicting versions by the founders; acquisition price undisclosed; "GPT-4" versus "LLMs" framing differs between founder and acquirer; G2 4.9 and "Twilio Segment fastest-growing app" lack primary sources.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/june.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | June — product analytics built around the company as the unit of analysis | Verified (company site, Dealroom) |
| Founders | Enzo Avigo (product; previously Intercom, N26, Zalando) and Ferruccio Balestreri (engineer); both ex-Intercom | Verified as reported |
| Origin | Avigo's inability to write SQL at Intercom and repeated waiting on the data team | Company claim (founder account) |
| Founded / accelerator | 2021; Y Combinator Winter 2021 | Verified as reported (Dealroom, LinkedIn) |
| Funding | Approximately $2m seed led by Point Nine; Dealroom records $1.9m seed plus $125k from YC and an undisclosed s16vc amount | Verified as reported; founder-stated total unaudited |
| Team | Peak given as 8–14 depending on source; distributed across European and Asian time zones | Conflicting; see §10 |
| Headquarters | San Francisco | Verified as reported |
| Outcome | Shutdown announced 2025-07-08, service ceased 2025-08-08; founding team joined Amplitude (NASDAQ: AMPL); acqui-hire of people, not product, price undisclosed | Verified (company announcement, acquirer earnings call) |

## 2. Problem & Market

June sold product analytics to B2B SaaS companies. Its premise was that these companies did not primarily need to know what an individual user clicked; they needed to know which customer companies were adopting the product and likely to renew. June made the account the unit of analysis: adoption and renewal reporting per company, pre-built templates, and charts available within minutes of connecting Segment.

The company grew out of founder Enzo Avigo's own gap: he could not write SQL at Intercom and waited half a day for the data team each time a colleague asked for a number, then left with a colleague to build the tool himself. June went through Y Combinator's Winter 2021 batch. The company later pointed to usage data in support of the narrow focus: the heaviest users spent their time on company-profile pages, with some opening twenty different company profiles in a day. The company concluded that this audience cared only about the company unit and built the product around it. This is a company claim about user behaviour, not independently observed data.

The addressable market is B2B SaaS teams without dedicated analysts. No third-party market sizing for June's segment is disclosed in the sources.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | A product analytics application for B2B SaaS, organised around company-level adoption and renewal |
| Delivery | Segment integration, pre-built templates, no SQL authoring required; from 2023 a natural-language query layer |
| Billing | Subscription SaaS in product shape; **exact pricing and contractual terms not disclosed** |
| Revenue / ARR | **Not disclosed.** LeadIQ third-party estimate of $1m–$10m is unconfirmed and non-official |
| Profitability | Two founder-sourced statements: "close to profitable (not every month, but close)" and "gone from zero to profitable" in the shutdown letter; both unaudited |
| Exit | Acqui-hire by Amplitude; consideration not disclosed |

The unit of sale remained software access throughout. Unlike a tool vendor pivoting to services, June monetised the same product before and after the 2023 AI addition; the AI lowered the skill threshold rather than creating a new billable object.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| June AI (2023) | A plain-language question is translated into SQL by GPT-4; a chart is rendered; the generated SQL remains visible and editable | Company claim via Product Hunt launch and founder account |
| Model framing | Founder statements specify GPT-4; Amplitude's Q2 2025 earnings call refers to LLMs generally, without naming a model | Conflict; preserved, not reconciled |
| Human role | The user reviews and may edit the generated SQL; the founder remained the primary distribution channel through writing, podcasts and developer communities | Company claim / verified as reported |
| Onboarding | Team members personally onboarded more than 1,000 startups over five years, per the shutdown letter | Company claim |

From 2023 the product added a natural-language query layer on top of the company-level analytics: a plain-language question was translated into SQL by GPT-4, a chart was rendered, and the generated SQL stayed visible and editable. Founder statements specify GPT-4; Amplitude's Q2 2025 earnings call refers to LLMs generally and names no model. In the author's framing, removing SQL as an entry barrier helped both acquisition and retention, since non-technical users could ask their own questions. A usage-based cost exposure is noted in the source: with metered billing, an intensive user can consume inference spend faster than the price recovers. The sources do not state that June actually billed by usage; this is an analytical risk attached to the product category, not a verified June pricing term.

## 5. Human Capital

- Two founders, both out of Intercom, with a product and an engineering profile respectively.
- Peak headcount reported in a band of 8–14; LinkedIn shows 2–10, Crustdata 14, and the shutdown letter thanks six past-and-present staff plus the two founders.
- The founder was described as the largest acquisition channel: sustained writing, podcast appearances and developer-community presence, plus a self-authored "Position-Market Fit" method used as a podcast interview title.
- No verified headcount-to-revenue metric exists. The "one AI replaces expensive humans" comparison in the source sets cents-per-query inference against a five-figure analyst salary; this is an authorial comparison, not a disclosed June cost line.

## 6. Unit Economics

> **June did not disclose ARR, gross margin, customer count, invoice values or acquisition price. There is no audited financial series to discuss.**

- The only financing figure is roughly $2m of seed capital, founder-stated and unaudited; Dealroom's $1.9m plus $125k is a third-party decomposition of the same round.
- The economic story is one of substitution: inference priced in cents replaces analyst time priced in annual salary. No June-specific inference cost, gross margin or customer acquisition cost is disclosed.
- The founders give two conflicting profitability statements: "close to profitable (not every month, but close)" and "gone from zero to profitable" in the shutdown letter. Both are unaudited and should not be merged into one clean statement of profitability.
- Revenue quality cannot be assessed: the source notes both an undisclosed revenue figure and an unconfirmed LeadIQ estimate, and the acquirer disclosed no consideration.

**Verification needed:** actual billing model and price points; ARR at shutdown; gross margin after model inference; customer count and churn; which model was in production at which date; acquisition consideration.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **June** | Company-level analytics, no SQL, founder-led community | Narrow product shape; small team |
| **Amplitude** | Full-stack product analytics | Acquirer; publicly acknowledged June's influence on its own "Made Easy" direction |
| **Mixpanel, PostHog** | Full-stack suites: event streams, reverse ETL, experiments, surveys | Breadth a small team cannot match |
| **In-house analysts and data teams** | SQL and BI tooling | The capability June's no-SQL layer substituted for |

Amplitude's public comments described June as the first team to connect a large language model to product analytics and named a distinctive product, a brand and an active community as what it valued. The acquirer also stated that its own Made Easy direction drew partly on June. Both are acquirer statements made in a public forum, not independent validations of product quality.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Full-stack incumbents | Amplitude, Mixpanel and PostHog cover event streams, reverse ETL, experiments and surveys; an 8–14 person team cannot replicate the surface | High (analytical) |
| Enterprise depth | Founder acknowledged that larger customers require deeper integration and scale, exactly the small team's constraint | High (company statement plus analytical) |
| Inference margin | Metered usage can erode gross margin if pricing does not cover intensive users | Medium (analytical; June's billing not disclosed) |
| Feature commoditisation | Natural-language-to-SQL is described in the source as easy to copy | Medium-High (analytical) |
| Financial opacity | Revenue, profitability and acquisition price all founder-reported or undisclosed | Disclosure gap |

## 9. Strategic Insights

1. Choosing a unit of analysis is a strategy. June restricted itself to the company as the object of measurement and excluded individual-user analytics. That narrowed the product and made it opinionated in a way general-purpose suites could not be.
2. The AI removed a skill barrier. Value came from letting non-technical people ask their own questions. The generated SQL stayed visible and editable, which kept a human in the loop without requiring SQL fluency.
3. Distribution was human and accumulated. Community presence and more than 1,000 hands-on onboardings are cited in the source as the sticky layer; neither appears in a code repository, and the acquirer's own words singled out brand and community.
4. The exit was a scale decision. The source frames the acqui-hire as selling craft to a party that had scale. The acquirer did not buy a standalone product line and did not disclose a price.

## Post-Launch Developments

> Checked on 2026-11-30 against the shutdown announcement and Amplitude's Q2 2025 earnings commentary.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Product | Company-level product analytics, no SQL | June AI added 2023; service discontinued 2025-08-08 | Product Hunt launch; company shutdown letter |
| Ownership | Independent, YC W21, Point Nine-led seed | Founding team joined Amplitude; service shut down | Company announcement, 2025-07-08; Amplitude Q2 call |
| Financials | Approximate $2m seed, founder-stated | Revenue and acquisition consideration still undisclosed | Dealroom; company announcement |

## What Would Change My Assessment?

- A disclosed acquisition price would put a market value on the acqui-hire and test the "brand and community" thesis.
- Audited ARR and gross margin would make the inference-substitution economics testable.
- Evidence that text-to-SQL was the actual retention driver, rather than company-level reporting and onboarding, would shift the causal story toward the AI.
- A primary source for the G2 4.9 and "Twilio Segment fastest-growing app" claims would upgrade them from unconfirmed to verified.
- A reconciliation of the GPT-4 versus LLMs descriptions would settle what model was in production at acquisition.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | Shutdown announcement dated 2025-07-08 and service cease dated 2025-08-08; team joining Amplitude; YC W21 batch; acquirer's Q2 2025 characterisation — reported by the company and the acquirer |
| **Company claims** | Approximately $2m seed; "close to profitable" and "gone from zero to profitable"; more than 1,000 startups onboarded; GPT-4 text-to-SQL; the twenty-company-profiles-per-day observation; Amplitude's influence claim |
| **Analytical hypotheses** | Narrow unit of analysis as strategy; community as the real moat; text-to-SQL as commodity; acqui-hire as a scale decision; inference-margin risk |

**Source conflicts:** several, preserved rather than reconciled. (1) Funding total: founder-stated approximately $2m versus Dealroom's $1.9m seed plus $125k YC plus undisclosed s16vc; a separate "$25m / 2016 Series A" record belongs to a different company named June and is excluded. (2) Peak team size: LinkedIn 2–10, Crustdata 14, shutdown letter roughly 8; the case uses the 8–14 band. (3) Profitability: "close to profitable" versus "from zero to profitable", both founder-sourced. (4) Model: founder says GPT-4, Amplitude says LLMs. (5) June AI launch: approximately 2023 per the acquirer's "two years ago", with no confirmed month. (6) G2 4.9 and "2022 Twilio Segment fastest-growing app": no primary source obtained, unconfirmed. (7) Acquisition price: undisclosed. (8) Revenue: undisclosed; LeadIQ $1m–$10m is an unconfirmed third-party estimate and is not adopted. (9) Founding year: 2021 per YC W21, with some sources saying 2020; YC W21 is used.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| JU001 | Founders Enzo Avigo and Ferruccio Balestreri, both formerly at Intercom | Verified as reported | Unconfirmed |  | S01, S05 | 2025-07-08 |
| JU002 | Origin: Avigo could not write SQL and waited on the data team | Company claim | Supported |  | S01 | 2025-07-08 |
| JU003 | Founded 2021; Y Combinator W21 | Verified as reported | Unconfirmed |  | S04, S06 | accessed 2026-11-30 |
| JU004 | Approximately $2m seed led by Point Nine | Company claim | Supported | Company claim, unaudited | S05 | accessed 2026-11-30 |
| JU005 | Dealroom records $1.9m seed plus $125k YC and undisclosed s16vc | Verified as reported | Unconfirmed |  | S04 | accessed 2026-11-30 |
| JU006 | Company-level analytics: adoption and renewal reported per account, not per user | Company claim | Supported |  | S05 | accessed 2026-11-30 |
| JU007 | June AI, launched approximately 2023, translates natural language to GPT-4 SQL with a visible, editable query | Company claim | Supported |  | S03 | 2023 |
| JU008 | Amplitude referred to LLMs generally, not GPT-4, in Q2 2025 | Verified as reported | Unconfirmed |  | S02 | 2025-07 |
| JU009 | Amplitude named June as the first team to connect an LLM to product analytics | Verified as reported | Unconfirmed | Verified as acquirer statement | S02 | 2025-07 |
| JU010 | Shutdown announced 2025-07-08, service ceased 2025-08-08, team joined Amplitude | Verified | Supported |  | S01, S02 | 2025-07-08 |
| JU011 | Acqui-hire of people rather than product; consideration undisclosed | Verified as reported | Unconfirmed |  | S01, S02 | 2025-07-08 |
| JU012 | More than 1,000 startups onboarded by the team over five years | Company claim | Supported |  | S01 | 2025-07-08 |
| JU013 | Conflicting profitability statements: "close to profitable" and "from zero to profitable" | Company claim | Conflict | Company claim, conflicting | S01, S05 | 2025-07-08 |
| JU014 | Team size conflict: 2–10 on LinkedIn, 14 in Crustdata, about 8 in the shutdown letter | Verified as reported | Conflict; Unconfirmed | Verified as conflicting reports | S01, S05, S06 | 2025-07-08 / accessed 2026-11-30 |
| JU015 | Revenue undisclosed; LeadIQ estimate of $1m–$10m unconfirmed and not adopted | Verified as reported | Evidence gap; Unconfirmed | Verified as disclosure gap | S05, S07 | accessed 2026-11-30 |
| JU016 | G2 4.9 and "Twilio Segment fastest-growing app" lack primary sources | Verified as reported | Evidence gap; Unconfirmed | Verified as disclosure gap | S07 | 2026-11-30 |
| JU017 | Narrow company-level unit of analysis and community distribution, not text-to-SQL, were the durable assets | Hypothesis | Supported |  | Derived | 2026-11-30 |
| JU018 | Amplitude stated its Made Easy direction drew partly on June | Verified as reported | Unconfirmed | Verified as acquirer statement | S02 | 2025-07 |

### Sources

- **S01** — June, "A new chapter" (shutdown and team-transition announcement) — https://www.june.so/blog/a-new-chapter — published 2025-07-08 — primary company source — supports JU001, JU002, JU010, JU011, JU012, JU013, JU014
- **S02** — Amplitude, Q2 2025 earnings call and investor relations material — https://investors.amplitude.com/ — 2025-07 — acquirer statement in a public forum — supports JU008, JU009, JU010, JU011, JU018
- **S03** — Product Hunt, June AI launch listing — https://www.producthunt.com/products/june-ai-2 — 2023 — primary product-launch source — supports JU007
- **S04** — Dealroom, June (june.so) company profile — https://app.dealroom.co/companies/june_so — accessed 2026-11-30 — third-party database — supports JU003, JU005
- **S05** — Crustdata, June company profile — https://profiles.crustdata.com/company/june-815108 — accessed 2026-11-30 — third-party database — supports JU001, JU004, JU006, JU013, JU014, JU015
- **S06** — LinkedIn, June.so company page — https://www.linkedin.com/company/juneso — accessed 2026-11-30 — company-authored professional profile — supports JU003, JU014
- **S07** — Author's internal Chinese research notes (2026-11-30), including the multi-source reconciliation of funding, headcount, profitability, model naming and unconfirmed awards (not publicly distributed; retained for provenance) — provenance only — supports JU015, JU016

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
