---
title: "Naive — An Agent Control Layer Between Models and Business Systems"
description: "What does it mean to sell the control layer between coding agents and business systems?"
---

# Naive — Packaging Company Formation as an Agent API

## Case Metadata

| Field | Value |
|---|---|
| Category | AI company-formation infrastructure · Agent control layer · Venture-backed |
| Company Status | Active |
| Verification Status | Needs Re-verification |
| Case Created | 2026-08-13 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-08-06 (figures drawn from the author's source note; no primary URLs retained; 2026-11-30 is the Casebook conversion date, not a source check) |
| Research Question | Why did a ten-person YC company with a $28.5M Series A sell an API that runs companies instead of a model? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes (2026-08-13). The note records cross-checking at 2026-08-06 but retains no source URLs; source traceability is weak. |

## Quick Reference

- **Company:** Naive (styled Naïve), Palo Alto, remote-first, about 10 employees
- **Industry:** AI infrastructure for company formation and operations
- **Business Model:** API subscriptions plus usage billing — `usage-based-platform`
- **AI Position:** `connection-layer` — a control layer between coding agents and business systems
- **Economic Value Capture Mechanism:** `application-delivery` — model capability is delivered as an API that registers, funds and operates a company (see TAXONOMY §7)
- **Key Finding:** The company sits between coding agents and real business systems, and charges for the work of setting up and running a company while cutting the customer's inference bill.
- **Evidence Limitation:** No source URLs survive in the author's note. Funding, developer count and revenue growth are company statements relayed through summaries. An earlier "2.8 yi" figure was rejected as a conversion error.
- **Last Source Check:** 2026-08-06
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/naive.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Naive / Naïve, Palo Alto, remote-first, about 10 people | Reported in internal note; not independently retrievable |
| Founders | Sean Dorje (CEO) and Dennis Zax (CTO), both 20, UC Berkeley dropouts, coding together since age 14 | Reported in internal note; not independently retrievable |
| Prior ventures | ezML, a low-code computer-vision platform with 10K+ users in high school; Relixir, an AI-GEO platform serving 20+ teams; then Naive | Reported in internal note; not independently retrievable |
| Incubation | YC Spring 2025, listed under predecessor Relixir in the YC directory; YC followed on in the Series A | Company claim in internal note; not independently retrievable |
| Funding | $28.5M Series A led by Nexus Venture Partners; about $32M cumulative (about RMB 230M) | Company claim in internal note; not independently retrievable |
| Traction | 30K+ developers; revenue up 10x in six months; annualized revenue described at the tens-of-millions-of-dollars level | Company claim in internal note; not independently retrievable |
| Rejected figure | The draft headline's "2.8 yi" (280 million) was corrected to $28.5M, about RMB 200M | Note-internal correction; the correction itself is verifiable in the note |

## 2. Problem & Market

Starting a company in the United States means registering an LLC, opening a Stripe account, buying a business email, provisioning a cloud server, getting a phone number and installing accounting software. The source note describes a month of administrative work before any product work begins. Developers already using AI to write code had no matching tool for operating the company.

The note gives three observed uses: faceless accounts on overseas short-video platforms, an unattended car-rental operation, and AI automation agencies that run other small companies for a fee. The product is aimed at developers already using AI coding tools. One founder description calls the shift "vibe coding" to "vibe operating": a user tells Claude Code, Cursor or Codex "I want to start a company to sell this," and the API provisions the business systems.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | An API for company formation and operations, with subscription and usage billing (`usage-based-platform`, pricing `usage-based`) |
| Revenue | API subscription and metering, described as automating the work of on-site integration engineers billed by the day (company statement) |
| Cost lever | Model routing sends each task to the cheapest adequate model; a memory system caches business context; a serverless runtime bills only while an agent works |
| Governance | Spending caps, capability limits and human sign-off on sensitive actions, including preset limits on virtual cards |
| Customer | Developers using AI coding tools, plus the small businesses they register; `individual` and `smb` |
| Deliverable | `outcome`: a registered and operating company, exposed through a software API |
| Human role | The user completes KYC identity verification and pays the fees |

The economics in the note rest on replacing integration-engineer day rates with API calls. The company also sells savings on inference: routing, caching and serverless execution lower the customer's model bill, which the note treats as a retention mechanism.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Formation API | US LLC registration, Stripe, business email, phone number, database, cloud server and QuickBooks | Company claim in internal note; not independently retrievable |
| Coding-agent interface | Callable from Claude Code, Cursor or Codex with a plain-language instruction | Company claim in internal note; not independently retrievable |
| Model routing | Sends each task to the cheapest adequate model | Company claim in internal note; not independently retrievable |
| Memory system | Caches business context so long context is not sent repeatedly | Company claim in internal note; not independently retrievable |
| Serverless runtime | Agents incur cost only while doing work | Company claim in internal note; not independently retrievable |
| Governance layer | Spending caps, capability limits, human approval for sensitive actions, preset virtual-card limits | Company claim in internal note; not independently retrievable |
| Phone-app operation | Controls mobile apps through a phone simulator | Company claim in internal note; not independently retrievable |
| Integration ecosystem | 100+ third-party tools and 300+ model routes | Company claim in internal note; not independently retrievable |
| Human checkpoint | KYC identity verification and fee payment remain with the user | Company claim in internal note; not independently retrievable |

The architecture places the API between coding agents and business systems, which is `connection-layer` in this casebook's taxonomy. Agents execute registration, payment setup and app operations while the human completes KYC and pays, a `graded-autonomy` split.

## 5. Human Capital

- Sean Dorje and Dennis Zax are both 20 and dropped out of UC Berkeley. They have written code together since age 14.
- Dennis built ezML in high school and reported 10K+ users. The pair then built Relixir, serving 20+ teams, before starting Naive.
- The team is about 10 people, remote-first, based in Palo Alto.
- The investor group includes GTM operators from Apollo.io, HubSpot and Codecademy, alongside Nexus Venture Partners, YC, Zetta and Liquid 2.
- No efficiency metric is published beyond the company-reported ratio of 10 people to 30K+ developers.

## 6. Unit Economics

> **No audited financials appear in the sources. Figures below are company statements relayed through the author's note.**

- Series A: $28.5M. Cumulative funding: about $32M, about RMB 230M.
- Revenue: up 10x in six months; annualized revenue described at the tens-of-millions-of-dollars level (company claim).
- Pricing: subscription plus usage metering.
- Cost comparison: the API replaces integration-engineer day rates, leaving the margin with the company (author's analysis).
- Inference savings: routing, caching and serverless billing reduce customer spend; the company presents this as a reason to keep using the product.
- Scale: ten people serve 30K+ developers (company claim).

**Verification needed:** actual ARR, gross margin, churn, the split between subscription and usage revenue, and the labor cost behind KYC review.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| Naive | API control layer for company operations | 10 people, 30K developers claimed |
| Coding agents such as Claude Code, Cursor and Codex | Write code and call tools | The front end that invokes Naive |
| Model providers | Sell tokens | Cost center that Naive routes across 300+ models |
| Vertical SaaS for registration, payroll and accounting | Single-function tools | Components that Naive aggregates |
| In-house builds by large enterprises | Own integration teams | Ceiling named in the source note |

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Source traceability | No URLs in the author's note; all figures relayed through summaries | High (disclosure gap) |
| Inference cost | Long-run cost bottleneck named in the note | Medium (analytical) |
| KYC | Identity verification still needs a human | Medium (analytical) |
| Enterprise insourcing | Large customers may build the layer themselves | Medium (analytical) |
| Early-stage revenue | 10x growth and the annualized figure are company statements | Disclosure gap |
| Rejected funding figure | The earlier "2.8 yi" conversion error is retained for provenance | Research note |

## 9. Strategic Insights

1. The company sells the layer between agents and business systems, where registration, payments and compliance work remains difficult to automate away.
2. Governance features such as preset card limits and human sign-off address the trust problem of letting an agent spend money.
3. Routing, caching and serverless billing are presented as the retention mechanism: a customer who spends less on inference has a reason to keep the API.
4. The ceiling named in the note is inference cost, KYC labor and enterprise insourcing. The note locates the opportunity in infrastructure that lowers the cost of running agents.

## Post-Launch Developments

> **Checked:** 2026-11-30 against the author's source note. No new public sources were located.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Product | API for company formation and operations | Same product; 100+ tools and 300+ model routes claimed | Author's source note |
| Funding | $28.5M Series A, about $32M cumulative | No later round in the note | Author's source note |
| Traction | 30K developers, 10x revenue in six months | No later figure in the note | Author's source note |

## What Would Change My Assessment?

- Primary links to the Series A announcement or the YC directory page would move funding from company claim to verified fact.
- A published ARR figure with a date would replace the "tens of millions" description.
- Disclosed churn or net revenue retention would test the inference-savings retention argument.
- A named enterprise customer building the layer in-house would confirm the insourcing risk.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | Only the existence and content of the author's internal note, including its correction of "2.8 yi" to $28.5M. No company fact in this case is independently verified from a retrievable public source |
| **Company claims** | $28.5M Series A, about $32M cumulative, 30K developers, 10x revenue in six months, 100+ tools, 300+ model routes |
| **Analytical hypotheses** | The control layer as the moat, inference savings as retention, enterprise insourcing as the ceiling |

**Source conflicts:** the source note rejects an earlier "2.8 yi" (280 million) headline figure as a conversion error and replaces it with $28.5M, about RMB 200M. Both the rejected and corrected figures are kept. The $28.5M round and the $32M cumulative total are reported as separate figures. The company appears as "Naive" in the file and "Naïve" in the source note; both spellings are retained. The YC directory lists the company under predecessor Relixir while the note treats Naive as the YC Spring 2025 company.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| NV001 | $28.5M Series A led by Nexus Venture Partners | Company claim | Supported | Company claim via note | S01, S03 | 2026-08-06 |
| NV002 | About $32M cumulative funding, about RMB 230M | Company claim | Supported | Company claim via note | S01 | 2026-08-06 |
| NV003 | Earlier "2.8 yi" (280 million) figure rejected as a conversion error and replaced by $28.5M | Unconfirmed claim | Unconfirmed | Note-internal correction; the correction itself is verifiable in the note | S01 | 2026-08-06 |
| NV004 | 30K+ developers | Company claim | Supported |  | S01 | 2026-08-06 |
| NV005 | Revenue up 10x in six months and annualized at the tens-of-millions level | Company claim | Supported |  | S01 | 2026-08-06 |
| NV006 | YC Spring 2025, directory under Relixir, YC follow-on in the Series A | Company claim | Supported | Company claim via note | S01, S02 | 2026-08-06 |
| NV007 | Founders Sean Dorje (CEO) and Dennis Zax (CTO), 20, UC Berkeley dropouts, coding since 14 | Unconfirmed claim | Unconfirmed | Reported in internal note; not independently retrievable | S01 | 2026-08-06 |
| NV008 | Prior ventures ezML with 10K+ users and Relixir with 20+ teams | Unconfirmed claim | Unconfirmed | Reported in internal note; not independently retrievable | S01 | 2026-08-06 |
| NV009 | Palo Alto, remote-first, about 10 employees | Unconfirmed claim | Unconfirmed | Reported in internal note; not independently retrievable | S01 | 2026-08-06 |
| NV010 | Angels Tim Zheng, JD Sherman, Gokul Rajaram and Zachary Sims, with Zetta and Liquid 2 | Company claim | Supported |  | S01, S04 | 2026-08-06 |
| NV011 | API registers LLC, Stripe, email, phone, database, cloud and QuickBooks, callable from coding agents | Company claim | Supported |  | S01, S05 | 2026-08-06 |
| NV012 | Human KYC and fee payment remain with the user | Company claim | Supported |  | S01 | 2026-08-06 |
| NV013 | Model routing, memory caching and serverless runtime to cut inference cost | Company claim | Supported |  | S01 | 2026-08-06 |
| NV014 | Governance with spending caps, capability limits, human sign-off and preset virtual-card limits | Company claim | Supported |  | S01 | 2026-08-06 |
| NV015 | 100+ third-party tools and 300+ model routes | Company claim | Supported |  | S01 | 2026-08-06 |
| NV016 | Observed uses: faceless video accounts, unattended car rental and AI automation agencies | Company claim | Supported |  | S01 | 2026-08-06 |
| NV017 | Ceiling of inference cost, KYC labor and enterprise insourcing | Hypothesis | Supported |  | Derived | 2026-08-13 |
| NV018 | Control layer between agents and business systems as the moat | Hypothesis | Supported |  | Derived | 2026-08-13 |
| NV019 | Inference savings as a retention mechanism | Hypothesis | Supported |  | Derived | 2026-08-13 |
| NV020 | No source URLs retained in the author's note | Unconfirmed claim | Supported | Provenance record, not a business fact (reclassified v2.4.8) | S01, S02 | 2026-08-13 |

### Sources

- **S01** — Author's internal research note "Xiaohongshu note 09, Naive" (2026-08-13), with a top-line data note dated 2026-08-06 stating official and multi-source cross-checking — provenance only (not publicly distributed)
- **S02** — YC Spring 2025 directory entry under Relixir — public source (checked via source summary in internal notes; URL not retained) — supports NV006, NV020
- **S03** — Nexus Venture Partners Series A announcement, as summarized in the author's note — public source (checked via source summary in internal notes; URL not retained) — supports NV001
- **S04** — Reports of Zetta, Liquid 2 and the angel list, as summarized in the author's note — public source (checked via source summary in internal notes; URL not retained) — supports NV010
- **S05** — Company product description and API documentation, as summarized in the author's note — public source (checked via source summary in internal notes; URL not retained) — supports NV011

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
