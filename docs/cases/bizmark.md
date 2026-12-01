---
title: "Bizmark — Two people running an AI manufacturing back office"
description: "Can a two-person team absorb the quoting and scheduling work of a factory?"
---

# Bizmark — Two People, Nine Roles, and an AI Clerk Inside the Factory

## Case Metadata

| Field | Value |
|---|---|
| Category | Manufacturing operations · AI agents for quoting, purchasing and scheduling · Two-person team |
| Company Status | Active (Y Combinator Summer 2026) |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-12 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (Y Combinator profile verified; revenue, workload and market-size figures founder-reported and unaudited) |
| Research Question | Can a two-person company sell AI-driven execution of factory back-office roles without asking the factory to replace its ERP? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-11-30). Non-public notes are labelled below. |

## Quick Reference

- **Company:** Bizmark, Inc. (product: Otto; bizmark.ai)
- **Industry:** Manufacturing back-office automation
- **Business Model:** AI-native service sold to manufacturers — **ARR founder-reported and unaudited**
- **AI Position:** `execution-layer` — AI performs operating tasks inside the customer's own systems
- **Economic Value Capture Mechanism:** `workflow-automation` — automation sold into an existing manufacturing workflow (see TAXONOMY §7)
- **Key Finding:** The wedge is deliberately not a product feature but a deployment promise: Otto sits on top of the systems the factory already runs. Whether per-factory adaptation can become a repeatable product rather than consulting determines whether the business compounds.
- **Evidence Limitation:** $108k ARR and the nine-employee-equivalent workload are founder-reported and unaudited; the $12k per-employee-equivalent figure is the author's arithmetic, not a company disclosure; market size is a founder estimate; one government-agency reference conflicts between sources; funding, customer count and customer names are undisclosed.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/bizmark.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Bizmark, Inc.; product Otto; headquarters San Francisco; founded 2026 | Verified as reported |
| Accelerator | Y Combinator Summer 2026 (S26) | Verified |
| Team | Two people; an independent profile records two employees as of 2026-09-17 | Verified as reported |
| CEO / co-founder | Rodrigo Mosqueira, University of Chicago computer science and Chicago Booth MBA; first employee at a Brazilian e-commerce logistics company that he says grew to 100,000 orders per month, 10,000 SKUs and $60m annual revenue | Verified as reported from the YC profile; growth figures company-stated |
| CTO / co-founder | Oscar Aguilar, Mosqueira's cousin; operations research at Stanford and Georgia Tech; machine-learning deployment at Intel, Amazon and Johnson & Johnson; government AI work with agency named inconsistently across YC pages (§10) | Verified as reported; agency conflict preserved |
| Reported traction | $108k ARR; workload equal to nine full-time employees in the prior month; deployed at several US factories | Company claim, unaudited |

## 2. Problem & Market

The two founders, in Y Combinator's Summer 2026 batch, conducted roughly 150 conversations with factories and reported a recurring set of complaints: slow quotes lose orders; fast quotes give away margin; nobody can say how many days of inventory are appropriate; when a rush order arrives, the next operation is decided on the shop floor. The source places the cause in legacy ERP systems, which force live operations into fixed templates and take years and millions of dollars to change. The decisions that affect revenue and gross margin therefore end up in spreadsheets and stale reports, made by whoever is closest to the data.

Otto targets three repetitive, rule-bound roles whose input data is scattered: quoting clerks, purchasing specialists and production planners. In the source's framing, these roles assemble information the company already owns (remaining stock, machine availability, the price quoted to a customer last time) and then make a decision. The human acted as glue; the AI retrieves, computes and executes.

Market sizing comes from a founder industry estimate of 250,000 US manufacturers and a $25b opportunity; it is not a third-party statistic. A narrower customer profile is inferred in the research notes: manufacturers with more than $10m in revenue, an ERP that is installed but poorly used, and a body of repetitive white-collar roles. Very small factories find spreadsheets adequate; very large ones already have implementation teams.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | AI execution of quoting, purchasing and production planning inside the customer's existing environment |
| Delivery promise | No ERP replacement; Otto learns the factory's existing system and spreadsheets in days and goes live in weeks |
| Reported revenue | $108k ARR at the S26 filing point; founder-reported, unaudited |
| Billing mechanism | **Not disclosed.** The ARR label is used in the YC profile; price points, contract length and usage terms are not given |
| Cost structure | Two founders plus model inference; the hidden cost is per-factory adaptation effort, which the source treats as the decisive question |
| Funding | **Not disclosed** |
| Customers | Described as several US factories; count and names not disclosed |

The unit of sale is closer to an operating role than to a seat. However, the sources do not establish a task-based or outcome-based price; the case therefore does not claim one. The commercial bet is that a promise not to replace the incumbent system lowers the adoption barrier enough to win factories that would never run an ERP migration.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Inquiry handling | Reads incoming quote-request email and responds within seconds using inventory, capacity and the customer's historical price | Company claim |
| Order scheduling | Places confirmed work into machines and shifts | Company claim |
| Rescheduling | Replans after machine failure or rush-order insertion and pushes the new plan to the line | Company claim |
| Purchasing planning | After shipment, calculates what to buy next, when, and from whom | Company claim |
| System adaptation | Learns the factory's existing ERP and spreadsheets in days; live in weeks | Company claim |
| Self-description | The founders call Otto "manufacturing's OpenClaw"; the term is quoted and not explained in the source | Company claim, undefined |
| Human role | Two founders perform adaptation and handle exceptions; no human-in-the-loop detail for quotes or schedules is disclosed | Verified as necessary; scope undisclosed |

The AI works inside the customer's systems and does not replace them. The source flags the unresolved cost question behind "days to learn": if the two founders must sit in the factory doing that tuning, the business is a consulting practice, and gross margin will be consumed by labour.

## 5. Human Capital

- Two founders with complementary backgrounds: one raised in a factory environment and experienced in operating a high-growth logistics company; the other with operations-research training and machine-learning deployment experience in industrial firms.
- A family relationship between the founders is disclosed in the source.
- The founder's early exposure — a mother who managed purchasing for years using only Excel and email — is used in the source as the origin of the problem framing.
- No audited productivity metric exists. The "nine employees in one month" statement is a founder claim, and the derived $12k per employee-equivalent per year is the author's arithmetic, not a company-reported figure.

## 6. Unit Economics

> **The only revenue figure is $108k ARR, founder-reported and unaudited at the S26 filing point. No gross margin, customer count, contract value, inference cost or funding amount is disclosed.**

- Author arithmetic: $108k ARR divided by nine employee-equivalents gives approximately $12k per employee-equivalent per year. The source compares this with the annual salary of a US factory quoting, purchasing or scheduling clerk, described as several times higher, without giving a specific wage figure.
- The structural margin claim is the same one seen elsewhere in this collection: inference cost falls while human wages rise. No Bizmark-specific inference cost or margin is published.
- The critical unmeasured cost is adaptation. Every factory has a different process; if adaptation requires founder time per customer, revenue scales with headcount rather than with software copies.
- The $25b market figure is a founder industry estimate, not an observed pipeline or a third-party statistic.

**Verification needed:** audited ARR; billing mechanism and price; number of live factories; hours of founder time per adaptation; gross margin after inference; whether process data from one factory accelerates the next adaptation; funding and runway.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Bizmark / Otto** | AI agents on top of existing factory systems | Deployment wedge: no ERP replacement |
| **Legacy ERP implementations** | Fixed templates, long and expensive projects | The incumbent process Otto exploits without displacing it |
| **Paperless Parts** | Quote automation | Named in the research material as an established same-category competitor; source is a third-party similar-company list |
| **In-house spreadsheets and staff** | Manual glue across scattered data | The actual substitute in small factories |

The source is explicit that it is too early to claim a moat. Bizmark has an angle so far. The potential moat is whether process data accumulated from each adaptation makes the next factory faster to onboard. If it does, data compounds; if it does not, the company is doing projects.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Adaptation becomes consulting | Per-factory tuning consumes founder time and labour margin | High (analytical) |
| SaaS replication versus customisation | The promise to adapt to each factory conflicts with the copy-based economics of software | High (analytical) |
| Early-stage competition | Paperless Parts already operates in quote automation | Medium (third-party listing) |
| ERP vendors notice | A two-person company must turn adaptation into a product before large ERP incumbents address the wedge | Medium-High (analytical) |
| Unaudited metrics | ARR and nine-employee-equivalent workload are both founder statements | Disclosure gap |
| Undefined capability claims | "Manufacturing's OpenClaw" is quoted without explanation; no customer count, names or funding disclosed | Disclosure gap |

## 9. Strategic Insights

1. Compatibility can be the product. Refusing to ask the customer to replace its ERP is a commercial promise that may matter more to a factory owner than a list of functions.
2. The displaced work is information glue. The three target roles reassemble information the factory already has. That makes them tractable to automation but also keeps the value proposition tied to data scattered across systems.
3. A very small team can sell headcount-level outcomes. The reported nine-employee-equivalent workload signals that AI in these roles has moved past incremental productivity. The figure remains unaudited and is recorded as a claim.
4. The deadline is structural. The research notes frame the task as converting adaptation from a craft into a product before large ERP vendors enter the same wedge. Until that happens, the company's economics resemble a services business.

## Post-Launch Developments

> Checked on 2026-11-30 against the Y Combinator company and founder profiles and an independent profile snapshot.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Company | Newly founded, YC S26 | Active; two-person team recorded in an independent profile dated 2026-09-17 | YC profile; aVenture profile |
| Product | Otto described as a factory AI assistant | No ERP replacement; quoting, purchasing and scheduling agents | YC profile and launch material |
| Financials | $108k ARR, nine employee-equivalents | Both still founder-reported and unaudited; no funding disclosed | YC profile |

## What Would Change My Assessment?

- Audited ARR plus named customer contracts would convert the traction claim into observable revenue.
- A disclosed adaptation cost per factory would settle whether this is software or consulting.
- Evidence that onboarding one factory speeds up the next would establish the data-compounding thesis.
- A published billing mechanism would allow the correct taxonomy of what is actually sold.
- A large ERP vendor shipping an equivalent no-replacement layer would compress the window identified in the research notes.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | YC S26 batch; two-person team; founder identities and educational and employment backgrounds as stated on the YC profile; existence of the $108k and nine-employee claims on that profile; the conflict between agency names across YC pages |
| **Company claims** | $108k ARR; nine full-time employee-equivalents in the prior month; 150 factory conversations; 250,000 manufacturers and $25b market; days-to-learn and weeks-to-launch; several US factories live; "manufacturing's OpenClaw"; the $60m prior-company outcome |
| **Analytical hypotheses** | No-ERP-replacement as the wedge; adaptation as the make-or-break cost; information glue as the displaced work; data compounding as the potential moat |

**Source conflicts:** several, preserved. (1) Government agency for the CTO's AI deployment: the YC company summary says US Air Force while the founder page says Department of War; the case uses "government agency" and does not select one. (2) Prior-company scale is a founder statement on YC, not independently audited. (3) Market size of 250,000 manufacturers / $25b is a founder estimate, not a third-party statistic. (4) Customer size band of $10m to several billions, from a third-party aggregation, is not used in the case text. (5) Competitor identification rests on a third-party similar-company list, not a primary source. (6) Funding amount, customer count and customer names are undisclosed, and the meaning of "OpenClaw" is not established. (7) The $12k per employee-equivalent figure is derived by the author and is not a company disclosure.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| BZ001 | Bizmark, Inc., founded 2026, headquartered in San Francisco, YC S26 | Verified as reported | Unconfirmed |  | S01, S04 | accessed 2026-11-30 |
| BZ002 | Two-person team; independent profile records two employees as of 2026-09-17 | Verified as reported | Unconfirmed |  | S01, S04 | 2026-09-17 |
| BZ003 | Founders Rodrigo Mosqueira and Oscar Aguilar are cousins | Verified as reported | Unconfirmed |  | S02 | accessed 2026-11-30 |
| BZ004 | Mosqueira: University of Chicago CS and Booth MBA; first employee at a Brazilian e-commerce logistics company | Verified as reported | Unconfirmed |  | S02 | accessed 2026-11-30 |
| BZ005 | Prior company reached 100,000 orders per month, 10,000 SKUs and $60m revenue | Company claim | Supported |  | S02 | accessed 2026-11-30 |
| BZ006 | Aguilar: operations research at Stanford and Georgia Tech; ML deployment at Intel, Amazon and Johnson & Johnson | Verified as reported | Unconfirmed |  | S02 | accessed 2026-11-30 |
| BZ007 | Agency for Aguilar's government AI work conflicts: US Air Force versus Department of War | Verified as reported | Conflict; Unconfirmed | Verified as conflicting reports | S01, S02 | accessed 2026-11-30 |
| BZ008 | Otto handles quoting, scheduling, rescheduling and purchasing planning | Company claim | Supported |  | S01, S03 | accessed 2026-11-30 |
| BZ009 | No ERP replacement; learns existing systems in days, live in weeks | Company claim | Supported |  | S01, S03 | accessed 2026-11-30 |
| BZ010 | ARR of $108k at S26 filing point, unaudited | Company claim | Supported |  | S01 | accessed 2026-11-30 |
| BZ011 | Workload equal to nine full-time employees in the prior month, unaudited | Company claim | Supported |  | S01 | accessed 2026-11-30 |
| BZ012 | Approximately $12k per employee-equivalent per year | Hypothesis | Supported | Derived | Derived | 2026-11-30 |
| BZ013 | Roughly 150 factory conversations during problem discovery | Company claim | Supported |  | S03 | accessed 2026-11-30 |
| BZ014 | Market estimate of 250,000 US manufacturers and $25b | Company claim | Supported | Company claim, industry estimate | S01 | accessed 2026-11-30 |
| BZ015 | Otto described by founders as "manufacturing's OpenClaw"; term undefined in sources | Company claim | Supported |  | S01 | accessed 2026-11-30 |
| BZ016 | Several US factories live; customer count, names and funding undisclosed | Verified as reported | Evidence gap; Unconfirmed | Verified as disclosure gap | S01, S02, S05 | accessed 2026-11-30 |
| BZ017 | Paperless Parts identified as a same-category competitor via a third-party list | Verified | Supported | Verified as third-party listing | S04 | accessed 2026-11-30 |
| BZ018 | Customer size band of $10m to several billions not used in case text | Verified as reported | Rejected; Unconfirmed | Verified as rejected figure | S04, S05 | accessed 2026-11-30 |
| BZ019 | No-ERP-replacement as wedge; adaptation cost as decisive variable | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Y Combinator, Bizmark company profile — https://www.ycombinator.com/companies/bizmark — S26, accessed 2026-11-30 — primary company-submitted profile — supports BZ001, BZ002, BZ007, BZ008, BZ009, BZ010, BZ011, BZ014, BZ015, BZ016
- **S02** — Y Combinator, founder profiles for Rodrigo Mosqueira and Oscar Aguilar — https://www.ycombinator.com/companies/bizmark — accessed 2026-11-30 — primary company-submitted profile — supports BZ003, BZ004, BZ005, BZ006, BZ007, BZ016
- **S03** — Y Combinator, Launch YC post for Bizmark — 2026 — primary company-authored post — supports BZ008, BZ009, BZ013
- **S04** — aVenture.vc, Bizmark profile and similar-company listing — accessed 2026-11-30 — third-party aggregation — supports BZ001, BZ002, BZ017, BZ018
- **S05** — Author's internal Chinese research notes (2026-10-12, converted 2026-11-30), including the source-by-source data reconciliation, the excluded customer-size figure, the agency-name conflict and the four-part strategic framing (not publicly distributed; retained for provenance) — provenance only — supports BZ016, BZ018

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
