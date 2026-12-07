---
title: "Explorium × Base44 — Same Founder, Two Opposite Outcomes"
description: "What actually separates a shutdown from a near-$250m ARR outcome when the same founder is behind both?"
---

# Explorium × Base44 — Same Founder, Two Divergent Outcomes

## Case Metadata

| Field | Value |
|---|---|
| Category | Enterprise data / AI application generation · Paired case |
| Company Status | Explorium — Shut Down; Base44 — Acquired (operating inside Wix) |
| Verification Status | Historical Snapshot |
| Case Created | 2026-11-24 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-24 |
| Research Question | How did two businesses founded by the same entrepreneur develop different product positions, operating structures, and reported commercial outcomes? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's original Chinese research notes and a cross-check built on SEC filings, company pages and original interviews; non-public notes are labelled below. |

## Quick Reference

- **Companies:** Explorium (Shut Down) and Base44 (Acquired by Wix) — **two entities, cite separately**
- **Industry:** Enterprise data infrastructure / AI application generation
- **Business Model:** `usage-based-platform` (Explorium) / `subscription` (Base44)
- **AI Position:** `data-infrastructure` (Explorium) / `application-delivery` (Base44)
- **Key Finding:** The useful comparison is between an input product absorbed into someone else's workflow and an output product that delivers the running application; public evidence does not support attributing either outcome to founder quality alone.
- **Evidence Limitation:** Base44 ARR and non-GAAP gross margin are reported by Wix, not audited standalone revenue; Explorium revenue, cost and closure headcount were not disclosed.
- **Last Source Check:** 2026-11-24
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/explorium-base44.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Explorium | Founded 2017 by Omer Har, Or Tamir, Maor Shlomo; external-data platform for enterprise prediction models | Verified (company and press) |
| Explorium funding | Seed $3.6m, Series A $15.5m, Series B $31m, Series C $75m; media summary **more than $127m cumulative** | Verified as reported |
| Explorium status | Farewell letter dated **2026-11-03**; Calcalist reported 2026-11-04 | Verified (company + press) |
| Headcount at closure | **Not disclosed.** The "130 people" figure belongs to the 2021 Series C and must not be used for closure | Explicitly unknown |
| Base44 | Launched February 2025 by Maor Shlomo; natural-language generation of applications including database, auth, and deployment | Verified (company + press) |
| Acquisition | Wix announced acquisition **2025-06-18**; approximately **$80m initial consideration**, plus performance-linked payments through 2029 | Verified (Wix / SEC) |
| Team at acquisition | Founder plus **8 employees**; bootstrapped before acquisition | Verified (Wix confirmed to TechCrunch) |
| Base44 ARR | **Approaching $250m** as reported in Wix Q3 2026 results filed 2026-11-10 | Verified (SEC) |

## 2. Problem & Market

**Explorium's job:** an internal system only knows what it has recorded. It cannot say whether a prospect company recently expanded, a contact changed role, or a market shifted. Explorium matched external business data to internal records so data scientists and analysts could test which fields improved lead scoring, default risk, fraud detection, or demand prediction. The customer bought reduced manual sourcing plus better prioritisation — not a pile of web pages.

**Base44's job:** small businesses, internal teams, freelancers, and agencies need working software but lack a full development team. Base44 packages pages, business logic, database, login, permissions, hosting, and publishing into one subscription. The customer bought the removal of procurement and scheduling friction, not a model demo.

The two products differ in a decisive way: Explorium's output had to be absorbed into somebody else's workflow to create value; Base44 delivered the running application itself.

## 3. Business Model

| Element | Explorium | Base44 |
|---|---|---|
| Buyer | Data science, risk, sales, and marketing teams; later AI application developers | Individuals, small businesses, internal teams, agencies, enterprises |
| Product | External Data Platform → AgentSource / Vibe Prospecting (Fetch, Match, Enrich, Event) | Natural-language app generation and hosting |
| Billing | Early enterprise contracts (undisclosed); later one-off credit packs | Subscription tiers plus message and integration credits |
| Published price (as of date) | Lite $29.99/500 credits; Starter $99.99/2,500; Growth $749.99/25,000; Scale $7,499.99/500,000 — pricing.md updated **2026-08-26**; credits expire after 12 months | Free; Starter $20/mo; Builder $50; Pro $100; Elite from $200 — verified **2026-11-09**; annual equivalent $16/$40/$80/$160 |
| Usage cost | Data sourcing and matching cost per query | Model inference cost rises with creation and live traffic — visible in the margin trend |
| Named users | BlueVine, GlassesUSA, Melio, PepsiCo; Outreach embedded AgentSource | Not separately disclosed in the filings reviewed |

Note on pricing drift: a September 2026 snapshot showed a different Explorium pack structure (Starter $149.99/5,000 credits; Growth $749.99/30,000). The case uses the dated August version and records the conflict rather than blending them.

## 4. AI Architecture (Division of Labor)

| Layer | Explorium | Base44 |
|---|---|---|
| **Core capability** | Match and enrich external records; provide business events as context | Generate and run applications from a description |
| **Interface** | API, MCP, sales tools (Salesforce, HubSpot, ChatGPT, Claude Code, n8n, Clay), plus Vibe Prospecting | Natural-language prompt, then a running app |
| **Human role** | Sales and data teams still decide whom to contact and run the conversation | Customer defines the need and operates the resulting tool |
| **Where value lands** | Inside another company's workflow | In the delivered application |

Explorium kept data as an input to someone else's decision. Base44 made the generated artefact the product. That distinction matters more than either company's model choice.

## 5. Human Capital

- Base44 at acquisition was the founder plus eight employees, with the founder personally handling sales, development, and support in the early period. Inc. records him getting up every two to three hours to check the system — **small headcount came with very high founder intensity**, which is routinely omitted from "one-person company" narratives.
- Explorium's headcount at closure is unknown. Comparing the two on people is not supportable.
- Maor Shlomo left Explorium as CEO in July 2023, served in reserve duty, then started Base44. The gap matters to the timeline but does not by itself explain either outcome.

## 6. Unit Economics

> **Arr, gross margin, and ARR are three different things. This case is unusually well documented precisely because Wix's SEC filings separate them.**

- **Base44 non-GAAP gross margin moved from near zero in Q1 2026 to 58% in Q3 2026.** Wix's management attributed the improvement mainly to its in-house Base 1 model reducing inference cost. This is a management explanation in a filing, not an independently validated causal proof. **Non-GAAP gross margin is not net margin and not profit.**
- **Base44 ARR approaching $250m is an annualised subscription run rate**, not audited revenue booked in the period.
- Renewal evidence is more informative than the headline: the earliest Wix-era cohort renewed above expectations at month 12, later cohorts improved, and annual subscriptions exceeded 20% of new customers in September 2026 versus about 5% a year earlier. No specific retention percentage is disclosed.
- **$250m ARR is not "eight people did it."** Post-acquisition, Base44 had Wix's channels, marketing budget, and model support.
- **Pre-acquisition bootstrapping is not "zero funding to $250m ARR."** The zero-funding statement applies only to the period before June 2025.
- **Explorium's revenue, cost, debt, and closure headcount were never disclosed.** Its founder said the business was still growing but not enough to sustain operations. No causal claim such as "killed by free model data" is supportable.
- Inc. reported nearly $1.5m of subscription revenue in Base44's first month; the founder cited $189k profit in May 2025. One month of self-reported profit is not an annual earnings figure.

**Verification needed for a fuller conclusion:** Base44 standalone audited revenue and cost; customer cohort retention; Explorium's final revenue and burn; contract values on both sides.

## 7. Competitive Landscape

| Player | Model | Value captured | Constraint |
|---|---|---|---|
| **Explorium** | External data + matching sold into existing workflows | An input to a customer decision | Must prove lift inside someone else's process |
| **Base44** | Generated and hosted applications | The delivered artefact | Inference cost scales with real usage |
| **Traditional data vendors** | Raw data licences | Data access | Customer must clean and integrate |
| **Vertical AI app builders** | Template-driven generation | Fast prototypes | Weaker production depth and governance |
| **In-house development** | Custom software | Full control | Slow, expensive, needs a team |

The comparison is not "old company versus new company". It is **input product versus output product**.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Metric misreading | ARR, non-GAAP gross margin, registrations, and transaction volume are routinely converted into revenue or profit in secondary coverage | High (disclosure discipline) |
| Attribution error | Group-level Wix figures applied to Base44 | High (disclosure discipline) |
| Dependency on parent resources | Current ARR reflects Wix channels and marketing spend; standalone economics are not observable | Medium-High (verified structure) |
| Inference cost sensitivity | The margin swing shows how exposed usage-priced AI products are to model cost | Medium (verified from filings) |
| Unverifiable Explorium causal story | Public material supports growth-with-insufficient-sustainability, not a specific competitive cause | Disclosure gap |
| Founder concentration | Early Base44 operations depended heavily on one person | Medium (verified from interview) |

**Group figures explicitly excluded from the Base44 assessment:** Wix's Q3 2026 GAAP net loss of $13.7m and the cut in group FY free-cash-flow margin guidance to roughly 16% (attributed to faster Base44 sales and marketing spend). Both belong to Wix as a group.

## 9. Strategic Insights

1. **The useful comparison is not team size or funding — it is whether the product delivers the outcome or an input to it.** Explorium sold data that had to create lift inside someone else's workflow; Base44 sold the running application.
2. **Usage-priced AI products live and die on inference cost per unit of delivered value.** The move from near-zero to 58% non-GAAP gross margin is the clearest publicly documented example of that mechanism available here.
3. **ARR is a financing and reporting metric, not proof of a standalone business.** Base44's current number includes parent-company distribution; Explorium's absence of disclosure makes its true economics unknowable from outside.
4. **Registration counts and single-customer case studies are not traction.** 350,000 registered users says nothing about paid conversion; Melio's 15% funnel improvement is one vendor-published case.
5. **Do not build a tidy causal story from two outcomes.** The evidence supports structural differences; it does not prove that founder quality or timing was irrelevant.

## Post-Launch Developments

> **Checked:** 2026-11-24. This case is a dated snapshot of two companies at very different points; no source was re-checked after that date.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Explorium | Shutdown announced 2026-11-03 | No later operating update identified as of 2026-11-24 | Company farewell letter; Calcalist 2026-11-04 |
| Base44 | ARR approaching $250m in Wix Q3 2026 | Unchanged as of the last check; next Wix filing may revise the figure | Wix Q3 2026 results filed with the SEC, 2026-11-10 |

The two company statuses are deliberately kept separate. Merging them into one label would hide the fact that this case compares a terminal state with an acquired and still-operating business under different ownership and resources.

## What Would Change My Assessment?

- **Base44 standalone audited revenue and gross margin** would replace the ARR and non-GAAP proxies and materially strengthen any economic conclusion.
- **Disclosed Explorium final revenue and burn** would convert "growth was insufficient" from a founder statement into an analysable failure mode.
- **Evidence that Base44's ARR growth continued after Wix marketing spend normalised** would strengthen the case for product-led demand; a reversal would strengthen the parent-resource explanation.
- **A confirmed paid-conversion rate for Explorium's 350,000 registrations** would change the assessment of whether its late pivot had viable economics.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | Explorium closure letter dated 2026-11-03; >$127m cumulative funding (press summary); Wix acquisition announced 2025-06-18 at ~$80m initial consideration; team at acquisition = founder + 8; Base44 ARR near $250m and non-GAAP gross margin 58% in Wix Q3 2026 (SEC) |
| **Company claims** | 350,000+ registered users; 15% funnel lift in the Melio case; $189k profit in May 2025; nearly $1.5m first-month subscription revenue; Wix management's attribution of margin improvement to Base 1 |
| **Analytical hypotheses** | Output product beats input product in this comparison; usage-priced AI products are structurally exposed to inference cost; the two outcomes cannot be reduced to founder quality — all inference |

**Source conflicts and exclusions (retained):**

- **Cumulative funding** — >$127m in Calcalist; ~$125.1m in one database. Case uses the press summary and labels it as such.
- **Explorium pricing** — August 2026 and September 2026 packs differ; both are recorded, August is used.
- **Founding / exit timing** — Explorium CEO departure July 2023 per original interviews; secondary reports saying December 2024 are not used.
- **Retention bonus** — the $25m retention award is **included in** the ~$80m initial consideration and is not added to it.
- **Excluded claims** — "nine people built $250m ARR", "zero funding to $250m ARR", "net margin 0 → 58%", "$105m acquisition price", "killed by free model data". Each is unsupported by the cited evidence.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source. Entity is noted because the case covers two companies.

| ID | Entity | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|---|
| XB001 | Explorium | Shutdown announced 2026-11-03 | Verified | Supported |  | S01 / S03 | 2026-11-03/04 |
| XB002 | Explorium | More than $127m cumulative funding | Verified as reported | Unconfirmed |  | S03 | 2026-11-04 |
| XB003 | Explorium | 350,000+ registered users | Company claim | Supported | Company claim — not paying customers | S09 | 2026-11-24 |
| XB004 | Base44 | Wix acquisition announced 2025-06-18 at ~$80m initial consideration | Verified | Supported |  | S05 / S06 | 2025-06-18 |
| XB005 | Base44 | Founder plus 8 employees at acquisition | Verified | Supported |  | S06 | 2025-06-18 |
| XB006 | Base44 | ARR approaching $250m | Verified as reported | Unconfirmed | Verified as Wix-reported run rate | S04 | 2026-11-10 |
| XB007 | Base44 | Non-GAAP gross margin ~0 (Q1) to 58% (Q3) | Verified | Supported |  | S04 | 2026-11-10 |
| XB008 | Base44 | Annual subscriptions >20% of new customers, September 2026 | Verified | Supported |  | S04 | 2026-11-10 |
| XB009 | Base44 | $25m retention award included in initial consideration | Verified | Supported |  | S05 / S09 | 2025-06-18 |
| XB010 | Wix group | Q3 GAAP net loss $13.7m — excluded from Base44 assessment | Verified | Supported |  | S04 | 2026-11-10 |
| XB011 | Both | Input product vs output product is the useful comparison | Hypothesis | Supported |  | Derived | 2026-11-24 |

### Sources

- **S01** — Explorium farewell letter — https://www.explorium.ai/?p=21615 — 2026-11-03 — primary source — supports XB001
- **S02** — Explorium AgentSource discontinuation notice — https://www.explorium.ai/blog/news-and-updates/important-notice-agentsource-will-be-discontinued-on-december-2-2026/ — 2026-11 — primary source — context only
- **S03** — Calcalist / CTech, "Explorium shuts down after raising more than $127 million" — 2026-11-04 — third-party reporting — supports XB001, XB002
- **S04** — Wix Q3 2026 results filed with the SEC — https://www.sec.gov/Archives/edgar/data/1576789/000162828026072477/thirdquarter2026results.htm — 2026-11-10 — regulator filing — supports XB006, XB007, XB008, XB010
- **S05** — Wix acquisition announcement, Wix Press Room — https://www.wix.com/press-room/home/post/wix-further-expands-into-vibe-coding-with-acquisition-of-base44-a-hyper-growth-startup-that-simplif — 2025-06-18 — primary source — supports XB004, XB009
- **S06** — TechCrunch, Base44 acquisition and team size — https://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash/ — 2025-06-18 — third-party reporting — supports XB004, XB005
- **S07** — Inc., founder interview on early Base44 operations — https://www.inc.com/ben-sherry/vibe-coding-base44-wix-avishai-abrahami-maor-shlomo/91267959 — original interview — context only
- **S08** — Explorium pricing.md (dated 2026-08-26) and Base44 pricing guide (checked 2026-11-09) — accessed 2026-11-24 — primary source — pricing context
- **S09** — Author's internal research notes, including the original Chinese research note and cross-check report (not publicly distributed; retained for provenance) — written 2026-11-24 — supports XB003, XB009; provenance only

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
