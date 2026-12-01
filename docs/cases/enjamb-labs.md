---
title: "Enjamb Labs — From Pharma Connection Layer to Earned Intelligence"
description: "Why did the public wedge shift from a pharma workflow overlay to Earned Intelligence — and what stayed constant?"
---

# Enjamb Labs — From Pharma Connection Layer to Earned Intelligence

## Case Metadata

| Field | Value |
|---|---|
| Category | Vertical AI infrastructure · Expert knowledge capture (positioning evolving) |
| Company Status | Active |
| Verification Status | Current |
| Case Created | 2026-10-17 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 — YC page and current homepage; October 2026 source set retained with conflicts |
| Research Question | Why did the public wedge shift from a pharma workflow overlay to Earned Intelligence — and what stayed constant? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's original Chinese research notes and source summary; non-public notes are labelled below. |

## Quick Reference

- **Company:** Enjamb Labs
- **Industry:** Life-science R&D / vertical AI infrastructure
- **Business Model:** `ai-tooling` at launch; current product shape `data-infrastructure` / custom models
- **AI Position:** `connection-layer` at launch; `data-infrastructure` currently
- **Key Finding:** The proprietary record of how experts got good is the stated asset; the interface to it changed from a pharma system connector to custom models and data/RL environments for AI and robotics labs.
- **Evidence Limitation:** Traction, accuracy and certification claims are company-reported; the seed amount has a single secondary source and remains unconfirmed.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/enjamb-labs.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Enjamb Labs — AI agent layer over existing life-science R&D systems | Verified (YC directory, website) |
| Founders | Rayan Mubarak (CEO) and Maadhav Deekshitha (CTO). Mubarak published a first-author cancer ML paper in JMIR at 17; Deekshitha worked on CPU optimisation at Dell AI Lab and AI chips at Broadcom | Verified / press-reported |
| Founded | **2025** per YC company page; **2026** per several third-party directories | **Conflict — both retained** |
| Stage / funding | YC Spring 2026 (P26); ~$500k seed led by YC, January 2026, from a single secondary source | Cohort verified; funding **unconfirmed by company** |
| Team | 2, per YC company page as of P26 | Verified (YC) |
| Headquarters | San Francisco | Verified (YC) |
| YC partner | Nicolas Dessaigne | Verified (YC) |

## 2. Problem & Market

A drug's journey from discovery to an FDA filing crosses multiple validated systems: Benchling holds experimental data, Veeva manages documents, Medidata runs clinical trials, and SAS performs statistical programming. These systems are deeply validated, expensive to replace, and effectively frozen inside large pharmaceutical companies.

The work that suffers is the movement of context between them — evidence synthesis, trial design, statistical programming (SDTM / ADaM / TFLs), and regulatory submission (IND / NDA). Context is lost at every handoff, and the people who hold it are senior, scarce, and slow to hire.

Enjamb's reported approach is to avoid replacement entirely: connect to the systems as they are and let agents read and write inside them. **The customer's unwillingness to migrate becomes the entry ramp** rather than a barrier.

## 3. Business Model

| Element | Detail |
|---|---|
| Product / service | Agent workspace spanning evidence synthesis, trial design, statistical programming, and regulatory submission; agents operate inside existing systems and surface work in Slack / Teams |
| Buyer | Life-science companies from preclinical through Phase III; reported customers include Johnson & Johnson, AbbVie, Bristol Myers Squibb, Merck, and Sanofi — **company claim** |
| Pricing | Not disclosed. No inference about seat price or contract value is supportable |
| Delivery | MCP-style connectors to closed, validated systems; attribution retained for who initiated an action and what was called — company claim |
| Compliance posture | SOC 2 Type II, ISO 27001, HIPAA configurable — company claim, not independently audited here |

Reported traction (all self-reported, unaudited): 130+ life-science companies served; 500+ employees at named pharma customers using the product within about three weeks of launch; 10,000+ research workflows completed; 30+ hours saved per month; 70% faster first draft of a filing.

## 4. AI Architecture (Division of Labor)

| Layer | Who / what | Evidence |
|---|---|---|
| **Agent workspace** | Agents carry context across evidence, trial design, statistics, and submission; operate inside the existing systems | Company claim (YC launch, website) |
| **Connection layer** | MCP-style integration to Benchling, Veeva, Medidata, SAS, plus CDD Vault, Seqera, Latch, LabWare LIMS | Company claim (website) |
| **Human layer** | Pharma statisticians, regulatory specialists, and compliance teams retain authority over accepted outputs | Inference from the regulated setting; not explicitly disclosed |

The strategic placement is deliberate: **AI works inside systems the customer cannot be persuaded to replace**. Model quality is table stakes; the defensible asset is the connection and the attribution trail that makes an agent's work auditable inside a regulated process.

## 5. Human Capital

- Two founders, with unusual technical credentials relative to the regulatory weight of the market being addressed.
- The company is reportedly young enough that its founders face senior compliance and statistics teams at customers orders of magnitude larger. Trust has to be earned transaction by transaction.
- No headcount beyond the two founders is verified for the P26 period; do not infer a larger delivery team.

## 6. Unit Economics

> **Revenue, contract value, gross margin, customer count verified independently, and retention are not disclosed. All numbers below are company claims.**

- Performance claims: an FDA submission package in 48 hours versus a traditional eight months; 98% of datasets passing Pinnacle 21 validation on first attempt; roughly 23× fewer errors than a general model. **The comparison model is named as GPT-5.5 in the YC launch post and GPT-4.5 in a secondary article — the conflict is retained.**
- The structural cost argument is sound in direction: inference cost per task falls while the salary of statisticians and regulatory writers rises. But the value captured depends on how much review work remains, and on whether a validated output can be accepted without re-performance.
- **The number to interrogate is not 48 hours — it is how many human hours are still required after the agent produces a draft.**

**Verification needed before any economic conclusion:** payor and billing unit; accepted-output rate without rework; hours of human review per submission; cost of maintaining each connector; customer concentration; renewal behaviour.

## 7. Competitive Landscape

| Player | Model | AI position | Human role |
|---|---|---|---|
| **Enjamb Labs** | AI layer over validated systems | Inside the customer's existing stack | Pharma specialists retain authority |
| **New-stack AI vendors** | Replace the legacy system with a modern platform | Own the system | Customer must migrate and revalidate |
| **Consultancies / CROs** | Human-delivered regulatory and statistical work | No agent layer | Humans perform everything |
| **Status quo** | Benchling / Veeva / Medidata / SAS as-is | No agent layer | Internal teams do the handoffs |

The comparison is between *replacement* and *overlay*. Enjamb bets that in a validated industry, overlay wins because migration cost exceeds automation benefit.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Accuracy in a regulated workflow | A single wrong number can compromise a trial or submission; the 98% and 23× claims are unaudited and definitionally unclear | High (disclosure gap + analytical) |
| Claim comparability | Model names, baselines, and denominators differ between sources | Disclosure gap |
| Two-person team versus enterprise compliance | Founder depth is technical, not regulatory; enterprise trust cycles are long | Medium-High (analytical) |
| Connector maintenance | Each validated system is a moving, permissioned target; breadth is a cost, not only a moat | Medium (analytical) |
| Single-source funding | ~$500k seed is unconfirmed by the company | Low impact, disclosure gap |

## 9. Strategic Insights

1. **In a validated industry, the integration was the launch-era product.** The model can be copied; the permissioned path into systems customers refuse to replace cannot be copied quickly. The current "Earned Intelligence" framing puts the expert record itself at the centre — both are attempts to own something a general model cannot copy quickly.
2. **"Do not make the customer migrate" is a go-to-market weapon, not just a technical choice.** It converts institutional inertia from an obstacle into a moat.
3. **The template has a boundary.** It travels to industries with old systems, fragmented work, and high switching cost — banking back office, insurance claims, industrial control. It is worth much less where systems are young and data is clean.
4. **Accuracy claims must be read with their definition attached.** A percentage without a denominator, baseline, or sample is a marketing statement until proven otherwise.
5. **Watch the buyer, not only the technology.** The shift from pharma teams to AI and robotics labs changes who pays and what "intuition" means, even though the underlying claim — that expert work is trapped inside companies — has not changed.

## Post-Launch Developments

> **Checked:** 2026-11-30. The YC launch post and the current homepage describe different products. Both are preserved rather than merged.

| Area | At launch (Spring 2026 YC) | Current public positioning (2026-11-30) | Evidence |
|---|---|---|---|
| Headline | "Enjamb — The AI Workforce for Biopharma" | "Intelligence is earned." / "We build **Earned Intelligence**" | YC launch post; `enjamb.ai` homepage |
| Core claim | Agents run on top of pharma's existing systems, no migration | Recover expert work buried inside companies; train **custom models** on a company's own history and deploy agents alongside teams | YC company page; `enjamb.ai` |
| Named customers | J&J, AbbVie, BMS, Merck, Sanofi — 500+ employees in three weeks | **13 AI and robotics labs**; building data, RL environments and evals for models with intuition for the physical world | YC launch vs. current YC page / homepage — company-reported |
| Product framing | Evidence, trial design, statistical programming, regulatory submission | Data, RL environments, custom models | YC company page |

**Research consequence.** This is not evidence that pharma was abandoned; the current site still traces the founders' origin to clinical and lab data. What changed is the **abstraction level**. The launch story sold a workflow overlay into validated pharma systems; the current story sells the recovery of expert knowledge into foundation models, with AI and robotics labs as the named customer set.

The earlier insight — *in a validated industry, the integration is the product* — still describes the launch period. A broader formulation covering both periods is: **the proprietary record of how experts got good is the asset; the interface to it changes with the buyer.** The 13-lab figure is a company claim, not independently verified.

## What Would Change My Assessment?

- **A named customer or independent auditor confirming the Pinnacle 21 first-pass rate and its sample size** would upgrade the most important claim from company statement to evidence.
- **Published pricing or a disclosed contract value** would turn the structural cost argument into a testable unit-economics assessment.
- **A customer replacing a validated system in order to adopt Enjamb** would undermine the central "overlay beats replacement" thesis.
- **A second credible source confirming the seed round**, or a larger round, would change the resourcing assessment but not the strategic argument.
- **Confirmation that the 13 AI and robotics labs are paying customers rather than design partners** would strengthen the new GTM thesis; evidence that pharma work has been dropped would weaken the continuity argument between the two positioning periods.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | YC P26 cohort, two-person team, San Francisco and YC partner as shown on the checked pages; the fact that the current YC page and homepage publish the "Earned Intelligence" positioning and a 13-lab figure |
| **Company claims** | Named integrations and their actual functionality; SOC 2 Type II / ISO 27001 / HIPAA status; 130+ companies; 500+ users in three weeks; 10,000+ workflows; 30+ hours saved; 70% faster draft; 48h vs eight months; 98% first-pass Pinnacle 21; ~23× fewer errors; named pharma customers; 13 AI and robotics labs; ~$500k seed (secondary source only) |
| **Analytical hypotheses** | The connection layer is the moat; overlay beats replacement in validated industries; the template transfers to banking, insurance, and industrial control — all inference |

**Source conflicts (retained, not reconciled):**

- **Founding year** — 2025 per YC company page; 2026 per gpagent / techstartupslist and other directories.
- **Comparison model for the error-rate claim** — GPT-5.5 in the YC launch post; GPT-4.5 in a secondary article.
- **Funding** — ~$500k seed, January 2026, YC-led, from one secondary source; not confirmed by the company.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| E001 | YC Spring 2026 (P26), team of 2, San Francisco, partner Nicolas Dessaigne | Verified | Supported |  | S01 / S03 | 2026-11-30 |
| E002 | Founding year: 2025 (YC) vs 2026 (directories) | Verified | Conflict | Verified conflict | S01 / S05 | 2026-11-30 |
| E003 | "Earned Intelligence" / "Intelligence is earned" positioning | Verified | Supported | Verified as published | S01 / S02 | 2026-11-30 |
| E004 | Work with 13 AI and robotics labs | Company claim | Supported |  | S01 / S02 | 2026-11-30 |
| E005 | Named integration targets and their functionality | Company claim | Supported |  | S02 / S03 | 2026-11-30 |
| E006 | 130+ life-science companies served | Company claim | Supported |  | S03 | 2026-10-17 |
| E007 | 500+ pharma employees using product within three weeks | Company claim | Supported |  | S03 | 2026-10-17 |
| E008 | 48h vs 8 months; ~23× fewer errors; 98% first-pass Pinnacle 21 | Company claim | Supported |  | S03 | 2026-10-17 |
| E009 | SOC 2 Type II / ISO 27001 / HIPAA posture | Company claim | Supported |  | S02 | 2026-11-30 |
| E010 | ~$500k seed, January 2026, YC-led | Unconfirmed claim | Unconfirmed | Unconfirmed claim — single secondary source | S06 | 2026-10-17 |
| E011 | Proprietary expert record, not the connector, is the durable asset | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — YC company page — https://www.ycombinator.com/companies/enjamb-labs — accessed 2026-11-30 — third-party directory / company-authored description — supports E001, E002, E003, E004
- **S02** — Enjamb homepage — https://enjamb.ai — accessed 2026-11-30 — primary source — supports E003, E004, E005, E009
- **S03** — YC launch post, "Enjamb — The AI Workforce for Biopharma" — captured 2026-10-17 — company-authored launch — supports E001, E005, E006, E007, E008
- **S04** — yespress.io founder profile and analysis — accessed 2026-10-17 — secondary, verification pending — context only
- **S05** — gpagent.ai / techstartupslist.com directory entries — accessed 2026-10-17 — conflict source for founding year — supports E002
- **S06** — neuronfeed.com funding listing — accessed 2026-10-17 — single source, unconfirmed — supports E010
- **S07** — Author's internal research notes, including the original Chinese research note and source summary (not publicly distributed; retained for provenance) — written 2026-10-17 — provenance only

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
