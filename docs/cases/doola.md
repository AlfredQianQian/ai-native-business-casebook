---
title: "doola — Incorporation as a workflow, not a form"
description: "How does a commodity service become a recurring workflow business?"
---

# doola — Company Formation as a Missing Piece in the AI Toolchain

## Case Metadata

| Field | Value |
|---|---|
| Category | AI-native company formation and compliance · Subscription SaaS · Growth-stage |
| Company Status | Active |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-10 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (pricing and funding verified; customer counts, integrations and unit-economics statements company-reported and unaudited) |
| Research Question | Why does embedding company formation inside AI assistants create more value than building a better formation dashboard? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-10-09), including a correction log and a pre-publication review. Non-public notes are labelled below. |

## Quick Reference

- **Company:** doola (legal name Distributed, Inc.)
- **Industry:** US company formation and compliance for non-US founders
- **Business Model:** Subscription SaaS — published annual tiers for formation and compliance
- **AI Position:** `connection-layer` — an MCP / Formation API that lets AI agents call company formation; `workflow` as secondary (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `workflow-completion` — value from chaining a commodity capability into a complete paid workflow (see TAXONOMY §7)
- **Key Finding:** doola does not compete on the model or on formation features; it occupies the missing step in the AI toolchain. A non-US founder can register the legal entity in the same chat window in which the product is being built — distribution at near-zero marginal cost into AI-native environments.
- **Evidence Limitation:** ARR has never been disclosed; third-party estimates span $8m–$22m and are too wide to cite singly. Valuation conflicts (~$40m vs ~$100m), both unconfirmed. Customer counts and the "only platform across six AI environments" claim are company-reported. Precise article URLs for several company announcements were not captured in the source notes.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/doola.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | doola — "AI Business-in-a-Box"; legal name Distributed, Inc. | Verified |
| Founded | 2020, New York; Y Combinator Summer 2020 (S20); renamed doola in 2021 after the predecessor Standups failed | Verified as reported |
| Founders | Arjun Mahadevan (CEO, about 30, Indian immigrant; UPenn Wharton maths and economics; former Dropbox **Growth Product Manager**, not a data scientist) and JP Pincheira (CTO, Chilean full-stack engineer) | Verified as reported |
| Product | LLC / C-Corp / DAO LLC formation, EIN, registered agent, US address, bank account and payments, bookkeeping, tax filing including Form 5472 for foreign owners, business analytics, Formation API and MCP | Verified as reported |
| Team | ~43, with compliance and accounting mainly in Bangalore, India; other remote roles in Latin America, Eastern Europe and the Philippines | Verified as reported |
| Funding | $13m cumulative: $3m seed (2021-11, Nexus lead), $8m Series A (2022-11, Nexus and YC Continuity among others), $1m+ strategic (2024-01, HubSpot Ventures with Codie Sanchez and Graham Stephan) — official figure | Verified as reported |
| Customers | 22,000+ founders across 175+ countries, reported cumulatively | Company claim |
| Valuation | ~$40m in a HubSpot blog framing vs ~$100m in a founder video title — conflict retained | Conflicting, unconfirmed |
| Revenue | ARR not disclosed; third-party estimates $8m–$22m; too wide to cite as a single figure | Not disclosed |

## 2. Problem & Market

A non-US founder without a US identity or Social Security number cannot easily open a US company, obtain an Employer Identification Number (EIN), open a bank account, or sign contracts without personal liability. The usual route is a lawyer plus an accountant, billed by the hour at thousands to tens of thousands of dollars, and it takes weeks.

The insight came from founder Arjun Mahadevan's own failed venture, Standups, which cost him about $30,000 by his own account. Mahadevan built the product but could not get paid without a US legal entity. doola packages that sequence into one back office. The company cites more than 50 million independent creators globally and over 400,000 new US business applications per month as market context; the latter is explicitly a 2022 official figure, not 2026 data.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | A complete formation-and-compliance workflow: register the entity, obtain an EIN, registered agent and US address, open banking and payments, then bookkeeping and tax filing |
| Published pricing | $297/year entry tier (formation, EIN, US address, registered agent, bank-account guidance); $1,999/year compliance tier including tax and bookkeeping |
| Revenue model | Subscription; recurring compliance tier is the retention engine because formation itself is one-off |
| Cost structure | Filing, EIN routing and status tracking pushed into an AI workflow, supported by a remote accounting and tax team mainly in Bangalore |
| Distribution | Formation exposed as an MCP / Formation API inside Claude, Replit, ChatGPT, Lovable, Perplexity and Vercel |

The unit of sale is a completed workflow, not a tool licence. The company monetises the step between "product shipped" and "legal entity exists," then retains the customer through recurring compliance.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Formation workflow | Filing, EIN routing and status tracking moved into an AI-driven process | Company claim |
| MCP / Formation API | Company formation callable directly from AI assistants and developer environments | Company claim |
| Integration points | Claude and Replit (2026-04-29), ChatGPT (2026-05-14), Lovable (2026-05-21), Vercel (2026-06-08); six AI environments named in total | Company claim |
| Human role | Remote accounting and tax team, mainly in Bangalore, handles compliance work and judgement | Verified as reported |
| Regulatory trust | EIN, registered agent and foreign-owner Form 5472 require accuracy; errors carry institutional consequences | Verified as necessary |

The strategic claim is that placement is the scarce asset. doola names six AI environments for its MCP and Formation API, with dated rollouts for Claude, Replit, ChatGPT, Lovable and Vercel in 2026. The formation workflow has to be installed where founders already work; model capability is secondary to regulatory trust around EINs, registered agents and foreign-owner Form 5472.

## 5. Human Capital

- Founder is a Wharton maths-and-economics graduate and former Dropbox Growth Product Manager. The "data scientist" description found in some accounts is rejected by the source notes as unsupported.
- A prior venture, Standups, failed and burned about $30,000 by the founder's own public account; that failure is described as the origin of doola's insight. The source notes explicitly reject attributing the loss to YC.
- Cofounder is a Chilean full-stack engineer.
- Team of about 43, with compliance and accounting concentrated in Bangalore — the source notes reject an earlier claim that the remote team was mainly Latin American.
- Age reporting is internally inconsistent: 21 at Dropbox, 24 on leaving, 25 founding, against a 2020 incorporation and an approximate age of 30; the profile uses "about 30" and does not reconcile the gap.

## 6. Unit Economics

> **The company has NOT disclosed ARR, gross margin, or current unit economics. The only positive statement is from the 2021 seed round and has never been updated.**

- The published prices set the range: $297/year for formation and $1,999/year for the compliance tier. Traditional legal-plus-accounting delivery is described as thousands to tens of thousands of dollars at hourly rates.
- The claimed cost structure has AI automation cost falling year over year while US compliance labour cost rises. doola's spread sits between those curves, with a lower-cost remote accounting team in Bangalore.
- At the 2021 seed round the CEO said publicly that doola was "growing profitably on its unit economics." The sources contain no other direct public statement, and the source notes explicitly decline to claim it still holds.
- Embedding in ChatGPT and Vercel brings AI-native founders to doola at near-zero marginal cost, which is the main contrast with Stripe Atlas.
- Third-party ARR estimates span $8m–$22m, a range too wide to quote as a single figure; the case records no ARR.

**Verification needed:** audited revenue and gross margin; the current unit-economics position; the share of revenue from the recurring compliance tier; the accuracy rate of EIN and Form 5472 filings; customer count by date; and whether the valuation is $40m or $100m.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **doola** | Subscription workflow inside AI assistants, plus Bangalore compliance team | Placement in six AI environments; regulatory trust |
| **Stripe Atlas** | Established formation platform | Comparable product without the same AI-native distribution |
| **Firstbase / Clerky** | Formation and incorporation tools | Compete on features; source notes say the moat is placement, not formation itself |
| **AI platform owners (OpenAI, Anthropic)** | Control the host environment | Could internalise company formation and absorb doola's distribution channel |

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Platform encapsulation | If an AI platform builds formation natively, doola's embedded distribution can be absorbed by the host | High (analytical) |
| Half-step moat | MCP and API integrations are copyable; competitors can follow within months | Medium-High (analytical) |
| Compliance accuracy | A single EIN or Form 5472 error can destroy institutional trust | High (analytical) |
| Undisclosed financials | No ARR, no current unit-economics statement, conflicting valuation | Disclosure gap |
| Founder-dependent narrative | The origin story and the "only platform" claim are company-reported | Medium (analytical) |

## 9. Strategic Insights

1. doola monetises an action every AI-native founder must take: turning a product into a legal entity. The billable step is registration, not the product.
2. Distribution can be the moat. Being callable inside six AI environments gives near-zero marginal acquisition cost and places the relationship where the founder already works.
3. Placement is a half-step lead. MCP and API integrations are replicable; the source explicitly concedes that competitors could catch up within half a year.
4. Trust is the deeper asset. EINs, registered agent duties and foreign-owner Form 5472 punish errors, which is why customers hand over the entity at all. The asset is regulatory trust rather than a feature.
5. Recurrence comes after formation. Registration is one-off; bookkeeping and tax filing sustain the subscription.

## Post-Launch Developments

> Checked on 2026-11-30 against company announcements and the source notes' correction log.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Product | Formation dashboard (as predecessor / early doola) | AI Business-in-a-Box with Formation API and MCP | Company announcements |
| Distribution | Direct web onboarding | Embedded across six AI environments, dated rollout in 2026 | Company claim |
| Funding | $12m in the original draft, corrected | $13m cumulative in official figures | Company announcements; correction log |
| Customers | 14,000+ (2026-05) | 15,000+ (2026-06-08) then 22,000+ (2026-06-24) | Company announcements |

## What Would Change My Assessment?

- Audited ARR and a current unit-economics statement would replace an eight-year-old seed-round claim with an observable business.
- A confirmed valuation resolving the ~$40m / ~$100m conflict would upgrade either figure from unconfirmed to reported.
- Evidence of a competitor embedding formation in the same environments would test the half-step-moat thesis.
- A platform owner launching native company formation would directly validate the encapsulation risk.
- A published filing-accuracy rate would confirm or undermine the regulatory-trust moat.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | YC S20 batch; legal name Distributed, Inc.; founder's Dropbox Growth Product Manager role; published pricing tiers; $13m cumulative funding; 2026 integration dates as announced |
| **Company claims** | 22,000+ customers across 175+ countries; "only company formation platform integrated across all six major AI environments"; 2021 "growing profitably on unit economics"; formation-flow description |
| **Analytical hypotheses** | Near-zero marginal acquisition cost via AI environments; placement and regulatory trust as the moat; platform encapsulation and fast-follower risks |

**Source conflicts and rejected figures (all retained):**
- **Valuation:** ~$40m (HubSpot official blog framing) versus ~$100m (founder video title, "$30,000 Failure into a $100M Business"). Both unconfirmed; neither adopted.
- **ARR:** never disclosed; third-party estimates $8m–$22m. An earlier $9m figure was deleted from the source notes for lack of any source; no single ARR is used.
- **Funding:** an earlier $12m figure was corrected to the official $13m after three company announcements and the YC ecosystem page.
- **Founder's Dropbox role:** an earlier "data analyst" description was rejected; growth product manager is the supported description.
- **Team location:** an earlier "mostly Latin America" claim was rejected; the remote compliance and accounting team is mainly in Bangalore.
- **Founding age:** 21 at Dropbox, 24 leaving, 25 founding versus 2020 incorporation and an age of about 30 — internally inconsistent, not reconciled.
- **$30,000 loss:** attributed to the Standups venture, not to YC.
- **400,000+ monthly US business applications:** explicitly a 2022 company figure, not 2026 data.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| DL001 | Founded 2020 in New York as Distributed, Inc.; YC S20; renamed doola in 2021 | Verified as reported | Unconfirmed |  | S02, S05 | 2020–2021 |
| DL002 | Arjun Mahadevan, Wharton maths/economics, former Dropbox Growth Product Manager (not data scientist); JP Pincheira CTO | Verified as reported | Unconfirmed |  | S01, S05 | 2021–2026 |
| DL003 | Predecessor Standups failed, ~$30k lost by founder's own account; not a YC loss | Company claim | Supported |  | S05 | 2021 |
| DL004 | AI Business-in-a-Box: formation, EIN, registered agent, banking, bookkeeping, tax including Form 5472, Formation API and MCP | Verified as reported | Unconfirmed |  | S01 | 2026 |
| DL005 | Published pricing: $297/year entry tier and $1,999/year compliance tier | Verified | Supported |  | S01 | 2026 |
| DL006 | $13m cumulative funding: $3m seed (2021-11), $8m Series A (2022-11), $1m+ strategic (2024-01) | Verified as reported | Unconfirmed |  | S02, S03, S05 | 2021–2024 |
| DL007 | Customer count 14,000+ (2026-05) to 15,000+ (2026-06-08) to 22,000+ (2026-06-24) | Company claim | Supported |  | S03 | 2026 |
| DL008 | 175+ countries served | Company claim | Supported |  | S03 | 2026 |
| DL009 | MCP rollout: Claude/Replit 2026-04-29, ChatGPT 2026-05-14, Lovable 2026-05-21, Vercel 2026-06-08; "only platform across six AI environments" | Company claim | Supported |  | S03 | 2026 |
| DL010 | Team ~43; compliance and accounting mainly in Bangalore | Verified as reported | Unconfirmed |  | S05 | 2026 |
| DL011 | Valuation: ~$40m versus ~$100m, both retained, unconfirmed | Verified as reported | Conflict; Unconfirmed | Verified as reported conflict, unconfirmed | S04, S05 | 2024–2026 |
| DL012 | ARR never disclosed; third-party estimates $8m–$22m; $9m estimate rejected for lack of source | Unconfirmed claim | Evidence gap; Unconfirmed | Not disclosed | S05 | 2026 |
| DL013 | 2021 seed-round statement that doola was "growing profitably on unit economics", never updated | Company claim | Supported |  | S05 | 2021 |
| DL014 | 400,000+ monthly US business applications, explicitly a 2022 company figure | Verified as reported | Unconfirmed | Verified as reported (dated) | S05 | 2022 |
| DL015 | Distribution inside AI environments gives near-zero marginal acquisition cost | Hypothesis | Supported |  | Derived | 2026-11-30 |
| DL016 | Placement and regulatory trust are the moat; platform encapsulation and fast-followers are the risks | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — doola, official website and published pricing — https://www.doola.com/ — primary-source company description of products and pricing — supports DL002, DL004, DL005
- **S02** — Y Combinator, doola company page — https://www.ycombinator.com/companies/doola — platform snapshot (batch, funding) — supports DL001, DL006
- **S03** — doola, official Formation API / MCP and funding announcements (2026), via the company blog — https://www.doola.com/blog/ — primary-source company claims; precise article URLs were not captured in the source notes — supports DL006, DL007, DL008, DL009
- **S04** — HubSpot official blog and the founder's public video title — primary/secondary source for the two conflicting valuation framings; precise article URLs were not captured in the source notes — supports DL011
- **S05** — Author's internal Chinese research notes (2026-10-09), including the four-part strategic framing, the correction log and the pre-publication review (not publicly distributed; retained for provenance) — provenance only — supports DL001, DL002, DL003, DL006, DL010, DL011, DL012, DL013, DL014

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
