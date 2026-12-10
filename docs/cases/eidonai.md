---
title: "EidonAI — Selling data to robot labs, then running out of cash"
description: "Why did a robotics-data vendor close while the robot labs kept raising?"
---

# EidonAI — Selling Water to Gold Miners: A Shutdown Case

## Case Metadata

| Field | Value |
|---|---|
| Category | Robotics training data · Crowdsourced wearable collection · Shutdown case |
| Company Status | Defunct — shut down 2026-09 |
| Verification Status | Needs Re-verification (founder primary account plus press; the full cost stack comes from a single first-person post) |
| Case Created | 2026-10-26 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (shutdown, seed round and product figures corroborated; cost stack and buyer-count estimate are founder-reported) |
| Research Question | Why did a company selling into a genuine robotics data bottleneck fail within a year of its seed round? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes, v1.1 (2026-10-26). Non-public notes are labelled below. |

## Quick Reference

- **Company:** EidonAI
- **Industry:** Robotics and embodied-AI training data
- **Business Model:** `usage-based-platform` — batches of video and motion data metered by the hour (see TAXONOMY §2)
- **AI Position:** `data-infrastructure` — its output was an input to other companies' model training (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `knowledge-data-infrastructure` — the recorded human demonstration data was the asset, and the buyer was a robotics lab (see TAXONOMY §7)
- **Key Finding:** The case illustrates the operational and commercial challenges of building a hardware-enabled robotics data collection business under uncertain demand, high upfront costs, and reported price compression.
- **Evidence Limitation:** The shutdown narrative and cost stack come from one first-person founder post. Pricing and the $2–5/hour price collapse are reported by a competitor founder. No audited accounts were located.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/eidonai.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | EidonAI — crowdsourced robotics training data, United States | Verified (press + founder account) |
| Founder | Sam Padilla, co-founder and CEO; software background | Verified (founder account + press) |
| Origin | Early 2024: gamified multimodal data app where users submitted images and video for incentives | Verified as reported |
| Pivot | Early 2025: narrowed to robotics data only | Verified as reported |
| Funding | $3.5m seed, 2024-11, led by Framework Ventures | Verified |
| Products | Eidon Tracker (IMU wearable, 7-DoF arm tracking plus egocentric video); Eidon Glove (16-DoF data glove) | Verified as reported |
| Collectors | More than 50 across multiple countries | Verified as reported |
| Status | Shutdown announced 2026-09-23; two years of technology and datasets open-sourced | Verified (primary) |

## 2. Problem & Market

Robotics and embodied-AI teams need large volumes of recordings of human hands performing everyday tasks. Their own labs can collect the data, but slowly, at high cost, and in a narrow set of scenarios. EidonAI proposed to crowdsource it: mail a wearable to volunteers worldwide, have them record household tasks, then bundle the video with arm-motion trajectories and sell the result by the hour to robot-training teams.

The founder estimated that only 20–50 people worldwide could approve a million-dollar data purchase, too few to reach by advertising. Generic first-person video was plentiful. A competitor founder put the bulk price of undifferentiated egocentric video at $2–5 per hour against a production cost of $5–20 per hour, and major buyers began building their own collection pipelines. EidonAI's own numbers show the squeeze: collectors took about 10% of the sale price, five months of work produced roughly 3,000 hours, and one customer asked for 3,000 hours a month, a rate the company could not reach.

## 3. Business Model

| Element | Detail |
|---|---|
| What was sold | Bundles of egocentric video plus arm-motion trajectories, metered by the hour |
| Pricing | $60/hour for video plus arm tracking in 1,000-hour batches; up to $100/hour for data including finger motion |
| Cost structure | Collector pay (about 10% of sale price), hardware bill of materials, breakage and replacement, tariffs and assembly, quality control, and re-recording of unusable takes — all incurred before the data was sold |
| Buyer | Robotics and embodied-AI training teams; the founder estimated only 20–50 decision makers globally could approve million-dollar purchases |
| Delivery model | Wearable devices posted to collectors; recordings uploaded, packaged and sold |
| What was NOT sold | Simulation, evaluation or model training — only raw recorded data |

The decisive structural feature is the order of cash flows. Software has near-zero marginal cost after the code is written. Here, hardware, recruiting, collection and quality control all had to be paid for before anything could be offered for sale, while the price of the asset was falling.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Eidon Tracker | IMU wearable, 7 degrees of freedom of arm tracking, plus a phone-mounted first-person camera | Verified as reported |
| Eidon Glove | 16-DoF data glove for finger tracking; not the product the company scaled | Verified as reported |
| Crowd collectors | More than 50 volunteers recording household tasks in their own homes | Verified as reported |
| Packaging | Video and arm-trajectory data sold as paired batches | Verified as reported |
| Customer-side AI | The buyer trained robots on the data; the value was created downstream, in someone else's model | Verified as structural role |
| Human judgement | The founders chose the hardware form factor and the collection scenarios; that choice proved irreversible | Verified (founder admission) |

The hardware fixed the shape of the data. If a raw sensor reading was not stored at collection time, it could not be reconstructed later; changing the scheme meant rebuilding devices and retraining collectors. The founder's own conclusion: "If we had bet on finger-tracking gloves, Eidon might still be here." The source records this as the founder's counterfactual judgement, not a verified finding.

## 5. Human Capital

- A software-background founder building a hardware-and-logistics business — the mismatch shows up in the tariff, assembly and breakage lines of the cost stack.
- More than 50 collectors across multiple countries, coordinated remotely; each device failure had a different cause, which the founder described using the Anna Karenina principle: working devices all work alike, each broken device breaks in its own way.
- No headcount-efficiency multiple is calculated. The collector base was a per-hour cost, not a scalable engineering team, and no audited accounts were located.
- The key human decision was a product-scope choice at the start: arm tracking rather than finger tracking. It could not be reversed after devices shipped.

## 6. Unit Economics

> **No audited accounts were located. The cost stack and the buyer-count estimate are founder-reported; the $2–5/hour market price is a competitor founder's figure.**

- Selling price: $60/hour for video plus arm tracking; up to $100/hour with finger motion.
- Collector pay: about 10% of the sale price (founder's account).
- Remaining stack: hardware, breakage and replacement, tariffs, assembly, quality control and re-recording losses — all before sale.
- Market price for undifferentiated first-person video: $2–5/hour against a production cost of $5–20/hour, i.e. inverted (competitor founder, 2026-07-07).
- Volume: roughly 3,000 hours collected in five months, half video-only and half sensor-paired. A customer wanted 3,000 hours per month — a scale the company could not reach.
- Open-sourced at shutdown: 1,274 paired hours, 13,451 clips, about 9 TB, 27 contributors. Data described as 67.5% laundry folding.
- The founder put the window for an independent collection company at one to three years: a third party's role is to start a customer's data loop, after which the customer collects in-house or deploys robots that generate their own data.
- $3.5m of seed capital funded hardware, collection and logistics — a cost structure that could not shrink with revenue.

**Verification needed:** audited cost per delivered hour; the share of takes rejected in quality control; customer contracts and actual realised price; the primary source for the 20–50 buyer estimate; and retention of the open-sourced datasets.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **EidonAI** | Crowdsourced wearable collection, sold by the hour | An external starter for other companies' data loops |
| **Figure AI (Index)** | In-house collection app; 44,000 weekly active contributors, 16m clips, over $1bn planned for data and compute over 12 months | The buyer became its own supplier |
| **Flikforge and other vendors** | Competing egocentric video supply | Pushed bulk price into the $2–5/hour band |
| **Robot deployment data** | Data generated by robots already in service | Removes the need for third-party demonstrations over time |
| **Chinese data-service firms** | 15 firms raised about ¥4.47bn in one year; JD.com mobilised up to 600,000 crowdworkers | Shows the same bottleneck attracting large, well-funded supply |

The price of generic egocentric video fell from EidonAI's quoted $60–100/hour to a bulk $2–5/hour, under the $5–20/hour production cost. The buyer also became its own supplier: Figure AI's Index had 44,000 weekly active contributors uploading clips.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Pre-financed costs | Hardware, collection and QA paid before any sale | Realised |
| Tiny buyer pool | 20–50 people able to approve million-dollar purchases (founder estimate) | Realised — unconfirmed estimate |
| Commodity price collapse | $2–5/hour bulk price against $5–20/hour cost | Realised (competitor figure) |
| Irreversible hardware choice | Data format fixed at collection; no finger tracking | Realised |
| Buyer vertically integrating | Figure AI's Index in-house collection | Realised |
| Scale mismatch | Customer wanted 3,000 hours/month; five months produced 3,000 hours | Realised |
| Claim hygiene | Cost stack and buyer count from one founder post; no audited accounts | Disclosure gap |

## 9. Strategic Insights

1. **A real shortage left no room for a middleman.** The founder estimated only 20–50 people worldwide could approve a million-dollar data purchase, and major buyers such as Figure AI were building their own collection pipelines. EidonAI sold raw data to a buyer pool too small to reach by advertising and able to supply itself.
2. **Raw data has a ceiling set by the commodity price.** The source describes an exit into simulation, evaluation and model training, where the company would sell a finished result instead of hours of footage. With generic video at $2–5/hour, an input-only product cannot hold the $60–100/hour quote.
3. **Count the people who can sign.** The founder estimated 20–50 decision makers worldwide, a pool too small for advertising. Sales would have to run on relationships, which changes both the go-to-market and the funding plan.
4. **Costs came before revenue.** Hardware, collection and quality control had to be paid for months before a batch could be sold, while the market price fell. Each additional hour of data widened the gap.
5. **The Tracker locked in the product scope.** Collectors' devices recorded arm motion but not finger joints. Missing sensor channels could not be added later without new hardware and retrained collectors.

## Post-Launch Developments

> **Checked:** 2026-11-30 against the founder's X post, DeepTech reporting, Flikforge's price note and Figure AI's Index announcement.

| Area | At launch | Current public record | Evidence |
|---|---|---|---|
| Strategy | Gamified multimodal data app | Narrowed to robotics data in early 2025 | Press citing founder account |
| Funding | $3.5m seed, 2024-11 | No further round located | Press |
| Product | Wearable tracker and glove | Shut down 2026-09; two years of technology and datasets open-sourced | Founder X post, 2026-09-23 |
| Market price | $60–100/hour quoted | $2–5/hour for generic egocentric video | Flikforge founder, 2026-07-07 |
| Buyer behaviour | Purchased from third parties | Figure AI builds its own collection via Index | Figure AI announcement |

## What Would Change My Assessment?

- **Audited unit costs showing a positive margin at $60/hour** would overturn the cost-inversion finding.
- **Evidence that the 20–50 buyer estimate was too low** would change the assessment of the addressable market.
- **Signed contracts at the quoted $60–100/hour** would show the paired sensor product was differentiated from generic video.
- **A finger-tracking product that reached commercial scale** would test the founder's own counterfactual about the hardware decision.
- **Revenue from simulation or evaluation services** would indicate the company had moved from raw material to results.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | $3.5m seed led by Framework Ventures (2024-11); roughly 3,000 hours in five months; open-sourced dataset size; shutdown announced 2026-09-23; Figure AI's Index scale — each corroborated between the founder account and press, or from a company announcement |
| **Company claims** | The full cost stack and the 10% collector share; "if we had bet on gloves, Eidon might still be here"; the 1–3 year window; the 20–50 decision-maker estimate |
| **Analytical hypotheses** | Pre-financed costs plus a falling asset price make volume destructive; raw data cannot be a moat without an exclusive collection scenario; the buyer's own supply closes the window |

**Source conflicts and rejected claims (retained, not reconciled):**

- **Quoted price versus market price** — the company quoted $60–100/hour, while a competitor founder put generic egocentric video at $2–5/hour. These are different product definitions, not a single contradictory number; both are kept.
- **Buyer count** — 20–50 decision makers is a founder interview estimate, not a measured market size.
- **Cost stack** — reported in one first-person post and reproduced by press; no independent cost document was located.
- **Seed round** — $3.5m only; an older "over $100m" figure in the author's earlier working notes was discarded as an error, not carried forward.
- **Undisclosed items** — CTO / co-founder names beyond Padilla; audited revenue and margin; customer contract values. None is estimated.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| EI001 | Shutdown announced 2026-09-23 by co-founder Sam Padilla on X | Company claim | Supported | Company claim (founder X post; no independent corroboration; reclassified v2.4.8) | S01 | 2026-09-23 |
| EI002 | $3.5m seed round, 2024-11, led by Framework Ventures | Verified as reported | Supported |  | S02 | 2024-11 |
| EI003 | Timeline: gamified data app (early 2024) → seed (2024-11) → robotics-data pivot (early 2025) | Verified as reported | Unconfirmed |  | S02 | 2026-10-26 |
| EI004 | Eidon Tracker: IMU wearable, 7-DoF arm tracking plus egocentric video; Eidon Glove 16-DoF | Verified as reported | Unconfirmed |  | S02 | 2026-10-26 |
| EI005 | More than 50 collectors across multiple countries | Verified as reported | Unconfirmed |  | S01 / S02 | 2026-09-23 |
| EI006 | About 3,000 hours collected in five months, half video-only and half sensor-paired | Company claim | Supported | Founder account, media relayed (reclassified v2.4.0) | S01 / S02 | 2026-09-23 |
| EI007 | Open-sourced 1,274 paired hours, 13,451 clips, about 9 TB, 27 contributors | Company claim | Supported | Founder account, media relayed (reclassified v2.4.0) | S01 / S02 | 2026-09-23 |
| EI008 | Pricing $60/hour for video plus arm tracking in 1,000-hour batches; up to $100/hour with finger motion | Company claim | Supported | Founder account (reclassified v2.4.0) | S01 | 2026-09-23 |
| EI009 | Collector pay about 10% of sale price | Company claim | Supported | Company claim (founder accounting) | S01 | 2026-09-23 |
| EI010 | Cost stack of hardware, breakage, tariffs, assembly, QA and re-recording, all before sale | Company claim | Supported | Company claim (founder accounting) | S01 | 2026-09-23 |
| EI011 | Generic egocentric video at $2–5/hour against $5–20/hour production cost | Third-party estimate | Supported | Competitor founder account (reclassified v2.4.0) | S03 | 2026-07-07 |
| EI012 | Hardware fixed data format; unstored sensor readings unrecoverable; Tracker cannot capture finger joints | Company claim | Supported | Verified (founder admission) | S01 | 2026-09-23 |
| EI013 | "If we had bet on finger-tracking gloves, Eidon might still be here" | Company claim | Supported | Founder statement (counterfactual) | S01 | 2026-09-23 |
| EI014 | 20–50 global decision makers able to approve million-dollar data purchases | Company claim | Supported | Company claim (founder estimate) | S05 | 2026-10 |
| EI015 | Figure AI Index: 44,000 weekly active contributors, 16m clips, over $1bn in data and compute over 12 months | Verified as reported | Unconfirmed | Verified as reported (company announcement via press) | S04 | 2026-10-26 |
| EI016 | 67.5% of open-sourced paired data is laundry folding | Verified as reported | Unconfirmed |  | S02 | 2026-10-26 |
| EI017 | One-to-three-year window for independent data-collection companies | Company claim | Supported | Company claim (founder judgement) | S01 / S02 | 2026-09-23 |
| EI018 | Scale paradox: customer wanted 3,000 hours/month; five months produced about 3,000 hours | Company claim | Supported | Company claim (founder accounting) | S01 | 2026-09-23 |
| EI019 | Anna Karenina principle used by founder to describe device failures | Company claim | Supported | Founder statement (analogy); verifies the utterance only (reclassified v2.4.8) | S01 | 2026-09-23 |
| EI020 | 15 Chinese data-service firms raised about ¥4.47bn in one year; JD.com mobilised up to 600,000 crowdworkers | Verified as reported | Unconfirmed | Verified as reported sector context | S06 | 2026-10-26 |
| EI021 | Pre-financed costs plus a falling asset price make additional volume destructive | Hypothesis | Supported |  | Derived | 2026-11-30 |
| EI022 | Recorded data is a moat only when the collection scenario is exclusive | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Sam Padilla (@theSamPadilla), X post announcing the shutdown and publishing the cost breakdown — published 2026-09-23 — primary-source founder account — supports EI001, EI005, EI006, EI007, EI008, EI009, EI010, EI012, EI013, EI017, EI018, EI019
- **S02** — DeepTech and related press reports on the seed round, product line and dataset — checked 2026-10-26 — third-party reporting citing the founder account — supports EI002, EI003, EI004, EI005, EI006, EI007, EI015, EI016, EI017
- **S03** — Jeff Allen (Flikforge), post on the egocentric-video price collapse — published 2026-07-07 — primary-source competitor account — supports EI011
- **S04** — Figure AI, "Introducing Index" announcement — published 2026 — primary-source company announcement, accessed via press — supports EI015
- **S05** — Toutiao and related interview reporting of the founder's buyer-count estimate — published 2026-10 — third-party reporting — supports EI014
- **S06** — The Paper and related sector reporting on Chinese data-service funding and JD.com collection — published 2026 — third-party reporting — supports EI020
- **S07** — Author's internal Chinese research notes, v1.1 (2026-10-26), including the source table, the discarded seed figure and the four-part strategic framing (not publicly distributed; retained for provenance) — provenance only

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
