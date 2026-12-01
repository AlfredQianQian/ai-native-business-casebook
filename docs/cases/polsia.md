---
title: "Polsia — Cross-border legal workflow as a subscription"
description: "How does a cross-border legal workflow become a repeatable subscription?"
---

# Polsia — Nine Agents, Zero Employees, and Three Different Revenue Measures

## Case Metadata

| Field | Value |
|---|---|
| Category | Autonomous company operation · Multi-agent orchestration · One-person-company narrative |
| Company Status | Active |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-04 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (revenue figures founder-reported or media-cited and unaudited; ARR, run rate and calendar-year revenue are mixed on three bases) |
| Research Question | What does a company actually sell when it sells "an AI that runs your company", and what does a zero-employee structure hide? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-10-04). Non-public notes are labelled below. Ben Broca and Polsia are one case: the notes record them as the same founder, not two entities. |

## Quick Reference

- **Company:** Polsia (founder Ben Broca, also Ben Cera; full name Victor-Benjamin Broca)
- **Industry:** Autonomous operating system for one-person companies
- **Business Model:** `subscription` ($49/month) plus a reported 20% take of customer revenue; no audited split between the two
- **AI Position:** `end-to-end` — AI covers research, code, advertising, support and collections, with a nightly plan and a morning report
- **Economic Value Capture Mechanism:** `workflow-completion` — value comes from chaining commodity capabilities into a complete paid workflow, not from a proprietary model (see TAXONOMY §7)
- **Key Finding:** The soft assets are cross-company memory and the founder's own dogfooding narrative. Unit economics only improved after the model-sourcing decision changed, and revenue is reported on three incompatible bases.
- **Evidence Limitation:** ARR, run rate and calendar-year revenue are mixed and unaudited; Trustpilot is 2.1/5; bus factor is 1; an ARR dip is on record. No financial figure is audited.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/polsia.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Polsia — autonomous operating system for one-person companies; San Francisco | Verified as reported |
| Founder | Ben Broca, also Ben Cera, full name Victor-Benjamin Broca, 40; formerly global business lead at CloudKitchens, co-founder of Hutch ($10M from Zillow), rates trader on Wall Street; engineering at École Centrale Paris and financial engineering at Columbia | Verified as reported |
| Identity note | "Ben Broca" and "Polsia" are one case. The internal notes state that the seed-pool entries for Ben Broca and Polsia are the same subject (Ben Broca = Ben Cera) | Verified (internal deduplication record) |
| Founded | Late 2025; the name is "AI slop" spelled backwards | Company claim |
| Team | One founder, zero full-time employees | Company claim |
| Funding | $30M led by Sound Ventures, 2026-05, at a reported $250M valuation; the earlier deck sought $10M | Verified as reported; target conflict retained |
| Customer claims | 7,600+ companies (2026-05); 8,509 active companies (2026-06); 10,000 paying customers (WSJ, 2026-07) | Mixed third-party and company claims |

## 2. Problem & Market

The founder goes by Ben Broca and Ben Cera; both names refer to Victor-Benjamin Broca, the same person. His earlier small AI products did not gain traction, so he pivoted from email-writing tools to a system that runs the whole company. The product takes a business idea (or a "surprise me" option), then provisions servers, connects Stripe, opens a GitHub repository, writes a landing page, runs Meta ads, answers support and chases revenue. Each morning it sends a report of what it did overnight and what it plans next. Nine specialised agents are coordinated by an "AI CEO" that assigns work each night.

Customer numbers are reported on three dates: 7,600+ companies in 2026-05, 8,509 active companies in 2026-06 and 10,000 paying customers in a 2026-07 WSJ report. These are company or media claims, unaudited; no single count supersedes the others. The case is framed around cost structure and trust, where earlier single-founder ARR cases centred on individual revenue.

## 3. Business Model

| Element | Detail | Status |
|---|---|---|
| What is sold | Access to the autonomous agent system | Company claim |
| Pricing | $49/month subscription plus a 20% take of customer revenue | Company claim |
| Delivery | Fully digital; agents provision infrastructure and run operations inside the customer's stack | Company claim |
| Reported metrics | 0 → $1M ARR in about 30 days (founder); $4.5M run rate (2026-03); close to $10M annualised with 7,600+ companies (2026-05); 10,000 paying customers and $10M 2026 revenue guidance (WSJ, 2026-07); early deck: 8 weeks, $228K ARR, 477 companies | Mixed claims, unaudited, non-comparable |
| Dogfooding | Polsia runs Polsia — including the financing data room, investor briefings and diligence, according to the founder | Company claim |
| Measurement note | "ARR", "run rate" and "calendar-year revenue" are three different bases and do not form a comparable growth series | Verification note |

The unit of sale is a functioning operating loop, not software alone and not a licensed professional's judgement. The 20% take makes revenue partly a function of customer revenue, but the share of revenue coming from subscription versus take is not disclosed.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Agent structure | Nine specialised agents coordinated by an "AI CEO" that assigns nightly work | Company claim |
| Execution loop | Research → code → ads → support → collections; nightly planning, daytime execution, next-day report | Company claim |
| Reasoning and tools | Claude for reasoning; MCP for external tools; stack includes Stripe, Render, Anthropic/OpenAI, Meta, GitHub and AWS | Company claim |
| Model sourcing | Originally Anthropic Opus/Sonnet; switched in 2026-06 to rented GPUs running open models (MiniMax, GLM) | Company claim |
| Human role | Humans approve high-risk actions only — large ad spend and the final code merge; the founder answered tickets on X at bug peaks | Company claim / verified as reported |
| Cross-company memory | Anonymised learnings pooled into a shared knowledge base across 7,600+ companies | Company claim; the data-flywheel reading is an analytical hypothesis |

Nine agents, Claude reasoning and MCP tool access can be approximated with LangGraph or CrewAI, so the technology offers little that is proprietary. The claimed assets are accumulated cross-company memory and the founder's narrative, both of which depend on continued scale and trust.

## 5. Human Capital

- One founder, zero employees; bus factor is 1.
- The founder's prior operating experience — CloudKitchens P&L ownership, Hutch, Wall Street trading — is the source of the credibility narrative.
- At bug peaks the founder personally answered support tickets on X.
- Founder statement: "Compromise only yields mediocre results, so I don't hire."
- No headcount-efficiency metric can be calculated without audited cost data; the comparison to a US engineer earning $4,000+ per month is an author's benchmark, not a company cost line.

## 6. Unit Economics

> **No audited revenue, gross margin or cost data is disclosed. ARR, run rate and calendar-year revenue are mixed throughout.**

- Compute side: 2026-03, with 5,000 users, the AI bill reached $500K; 2026-04 it approached $1.2M/month. The "one person replaces a team" scissors is described as opening in the wrong direction at scale.
- 2026-06: the model was switched from Anthropic Opus/Sonnet to rented GPUs running MiniMax and GLM; the monthly bill is claimed to have fallen to about $100K.
- Revenue side: $1M ARR in about 30 days (founder); $4.5M run rate (2026-03, media citing founder); close to $10M annualised with 7,600+ companies (2026-05); $10M 2026 revenue guidance and 10,000 paying customers (WSJ, 2026-07); early deck at 8 weeks with $228K ARR and 477 companies.
- A 2026-06 dip from $10.75M ARR to $10.42M ARR is recorded and not smoothed over.
- Pricing is $49/month plus a 20% take, with no disclosed split between the two streams.
- The author's $4,000+/month US engineer comparison and the claim that the cost curve favours agents over headcount are analytical framing, not a disclosed cost line.

**Verification needed:** audited revenue by measurement basis; gross margin after inference; take-rate revenue share; deployment-success rate; support load and resolution; definition of "active company".

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Polsia** | Chains commodity agents into an operating company | No proprietary model |
| LangGraph / CrewAI | Agent frameworks available to anyone | Technical replication is cheap |
| Model and compute providers | Supply reasoning and GPUs | The cost curve is the lever, not a moat |
| Traditional hiring | Human labour | The cost benchmark being displaced |
| Default platform capabilities | A large platform bundles "run a company" | Would dilute the first-mover narrative (analytical) |

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Trust | Trustpilot 2.1/5 with about 70% one-star reviews; complaints about completed tasks producing unusable output, failed deployments and missing support | High (third-party rating) |
| Bus factor = 1 | Zero employees; founder handles tickets at peak | High |
| Revenue-measure ambiguity | ARR, run rate and calendar-year revenue mixed, all unaudited | High (disclosure gap) |
| Compute cost reversal | AI bill rose to about $1.2M/month before the model switch | Realised, then mitigated (company claim) |
| ARR dip | $10.75M → $10.42M in 2026-06 | Reported |
| Domain limits | Poor fit for physical or regulated work — construction, catering, care, medical, legal and credit | Analytical |
| Workflow fragility | "Task completed but output unusable" is the recurring complaint in reviews | High |

## 9. Strategic Insights

1. The product completes a workflow by chaining commodity capabilities into a paid whole. The complexity sits in the loop; no proprietary model is claimed.
2. Scale first pushed costs the wrong way. The AI bill reached $500K in 2026-03 with 5,000 users and approached $1.2M/month in 2026-04. It fell to about $100K/month after the 2026-06 switch from Anthropic Opus/Sonnet to rented GPUs running MiniMax and GLM (company claim).
3. Cross-company memory and the founder's dogfooding narrative are soft assets. Both depend on continued scale and trust; neither has a disclosed barrier to replication.
4. ARR, run rate and calendar-year revenue describe different bases. The record includes $1M ARR in about 30 days, a $4.5M run rate (2026-03), close to $10M annualised (2026-05), $10M 2026 guidance (2026-07) and a 2026-06 dip from $10.75M ARR to $10.42M ARR. They do not form one growth series.
5. A zero-employee structure leaves accountability with the customer and the founder. Trustpilot sits at 2.1/5, with about 70% one-star reviews and complaints about unusable output and failed deployments.

## Post-Launch Developments

> **Checked:** 2026-11-30 against the author's consolidated data-caliber table and the named source outlets.

| Area | At launch | Current public positioning | Evidence |
|---|---|---|---|
| Product | Agent system that runs a company | Nine agents plus an AI CEO; cross-company memory; 7,600 to 10,000 companies claimed | Company / media |
| Model sourcing | Anthropic Opus/Sonnet | Rented GPUs running MiniMax and GLM open models from 2026-06 | China News, 2026-08-17 |
| Revenue framing | 0 → $1M ARR in about 30 days | $4.5M run rate (2026-03); close to $10M annualised (2026-05); $10M 2026 guidance (2026-07) | Mixed, unaudited |
| Funding | Earlier deck sought $10M | $30M led by Sound Ventures at a reported $250M valuation, 2026-05 | Multiple sources; target conflict retained |

## What Would Change My Assessment?

- Audited revenue on a single stated basis would replace the three-measure record.
- Disclosed gross margin after inference and the subscription/take split would test the cost-scissors claim.
- Public deployment-success data would turn the Trustpilot complaints into a measured rate.
- Evidence of a proprietary model or defensible dataset would change the `workflow-completion` classification.
- A second employee or an operating team would change the bus-factor assessment in either direction.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | The founder's identity and dual naming (internal deduplication record), the funding round and valuation as reported across outlets, the 2026-06 ARR dip, the Trustpilot rating, the $10M deck target versus the $30M round, and the existence of the cited source URLs |
| **Company claims** | All ARR, run-rate and revenue figures, the 30-day $1M claim, the 7,600+ / 8,509 / 10,000 counts, the AI-bill figures, the $49 plus 20% pricing, cross-company memory, nine agents, the dogfooded financing round and "I don't hire" |
| **Analytical hypotheses** | Workflow completion as the value mechanism; soft moat; domain limits; risk shifted rather than removed; LangGraph/CrewAI replicability |

**Source conflicts and rejected claims (retained, not reconciled):**

- **Revenue bases** — ARR, run rate and calendar-year revenue are three different measures; no single figure is adopted as the growth series.
- **Customer count** — 7,600+ companies (2026-05), 8,509 active companies (2026-06, Tycoon.us) and 10,000 paying customers (2026-07, WSJ via RuntimeWire). All are kept.
- **AI cost** — $500K (2026-03), about $1.2M/month (2026-04) and about $100K/month after the 2026-06 switch. Different sources, different months.
- **Funding** — early deck sought $10M; the completed round was $30M at a $250M valuation. The target is not restated as the actual.
- **Founder identity** — Ben Broca / Ben Cera / Victor-Benjamin Broca are the same person; one case, not two.
- **Trust and ARR dip** — Trustpilot 2.1/5 and the $10.75M → $10.42M fall are retained as reported, not averaged away.
- **Early-deck figures** — 8 weeks, $228K ARR and 477 companies are an earlier, smaller snapshot, kept alongside later figures rather than reconciled.
- **Media citations** — the notes name Fortune, WSJ via RuntimeWire, Xinhua, China News, ABAB News, Tycoon.us and others, but no audited financial statements are provided.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| PS001 | Ben Broca = Ben Cera = Victor-Benjamin Broca, 40; one case, not two | Verified | Supported | Verified (internal deduplication record) | S01, S11, S13 | 2026-10-04 |
| PS002 | Prior roles: CloudKitchens, Hutch with $10M from Zillow, Wall Street rates trading; École Centrale Paris and Columbia | Verified as reported | Unconfirmed |  | S03, S13 | 2026-07-29 |
| PS003 | Polsia founded late 2025; name is "AI slop" spelled backwards; one founder, zero employees | Company claim | Supported |  | S01 | 2026-10-04 |
| PS004 | Nine agents plus an "AI CEO" with nightly planning and a morning report | Company claim | Supported |  | S01, S02 | 2026-10-04 |
| PS005 | Execution loop: research → code → ads → support → collections | Company claim | Supported |  | S01 | 2026-10-04 |
| PS006 | Stack: Claude, MCP, Stripe, Render, Anthropic/OpenAI, Meta, GitHub and AWS | Company claim | Supported |  | S01 | 2026-10-04 |
| PS007 | 0 → $1M ARR in about 30 days | Company claim | Supported | Company claim, unaudited | S01, S02, S04 | 2025-12 to 2026-01 |
| PS008 | $4.5M run rate claimed 2026-03 | Company claim | Supported | Company claim via media | S05 | 2026-03-26 |
| PS009 | Close to $10M annualised with 7,600+ companies (2026-05) | Company claim | Supported | Company claim via media | S04, S06 | 2026-05 |
| PS010 | 10,000 paying customers and $10M 2026 revenue guidance (WSJ) | Third-party estimate | Unconfirmed | Media-cited company claim | S03 | 2026-07-29 |
| PS011 | Early deck: 8 weeks, $228K ARR, 477 companies; sought $10M | Company claim | Supported | Company claim (pitch deck) | S07 | not recorded |
| PS012 | $30M round led by Sound Ventures at a reported $250M valuation, 2026-05 | Verified as reported | Unconfirmed |  | S04, S06, S10, S12 | 2026-05 |
| PS013 | AI bill $500K (2026-03) → about $1.2M/month (2026-04) → about $100K/month after the 2026-06 open-model switch | Company claim | Supported | Company/media claim | S09, S03 | 2026-03 to 2026-08 |
| PS014 | Trustpilot 2.1/5, about 70% one-star; complaints about unusable output and failed deployment | Third-party estimate | Unconfirmed | Third-party rating | S06 | 2026-10-04 |
| PS015 | ARR dip in 2026-06 from $10.75M to $10.42M | Third-party estimate | Unconfirmed | Third-party report | S08 | 2026-06 |
| PS016 | 8,509 active companies (2026-06) | Third-party estimate | Unconfirmed | Third-party report | S08 | 2026-06 |
| PS017 | $49/month subscription plus a 20% take of customer revenue | Company claim | Supported |  | S01 | 2026-10-04 |
| PS018 | Founder: "Compromise only yields mediocre results, so I don't hire"; the financing data room was produced with Polsia | Company claim | Supported |  | S01, S02 | 2026-10-04 |
| PS019 | Workflow completion, not a proprietary model, is the value mechanism | Hypothesis | Supported |  | Derived | 2026-11-30 |
| PS020 | Zero-employee structure shifts accountability risk to customers and founder | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Author's internal Chinese research notes (`.tmp_ray/Polsia_2026-10-04.md`), including the full four-part analysis and the data-caliber table (not publicly distributed; retained for provenance) — provenance only — supports PS001, PS003–PS006, PS013, PS017, PS018
- **S02** — Author's internal Chinese research notes, trimmed companion copy of the Polsia notes (2026-10-04) (not publicly distributed; retained for provenance; not independent corroboration) — provenance only — supports PS004, PS007, PS018
- **S03** — RuntimeWire, "Polsia Ben Broca $10 million revenue zero employees", quoting WSJ — https://runtimewire.com/article/polsia-ben-broca-10-million-revenue-zero-employees — 2026-07-29 — third-party reporting citing founder figures — supports PS002, PS010, PS013
- **S04** — Context Studios, "How a solo founder hit $1M ARR in 30 days with AI agents" — https://www.contextstudios.ai/blog/polsia-how-a-solo-founder-hit-1m-arr-in-30-days-with-ai-agents — date not recorded — third-party case study — supports PS007, PS009, PS012
- **S05** — Fortune, "The one-person unicorn myth: the miracle future of startups, Polsia" — https://fortune.com/2026/03/26/the-one-person-unicorn-myth-miracle-future-of-startups-polsia/ — 2026-03-26 — third-party reporting — supports PS008
- **S06** — ABAB News — https://www.ababnews.com/news/c618c1b1-5174-4044-ac47-dc7831bc4a63 — date not recorded — third-party reporting — supports PS009, PS012, PS014
- **S07** — Polsia official pitch deck — https://polsia.com/deck — date not recorded — primary-source company claim — supports PS011
- **S08** — Tycoon.us, Polsia one-person-company page — https://tycoon.us/one-person-company/polsia — date not recorded — third-party tracking page — supports PS015, PS016
- **S09** — China News, computing-bill and open-model switch — https://www.chinanews.com.cn/cj/2026/08-17/10679048.shtml — 2026-08-17 — third-party reporting — supports PS013
- **S10** — Xinhua, "The one-person company in the United States in the AI era" — http://www.xhnet.com/globe/20260831/53802b9e3d3c4d21b26d9abba5887794/c.html — 2026-08-31 — third-party reporting — supports PS012
- **S11** — Baidu Baike, Polsia entry — https://baike.baidu.com/item/Polsia/68091069 — date not recorded — third-party encyclopaedia entry — supports PS001
- **S12** — Angels Round, Polsia profile — https://www.angelsround.com/p/polsia — date not recorded — third-party funding report — supports PS012
- **S13** — TeamDay, Ben Broca people page — https://www.teamday.ai/ai/people/ben-broca — date not recorded — third-party profile — supports PS001, PS002

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
