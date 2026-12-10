---
title: "面壁 Pinea Pi — A Model Company Builds Hardware"
description: "How does a model company capturing value shift when it builds the hardware itself?"
---

# Mianbi Pinea Pi — A Model Company Builds Its Own Hardware

## Case Metadata

| Field | Value |
|---|---|
| Category | On-device small models · Desktop AI hardware · Model company as terminal maker |
| Company Status | Active; early-bird orders open |
| Verification Status | Needs Re-verification (prices and configurations reported; sales, B2B revenue and IPO status undisclosed or media-reported) |
| Case Created | 2026-10-26 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (no final crowdfunding figure or unit-sales count located in the supplied sources) |
| Research Question | Why does a small-model company with an upstream licensing business build and sell its own desktop AI box? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes (2026-10-26 and 2026-10-27). Non-public notes are labelled below. |

## Quick Reference

- **Company:** Mianbi Intelligence (面壁智能)
- **Industry:** On-device small models and desktop local AI hardware
- **Business Model:** B2B model plus scenario-adaptation solutions; the Pinea Pi box is a one-time-buyout entry point — no subscription disclosed
- **AI Position:** `application-delivery` — inference runs locally and the model ships inside a physical device
- **Economic Value Capture Mechanism:** `application-delivery` — a model company builds hardware to deliver its model capability as a product (see TAXONOMY §7)
- **Key Finding:** The box carries thin hardware margin and no subscription; its stated job is to let developers and terminal makers touch the model, with revenue expected from B2B solutions for phone and car makers.
- **Evidence Limitation:** No unit sales, no final crowdfunding result, no B2B pricing and no revenue share. Valuation above RMB 20bn and MiniCPM download and star counts are media-reported or company-reported. No token billing and no subscription lock describe the official position at reporting, with no public statement about future paid tiers.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/mianbi-pineapi.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Mianbi Intelligence (面壁智能), Tsinghua-linked developer of on-device small models | Verified (press) |
| CEO | Li Dahai (李大海), master's in mathematics from Peking University, founding employee of Google China, Wandoujia search, Zhihu CTO from 2018, took over Mianbi in 2023, full-time from 2024-06 | Media reported |
| Valuation | Above RMB 20bn | Media reported, not verified |
| IPO | Listed-counseling filed with the Beijing office of the CSRC on 2026-08-12; STAR Market listing planned, which would make it the first unprofitable LLM developer admitted under that standard | Media reported |
| Model assets | MiniCPM on-device series; above 50m cumulative downloads and above 150k GitHub stars as of 2026-08, company figure; installed across the Samsung Galaxy Z Fold8, Fold8 Ultra and Flip8 ranges in 2026-07 | Company claim |
| Product | Pinea Pi (松果派), announced 2026-02-04 alongside MiniCPM-o 4.5; orders opened in October 2026 | Verified (announcement and press) |
| Sales | Early-bird preorders only; no unit figure published | Verified as reported |

## 2. Problem & Market

Model vendors supply capability, while product definition and the delivery entrance usually sit with the terminal maker. Mianbi's response is to own the terminal. The source cites the autonomous-driving industry: Baidu entered a car-making joint venture that produced Jiyue, now defunct; Huawei tied itself closely to carmakers; Waymo operates its own Robotaxi service without manufacturing cars. These are three different arrangements, and the shared element is proximity to the scenario and the user.

Mianbi shifted from cloud models to on-device models in early 2024. Its density law holds that the parameter count needed for a given level of intelligence roughly halves every 3.5 months, a company judgment used to argue that terminal compute will soon be sufficient. Desktop local AI currently falls into three product routes. Development boards include the Raspberry Pi AI HAT+2 at $130 and 40 TOPS, the Jetson Orin Nano Super at $249 and 67 TOPS, and the Arduino and Qualcomm VENTUNO Q at 40 TOPS. Finished personal AI computers include Oki Home at $1,799, GhostCore at $3,499 and NVIDIA DGX Spark. The third route is the model-company node, represented by Pinea Pi. Boards and finished machines sell compute; the third route sells a device with the model already installed.

The demand evidence in the sources comes from a comparison, not from Pinea Pi. Violoop, a Shenzhen team, launched on Kickstarter on 2026-09-16, passed $1m in 20 hours, reached $1,143,837 from 1,971 backers within two days, and stood above RMB 15.92m by mid-October, with angel and Pre-A funding including Lenovo Capital. Violoop is an external desktop Agent that reads and operates the user's existing computer, whereas Pinea Pi is a local compute, model and development-workflow node. The customer, use and price band differ. The campaign shows that some users pay quickly for local AI; it offers no evidence that Pinea Pi will sell.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | Pinea Pi hardware under a one-time buyout; the larger business is B2B integrated solutions (model plus scenario adaptation) sold to phone and car makers |
| Prices | Lite $1,999 early-bird, Pro $2,999; a $30 deposit preorder is reported |
| What is NOT sold | No token billing and no subscription lock under the official position at reporting; no public statement located about future subscriptions or paid skills |
| Revenue | Not disclosed. No pricing method or revenue share published for B2B solutions or model licensing |
| Cost structure | Pro uses a Jetson AGX Orin 64GB module whose separate-market price is reported above RMB 10,000, an industry pricing reference with no official BOM teardown behind it; hardware margin cannot be compared with software margin |
| Strategic role | Box as showroom and software-hardware validation channel; revenue expected from the model shipped in phones and cars |

The structured classification in `DATASET.json` follows the Pinea Pi hardware line, which is the subject of this case: `application-delivery` position, `ai-tooling` model, `transaction-based` pricing, `human-led` operation, `individual` and `professional-firm` buyers, and a `physical-device` deliverable. The second line, B2B model plus scenario adaptation sold to phone and car makers, has a different buyer (`enterprise`) and undisclosed pricing. It is recorded in the Business Model table rather than folded into a single company-level class that would describe neither line accurately.

Media reporting from 首席智能官 on 2026-02-05 frames Pinea Pi as a market-education product, with hardware profit as a secondary goal. Li Dahai's 2026-02-04 interview with 腾讯科技 gives the company's version: the box is a starting point and a fast software-hardware validation channel. Before this, a model release left developers to handle adaptation themselves; this time hardware and adaptation arrive together. Revenue, in his account, comes from integrated solutions to phone and car makers, with the smart cockpit as the focus. His phrasing was "让未来的每一台汽车都成为私有的 Jarvis" (make every future car a private Jarvis).

The buyer's arithmetic is given in the source as a rough range. A user spending $200 to $300 a month on cloud API calls recovers a $1,999 hardware price in roughly seven to ten months, excluding electricity and maintenance. The author's note keeps this as "several months to a year" and publishes no exact figure.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| MiniCPM | On-device model series; full-duplex voice and on-device memory built into the model, tuned for this hardware | Company claim |
| Three natives | Agent-native (intent-driven; natural language rewrites hardware behavior), multimodal-native (text, vision, full-duplex voice, 48 kHz synthesis), edge-native (local inference, halo-ring privacy indicator, offline switch, no token billing, no subscription lock) | Company claim, relayed by media |
| Piny | AI companion with face and voice recognition; personal memory editable, auditable and exportable | Company claim, relayed by media |
| Lite hardware | Intel Core Ultra X7 358H, 64GB LPDDR5x, 1TB NVMe, official maximum 180 TOPS, Ubuntu 24.04 | Media reported |
| Pro hardware | Jetson AGX Orin 64GB, 275 TOPS, 1080p camera, six-microphone ring array, Ubuntu 22.04, aimed at robotics workloads | Media reported |
| Target users | Makers who command hardware by voice, AI developers replacing monthly cloud API bills, and independent professionals whose client material stays on the device | Company claim, relayed by media |
| Human role | The user sets an intent in natural language and the device orchestrates camera, microphone, skills and workflows locally | Verified as described |

The human relationship here is `human-led`: the user states the intent and the device carries out the workflow on local compute. Building the box is available to anyone who can assemble a published configuration, since Raspberry Pi sells boards, NVIDIA sells modules and whole-machine factories sell computers. Building a model tightly bound to that hardware requires four years of model work and more than two years on-device. Downloads and stars measure attention, and the case supplies no figure for paying users. The asset that resists copying is the engineering of joint model-hardware tuning together with low-cost distribution through the open-source community. This is a first-mover advantage, and whether it hardens into a moat depends on sustained developer projects on the box and terminal makers moving from testing to mass production.

## 5. Human Capital

- Li Dahai brought the combination of mathematics training, early Google China experience and a Zhihu CTO tenure to a Tsinghua-linked model lab.
- The sources give no headcount for Mianbi or for the Pinea Pi team, so no per-employee revenue or output figure can be calculated.
- The decisive human input recorded in the source is a product-definition judgment: keeping the power to define the terminal inside the model company. Li Dahai's interview supplies the operational detail that earlier model releases left adaptation to developers, and the box bundles hardware and adaptation together.
- Three user groups are named in the company framing, which assigns the commercial work to B2B sales. Box buyers are not the revenue source in that account.

## 6. Unit Economics

> **No unit sales, final crowdfunding total, gross margin, B2B pricing or revenue share has been disclosed. There is no ARR to discuss and no sales count to cite.**

- The only published price points are the $1,999 Lite early-bird price and the $2,999 Pro price, both one-time buyouts, with a $30 preorder deposit reported.
- The Pro's Jetson AGX Orin 64GB module carries a reported separate-market price above RMB 10,000. That figure comes from public module pricing experience, not an official bill of materials, so the hardware gross margin cannot be calculated from it. With no subscription fee, the recurring-revenue line is absent.
- The seven-to-ten-month payback window is an author calculation against a hypothetical $200 to $300 monthly API bill. It excludes electricity, maintenance and any resale value.
- Violoop's campaign figures are the only cash evidence in the material, and they belong to a different product. The source states this limit explicitly.
- The four acceptance metrics named for this case are preorders converted to delivery, developers sustaining projects on the box, a count distinct from cumulative model downloads, terminal makers moving from testing to mass production, and B2B plus model-licensing revenue, whose pricing and share Mianbi has not disclosed.

**Verification needed:** final crowdfunding amount and backer count, units delivered, BOM and hardware gross margin, count of active developer projects on the box, terminal customers in mass production, B2B contract terms and revenue share, and confirmation of the no-subscription position beyond the reporting date.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| Mianbi Pinea Pi | Model-company integrated node, one-time buyout | Local inference in a device; revenue expected from B2B solutions |
| Development boards | Raspberry Pi AI HAT+2 $130/40 TOPS, Jetson Orin Nano Super $249/67 TOPS, VENTUNO Q 40 TOPS | Sell components; assembly left to the buyer |
| Finished personal AI computers | Oki Home $1,799, GhostCore $3,499, NVIDIA DGX Spark | Sell finished machines |
| Violoop | External desktop Agent operating the user's existing computer | Fast funding, different customer, use and price band |
| Phone and car makers | Buyers of B2B model plus scenario adaptation | Intended volume channel for the model |

The autonomous-driving analogy compares Baidu's Jiyue joint venture, now defunct, Huawei's close carmaker ties and Waymo's self-operated Robotaxi service. These are different arrangements and the shared element is proximity to the scenario and the delivery entrance. Building a terminal gives Mianbi a point of difference and answers why the move is worth making. It leaves the separate question of whether competitors can copy it.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| No sales disclosure | Early-bird preorders only; no unit count, delivered count or final crowdfunding total published | Disclosure gap |
| Hardware margin | Pro module separate-market price above RMB 10,000 as an industry reference; no subscription revenue | Medium-High (analytical) |
| Demand proof | Violoop is a different product, so willingness to pay for this box is inferred, with no direct observation | Medium (analytical) |
| Privacy premium | The size of the population that will pay extra for data staying on the device has not been measured | Medium (analytical) |
| Hardware execution | Supply chain, inventory and channels are new disciplines for a model company; the source keeps Baidu's failed Jiyue venture as a counter-example | Medium-High (analytical) |
| Moat durability | Model capability iterates and open models can be adapted by other hardware makers; the recorded advantage is first-mover only | Medium (analytical) |
| Revenue opacity | B2B pricing method and revenue share undisclosed | Disclosure gap |
| Low volume | $1,999 is a professional and developer price band, not a consumer price | Medium (analytical) |

## 9. Strategic Insights

1. Owning the terminal moves product definition in house. Mianbi reads the autonomous-driving record as evidence that technology-only suppliers lose the delivery entrance to someone closer to the user, and it chose to hold that position itself.
2. The box works as a showroom. Its stated role is to let developers and terminal makers handle the model, with the money expected from the same model installed in phones and cars. Box margin is not the revenue source in this account.
3. One-time buyout changes the revenue shape. No token billing and no subscription lock remove a monthly charge from the user's account and remove a recurring line from Mianbi's, while the source records no public commitment about future paid skills.
4. The scarce asset is joint model-hardware tuning and open-source distribution. Assembling a configuration is available to many firms; a model bound to that hardware and a community that already knows the model name are harder to reproduce. The case records this as a first-mover advantage pending developer and terminal-maker evidence.
5. The source supplies four verifiable tests of the thesis: preorder-to-delivery conversion, sustained developer projects on the box, terminal customers reaching mass production, and disclosed B2B and licensing revenue. All four are unmet in the material reviewed.
6. The source names three adjacent openings for outside entrants: scene solutions and skill packages for local AI hardware, offline vertical tools for professions such as law and clinics, and the accessory ecosystem around the device. These depend on the box reaching developers, which the sales figures have yet to show.

## Post-Launch Developments

> **Checked:** 2026-11-30 against the sources supplied for this case. No later public figure was located for the items below.

| Area | At case creation (2026-10-26) | Current public position (2026-11-30) | Evidence |
|---|---|---|---|
| Product | Pinea Pi announced on 2026-02-04 as an edge intelligent development board; orders opened in October 2026 | Personal desktop AI node at $1,999 and $2,999, one-time buyout, local inference | S01, S02 |
| Crowdfunding | The 2026-10-25 notes report no crowdfunding platform and no sales figures; the series notes record a Kickstarter run planned through the end of October with a $30 deposit | No final campaign amount, backer count or unit total appears in the supplied sources | S01, S06, S07 |
| Pricing model | No token billing and no subscription lock under the official position at reporting | Unchanged; no paid-skills or subscription announcement located | S01, S03 |
| Revenue | B2B solutions described as the real business; no figures | No B2B pricing method or revenue share disclosed | S01, S03 |

## What Would Change My Assessment?

- A final Kickstarter result or any Pinea Pi unit-sales figure would move demand from inference to observation.
- Disclosure of B2B pricing and revenue share would make the showroom thesis testable against a stated number.
- A count of sustained developer projects on the box, together with a terminal maker moving from test to mass production, would upgrade the first-mover claim to a defensible moat claim.
- An announced subscription or paid-skills tier would change the no-subscription premise recorded here as a point-in-time official position.
- An official bill of materials would settle the hardware-margin question; the current RMB 10,000-plus figure is an industry pricing reference.
- Independent confirmation of the density law would strengthen the "why now" argument for on-device compute. The curve is currently a company judgment.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | The 2026-02-04 announcement of Pinea Pi alongside MiniCPM-o 4.5 and its development-board positioning, reported across IT之家, 搜狐, 东方财富 and 百度百科; the Lite and Pro prices and configurations reported by AING硬迹 on 2026-10-25; the Violoop campaign figures reported by 新浪财经 and other outlets; Li Dahai's career history as reported |
| **Company claims** | Valuation above RMB 20bn and IPO preparation (media-reported); MiniCPM downloads above 50m, GitHub stars above 150k and Samsung deployments (company figure); the three natives, Piny, the density law, no token billing and no subscription lock (official statements relayed); the software-hardware validation role and the smart-cockpit strategy (Li Dahai interview). The "educate the market" line is a media characterisation from 首席智能官, recorded as a claim with no official quote behind it |
| **Analytical hypotheses** | The box as a showroom for B2B revenue; first-mover advantage with moat status unproven; the seven-to-ten-month payback window; Violoop as a signal of local-AI willingness to pay; the size of the privacy-premium segment |

**Source conflicts:** the February 2026 announcement positioned Pinea Pi as an edge intelligent development board for makers and universities with a mid-year launch, while the October 2026 material presents it as a personal desktop AI node. Early reports described the device as based on Jetson AGX Orin, which is the Pro configuration; the Lite uses an Intel Core Ultra X7 358H. The series notes cite a PRNewswire item of 2026-08-26 with a Kickstarter run from late September to the end of October and a $30 deposit, while the 2026-10-25 notes say no crowdfunding platform or sales figures could be found; no final result appears in any supplied source. The no-subscription statement describes the official position at reporting, and the source notes explicitly record that no public statement about later subscriptions or paid skills was located. Wording on the listing ranges from preparing an A-share listing to a 2026-08-12 CSRC counseling filing for a STAR Market IPO. The Pro module price above RMB 10,000 is an industry pricing reference with no official BOM behind it. The seven-to-ten-month payback is an author calculation with disclosed exclusions, not a company forecast. Violoop's campaign is retained as a comparison with its limits stated, not as proof of demand for this box.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| MP001 | Pinea Pi Lite priced at $1,999 early-bird and Pro at $2,999, one-time buyout | Company claim | Supported | Company claim, media reported | S01 | 2026-10-25 |
| MP002 | Lite configuration: Intel Core Ultra X7 358H, 64GB LPDDR5x, 1TB NVMe, 180 TOPS, Ubuntu 24.04 | Third-party estimate | Unconfirmed | Media reported | S01 | 2026-10-25 |
| MP003 | Pro configuration: Jetson AGX Orin 64GB, 275 TOPS, 1080p camera, six-mic ring array, Ubuntu 22.04, robotics workloads | Third-party estimate | Unconfirmed | Media reported | S01 | 2026-10-25 |
| MP004 | Three natives: agent-native, multimodal-native with 48 kHz synthesis, edge-native with no token billing and no subscription lock | Company claim | Supported | Company claim, relayed | S01 | 2026-10-25 |
| MP005 | AI companion Piny with face and voice recognition and editable, auditable, exportable personal memory | Company claim | Supported | Company claim, relayed | S01 | 2026-10-25 |
| MP006 | Three target users: makers, AI developers replacing cloud API bills, independent professionals keeping data on device | Company claim | Supported | Company claim, relayed | S01 | 2026-10-25 |
| MP007 | Mianbi valuation above RMB 20bn and A-share IPO preparation | Third-party estimate | Unconfirmed | Media reported | S01, S07 | 2026-10-25 |
| MP008 | MiniCPM downloads above 50m and GitHub stars above 150k as of 2026-08, company figure | Company claim | Supported |  | S01 | 2026-10-25 |
| MP009 | Samsung Galaxy Z Fold8, Fold8 Ultra and Flip8 ranges equipped with MiniCPM in 2026-07 | Company claim | Supported | Company claim, media relayed | S01 | 2026-10-25 |
| MP010 | Li Dahai career: Peking University mathematics, Google China founding employee, Wandoujia, Zhihu CTO from 2018, Mianbi CEO 2023, full-time 2024-06 | Third-party estimate | Unconfirmed | Media reported | S01 | 2026-10-25 |
| MP011 | Density law: parameters for a given intelligence level halve about every 3.5 months | Company claim | Supported | Company judgment | S01 | 2026-10-25 |
| MP012 | Pinea Pi announced 2026-02-04 alongside MiniCPM-o 4.5 as an edge intelligent development board for makers and universities, mid-year launch planned | Verified | Supported | Verified, syndicated event reporting (S02 aggregates independent outlets on one announcement) | S02 | 2026-02-04 |
| MP013 | Positioning drift from development board in February to personal desktop AI node in October | Verified | Supported | Verified, two-period comparison; S09 confirms the later current-state positioning only | S01, S02, S09 | 2026-12-02 |
| MP014 | Early reports saying the device is based on Jetson AGX Orin refer to the Pro; Lite uses Intel Core Ultra X7 358H | Verified | Supported | Verified, two-source reconciliation | S01, S02 | 2026-10-25 |
| MP015 | Kickstarter run from late September to end of October 2026 with a $30 deposit preorder, versus no crowdfunding platform found on 2026-10-25 | Unconfirmed claim | Conflict | Source conflict, both retained (reclassified v2.4.0) | S06, S01 | 2026-10-25 |
| MP016 | No Pinea Pi unit sales or final crowdfunding figure found; author declines to estimate | Verified as reported | Evidence gap; Unconfirmed | Verified as reported disclosure gap | S01 | 2026-10-25 |
| MP017 | Pinea Pi described as a market-education product, with hardware profit secondary | Third-party estimate | Unconfirmed | Media characterisation | S05 | 2026-02-05 |
| MP018 | Box as a starting point and software-hardware validation channel; real revenue in B2B model plus scenario adaptation for phone and car makers, focused on smart cockpit | Company claim | Supported | Company claim, first-hand interview | S03 | 2026-02-04 |
| MP019 | No public statement about future subscription fees or paid skills located | Verified as reported | Evidence gap; Unconfirmed | Verified as reported disclosure gap | S01, S03 | 2026-02-04 |
| MP020 | Pro Jetson module separate-market price above RMB 10,000 | Third-party estimate | Unconfirmed | Industry pricing reference, not official BOM | S01 | 2026-10-25 |
| MP021 | Payback of roughly seven to ten months against a $200 to $300 monthly API bill, excluding electricity and maintenance | Hypothesis | Supported | Derived calculation | Derived | 2026-10-26 |
| MP022 | Violoop campaign: 2026-09-16 Kickstarter launch, $1m in 20 hours, $1,143,837 from 1,971 backers in two days, above RMB 15.92m by mid-October, angel and Pre-A including Lenovo Capital | Third-party estimate | Unconfirmed | Media reported | S04 | 2026-10-15 |
| MP023 | Violoop is an external desktop Agent with a different customer, use and price band, so it cannot prove Pinea Pi demand | Hypothesis | Supported | Analytical, author's stated limit | Derived | 2026-10-26 |
| MP024 | Three routes in desktop local AI: boards, finished personal AI computers, model-company integrated node | Third-party estimate | Unconfirmed | Media reported synthesis | S01, S07 | 2026-10-25 |
| MP025 | Autonomous-driving comparison: Baidu Jiyue joint venture now defunct, Huawei tied to carmakers, Waymo self-operated Robotaxi | Hypothesis | Supported | Analytical comparison, internal notes only; no public source (reclassified v2.4.8) | S07 | 2026-10-26 |
| MP026 | Box as a showroom whose value lies in the B2B model business, with revenue expected from phones and cars | Hypothesis | Supported |  | Derived | 2026-11-30 |
| MP027 | Model-hardware tuning plus open-source distribution is a first-mover advantage; moat status depends on developer projects and terminal-maker mass production | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — AING硬迹, WeChat publication, report on Pinea Pi — 2026-10-25 — media report relaying official statements; prices, configurations, three natives, Piny, target users, valuation, MiniCPM figures, Li Dahai career, density law and route structure — supports MP001–MP011, MP013, MP014, MP016, MP020, MP024
- **S02** — IT之家, with 搜狐, 东方财富 and 百度百科 reporting the same announcement — 2026-02-04 — third-party reporting on the Pinea Pi and MiniCPM-o 4.5 announcement — supports MP012, MP013, MP014
- **S03** — 腾讯科技 interview with Li Dahai — 2026-02-04 — first-hand interview transcription relayed by the source notes — supports MP018, MP019
- **S04** — 新浪财经, with 人人都是产品经理 and a 知乎专栏 item, on the Violoop Kickstarter campaign — 2026-10-15 — media report on crowdfunding figures — supports MP022
- **S05** — 首席智能官, WeChat publication — 2026-02-05 — media characterisation of Pinea Pi's market-education role — supports MP017
- **S06** — PRNewswire item cited in the author's series notes — 2026-08-26 — company press distribution cited for pricing, preorder deposit and planned Kickstarter window — supports MP015
- **S07** — Author's internal Chinese research notes, including the four-part strategic framing and the model-company-hardware series file (2026-10-26 and 2026-10-27; not publicly distributed; retained for provenance) — provenance only — supports MP007, MP023, MP024, MP025, MP026, MP027
- **S08** — ModelBest (面壁智能) official site, corporate and MiniCPM facts — https://www.modelbest.cn/ — checked 2026-12-02 — primary-source company site; use for company-level background only, not for Pinea Pi hardware claims — supports MP001–MP011 (company-level background)
- **S09** — Xinhuanet report on the 2026-07-19 WAIC forum, MiniCPM5-2B launch, 38 million downloads as of 2026-06-30 and a named Li Dahai quote — http://www.xinhuanet.com/auto/20260719/bcf02346528a4cf0873587c164e8fa7e/c.html — 2026-07-19 — state-media reporting; post-dates most declaration dates, use for current-state evidence only — supports MP013

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
