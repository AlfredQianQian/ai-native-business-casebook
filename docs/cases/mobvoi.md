---
title: "Mobvoi (出门问问) — An AI Hardware Pivot Priced Against the White-Label Floor"
description: "What happens to a model company hardware business when the device margin collapses to clear old stock?"
---

# Mobvoi (出门问问): An AI Hardware Pivot Priced Against the White-Label Floor

## Case Metadata

| Field | Value |
|---|---|
| Category | AI smart hardware (AI recording devices) · Enterprise AI collaboration software · Listed AI company in a business-structure transition |
| Company Status | Active; listed on the HKEX Main Board (02438) since 2024-04-24; H1 2026 revenue -56.0% with a net loss of RMB 49.6m, cash of RMB 160.8m and no material contingent liabilities disclosed |
| Verification Status | Current for H1 2026 and FY2025 financial figures (read from the HKEX announcements and the 2026 interim report); Needs Re-verification for product-level economics (TicNote unit sales, subscription revenue, hardware margin excluding end-of-life clearance are not published) |
| Case Created | 2026-12-01 |
| Case Created (Casebook entry) | 2026-12-01 |
| Case Updated | 2026-12-01 |
| Sources Last Checked | 2026-12-01 (HKEX filings verified page by page; market data and press reports checked the same day) |
| Research Question | What does a listed AI company's own segment note say about the economics of its hardware business once end-of-life inventory clearance has driven the segment gross margin to 1.3%, and can a hardware-plus-subscription model hold pricing power when a white-label copy of the same device sells for a fifth of the branded price? |
| Method | Structured with the Evidence Standard from [Business & Investment Intelligence](https://github.com/AlfredQianQian/Business-Investment-Intelligence). |
| Provenance | Converted from the author's Chinese research notes (2026-12-01) and rebuilt from the company's HKEX filings for the six months ended 2026-06-30. Non-public notes are labelled below. |

## Quick Reference

- **Company:** Mobvoi Inc. (出门问问有限公司), HKEX 02438, incorporated in the Cayman Islands 2012-08-31, China headquarters in Nanjing
- **Industry:** AI recording hardware and enterprise AI collaboration software
- **Business Model:** `ai-enabled-service`. An existing product business (consumer AI devices plus enterprise AI software) in which AI changes delivery economics; the two lines are recorded separately in §3 because they behave differently
- **AI Position:** `application-delivery`. The customer buys the artefact the model produces: a physical recorder, its transcript and summary, or the CodeBanana workspace where agents execute (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `application-delivery`. Money is made by shipping a device and running the software attached to it, rather than licensing a model or selling metered inference (see TAXONOMY §7)
- **Key Finding:** The 1.3% hardware gross margin reflects clearance of discontinued products, whose economics the published segment note does not separate from TicNote's. The filing identifies end-of-life inventory sold below original selling prices as the reason for the hardware margin decline. Software revenue recognised over time also fell from RMB 51.3m to RMB 36.0m.
- **Evidence Limitation:** No TicNote unit sales, no subscription or ARR line, no member counts, no split of hardware revenue between clearance stock and the current line, and no product-level gross margin. The 1.3% cannot be attributed to TicNote. H1 2026 accounts were reviewed by the audit committee and were neither audited nor reviewed by the external auditor. A prior-year comparative in the profit warning conflicts with the interim accounts (see §10).
- **Last Source Check:** 2026-12-01
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/mobvoi.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Mobvoi Inc. (出门问问有限公司), a Cayman holding company operating AI software solutions and AI smart devices; listed on the HKEX Main Board 2024-04-24 | Verified (filings) |
| Founder and control | Dr Li Zhifei (李志飞), chairman and chief executive, formerly a Google scientist; Mobvoi AGI Limited held 24.27% at 2026-06-30, and the concert arrangement among Li Zhifei, Li Yuanyuan and Lei Xin gave the parties deemed interests of 27.51% to 28.05% | Verified (interim report) |
| Founded | 2012-08-31, Cayman Islands; China headquarters moved to Nanjing | Verified (filings) |
| Reporting lines | AI software solutions (content generation, full-stack enterprise AI, and from 2026-04 the CodeBanana collaboration platform) and AI hardware (smart devices and accessories) | Verified (filings) |
| Prior earnings | FY2024 revenue RMB 390.3m with a RMB 721.5m loss, of which RMB 480.5m was the fair-value change on redeemable preferred shares; FY2025 revenue RMB 323.0m with a RMB 68.9m loss | Verified (filings) |
| Team | 138 full-time employees in mainland China and Hong Kong at 2026-06-30, against 183 at 2025-06-30 and 150 at 2025-12-31 | Verified (filings) |
| Auditor | KPMG, unmodified opinion on the FY2025 accounts dated 2026-03-27; the H1 2026 interim figures were reviewed by the audit committee and were neither audited nor reviewed by the external auditor | Verified (filings) |
| Product matrix | TicNote recording card, TicNote Pods (independent 4G module, recordings uploaded to the cloud in real time), TicNote Watch launched 2026-06, TicNote Cloud collaboration platform, Shadow AI agent, CodeBanana enterprise platform, plus a WeCom co-branded edition launched 2026-07 | Verified (announcement) |

## 2. Problem & Market

The recording card captures conversations away from a screen, such as meetings without a laptop, client interviews and discussions while walking. Online meeting assistants summarise Zoom, Teams and Feishu calls at no additional charge. They do not capture a room where nobody opened a meeting app.

Two constraints shape monetisation. The recording function is available in low-priced hardware: a reporter visiting Huaqiangbei in September 2025 found round simplified cards at RMB 120 to 150 and card-form clones at RMB 300 to 500, with the round units offering translation and live transcription in the app. Ecosystem owners also subsidise transcription: DingTalk's A1 shipped with 1,000 free minutes and 10GB of cloud storage, Anker's Feishu recording bean with six months of 1,200 minutes a month, and iFlytek's card with a year.

QYResearch figures cited in 时代周报 put the global AI audio tools market at about RMB 9.3bn in 2024, rising to about RMB 18.9bn by 2031 at roughly 10% a year. In a 2025-09 时代周报 article, Mobvoi's hardware vice president illustrated the opportunity with 500,000 units a year at RMB 1,000 each, or RMB 500m, about 5% of a RMB 10bn market. This is a scenario he offered, not a forecast or a measured ceiling. Plaud reported roughly one million units sold over two years at that time; the USD 100m figure reported later is software subscription ARR, a different measure.

CodeBanana sells into group customers whose purchasing decisions run long, which the company cited for the revenue shortfall alongside the fact that its new products are still in market development. Software revenue recognised over time fell from RMB 51.284m to RMB 36.012m. The recognition schedule alone does not establish whether this is recurring revenue or staged delivery.

## 3. Business Model

| Element | Detail |
|---|---|
| What is sold | Two lines. AI software solutions: content generation tools, full-stack enterprise AI solutions, and from April 2026 the CodeBanana enterprise collaboration platform. AI hardware: TicNote recording card, Pods and Watch, sold as one matrix |
| Buyer | Software: enterprise customers and individual creators. Hardware: individual professionals and small teams, sold direct and through joint editions |
| Pricing | Hardware is a one-time purchase; the card launched in China in June 2025 at RMB 999 and the WeCom co-branded edition at RMB 699. Software is contracted enterprise work plus legacy AIGC tool access. No metered or per-minute pricing scheme is disclosed |
| Delivery | Devices through distributors and e-commerce; software through direct enterprise sales and platform partners, with an ecosystem route through WeCom |
| Commitment | The co-branded edition is reported to carry more than 32 hours of continuous recording. Beyond a RMB 1.511m warranty provision, no service-level or volume commitment is published |
| Revenue timing | Hardware is 100% recognised at a point in time. RMB 36.012m of RMB 78.654m group revenue is software revenue recognised over time; this timing does not establish recurring subscriptions |

The hardware line is a device sale with a software attachment; the software line is contract revenue with a platform being built behind it. The primary tag in the Quick Reference follows the combination. CodeBanana alone would fit `ai-tooling`; the TicNote card alone is a one-time device sale with no disclosed subscription.

The structured classification in `DATASET.json` follows the combined TicNote and CodeBanana business: `application-delivery` position, `ai-enabled-service` model, `human-led` operation, `transaction-based` pricing, `individual` and `enterprise` buyers, and a `physical-device` deliverable, with `application-delivery` as the value capture mechanism. `transaction-based` has a scope limitation because 45.8% of group revenue is recognised over time and the software line is contracted rather than metered. The hardware line central to the company's strategy is priced as a one-time purchase, and the company publishes no metered or per-minute pricing scheme. `physical-device` also omits the enterprise platform. These scope limitations remain explicit because the controlled vocabulary has no single tag covering both lines.

## 4. AI Architecture (Division of Labor)

| Layer | Claimed capability | Status |
|---|---|---|
| Capture | TicNote recording card in a thin portable form; Pods with an independent 4G module that streams recordings to the cloud for processing; Watch adds exercise, sleep and health functions | Verified (announcement) for product form; prices are media reported |
| Understanding | Shadow AI and TicNote Cloud turn recordings into transcripts, summaries, mind maps and to-do lists, and accumulate them as traceable organisational assets | Verified (announcement) as product description |
| Organisation | CodeBanana, released 2026-04, uses the project as the unit of AI collaboration and integrates group chat, files, project context and agent execution in one workspace; selected for 36Kr's 2026 AI scenario-penetration case list in 2026-05 | Verified (announcement) |
| Distribution | WeCom co-branded edition launched 2026-07; MCP opened in November 2026 and connected to Tencent WorkBuddy and Baidu Wenku's 库库AI, so recordings, transcripts and meeting minutes become context an external agent can retrieve | Company claim, media reported |
| Back office | The company states that AI is applied across its own working flow, and gives this as the reason research and development staff costs fell | Company claim, in the filing |
| Human role | The user decides what is recorded, reviews the transcript and the agent's output, and remains the party to the work | Verified as described |

The device captures audio, the cloud processes it, and CodeBanana executes tasks. The relationship is `human-led`: the user sets the intent, reviews the output and owns the conclusion. The disclosure does not describe the agent taking an unsupervised action with consequences, and the company describes CodeBanana as people directing agents in parallel.

The company also attributes a 29.0% fall in research and development spending to AI applied in its own workflow. This explanation is a company statement about its cost line, distinct from the product capabilities it announces.

## 5. Human Capital

- 138 full-time employees at 2026-06-30, down 24.6% year on year, from 183 at 2025-06-30 and 222 at 2024-12-31. Total staff cost including director emoluments was RMB 32.7m for the half against RMB 41.9m a year earlier.
- Revenue per period-end employee was about RMB 570,000 for the half, against RMB 977,000 in H1 2025. Headcount fell 24.6%, less than the 56.0% revenue decline.
- Administrative expenses rose 16.7%. The company attributes the rise to non-cash share-based payments, which increased from RMB 1.490m to RMB 4.878m, and describes administrative expenses excluding them as broadly flat. Deducting the total group share-based charge from administrative expenses gives RMB 10.393m against RMB 11.597m, a 10.4% decrease; the filing does not provide the expense-line allocation of that charge.
- Mobvoi AGI Limited holds 24.27%. The three-party concert arrangement gives its participants deemed interests of 27.51% to 28.05%. Li Zhifei also holds the chairman and chief executive roles, which the board explains as a deliberate deviation from the Corporate Governance Code.
- Li Zhifei and Li Yuanyuan each hold options over 14,867,279 shares, of which 6,852,778 lapsed unexercised on 2025-11-01.
- The founder's stated emphasis moved within a year. At the 2025 interim results he described Mobvoi as a software company, said more than 70% of investment sat in software and called hardware "the application carrier". By the 2026 interim results the hardware line was described as the entry point for deploying AI agents, with the WeCom edition extending its distribution into enterprise collaboration.

## 6. Unit Economics

> The company does not disclose TicNote unit sales, subscription or ARR revenue, member counts, average selling price, the revenue split between end-of-life clearance stock and the current TicNote line, or any gross margin for TicNote itself. The hardware figures below are segment aggregates covering current and discontinued products.

| Measure | H1 2026 | H1 2025 | Change |
|---|---|---|---|
| Revenue (RMB'000) | 78,654 | 178,914 | -56.0% |
| AI software solutions | 42,483 | 80,640 | -47.3% |
| AI hardware | 36,171 | 98,274 | -63.2% |
| Gross profit | 36,639 | 106,296 | -65.5% |
| Group gross margin | 46.6% | 59.4% | -12.8pp |
| AI software segment gross profit | 36,163 | 77,668 | -53.4% |
| AI hardware segment gross profit | 476 | 28,628 | -98.3% |
| AI software segment gross margin (derived) | 85.1% | 96.3% | -11.2pp |
| AI hardware segment gross margin (derived) | 1.3% | 29.1% | -27.8pp |
| Cost of sales | 42,015 | 72,618 | -42.2% |
| Research and development | 26,995 | 38,045 | -29.0% |
| Selling and marketing | 42,985 | 68,879 | -37.6% |
| Administrative | 15,271 | 13,087 | +16.7% |
| Operating loss | 49,173 | 1,837 | 26.8x |
| Loss before tax | 49,599 | 2,898 | 17.1x |
| Loss for the period | 49,605 | 2,898 | 17.1x |
| Adjusted net loss (non-IFRS) | 44,727 | 1,408 | 31.8x |
| Cash and cash equivalents | 160,774 | 253,956 | -36.7% |
| Operating cash flow | (38,398) | (56,160) | outflow narrowed 31.6% |
| Net assets | 185,106 | 301,227 | -38.5% |
| Inventories (net) | 18,782 | 68,090 | -72.4% |
| Contract liabilities | 17,426 | 47,388 | -63.2% |

Cash, net assets, inventories and contract liabilities use their respective 2026-06-30 and 2025-06-30 balances; the cash-flow comparison covers the two half-years.

The company attributes the gross-margin decline to clearing end-of-life inventory "at prices below their original list prices", which "resulted in a significant decline in the gross profit margin of the AI hardware business". Media coverage identifies discontinued smartwatches and earbuds, while the filing does not name them. It also does not separate clearance from current TicNote products. The 1.3% therefore describes the mixed hardware segment, not TicNote's unit economics.

Hardware gross margin was 29.1% in H1 2025, 5.4% in H2 2025 (derived from FY2025 segment gross profit of RMB 32.761m on revenue of RMB 174.231m, less the H1 figures), and 1.3% in H1 2026. The FY2024 comparative was 1.2% on RMB 152.248m of revenue. Product mix changed during this period, so the series does not establish a steady margin for the current line.

Gross inventory fell from RMB 52.165m at 2025-12-31 to RMB 35.157m at period end and net inventory from RMB 35.339m to RMB 18.782m, with RMB 3.391m of write-downs charged in the period. The filing does not identify the discontinued-product portion of that stock or state when clearance will finish. The warranty provision fell from RMB 3.721m to RMB 1.511m, and the pre-tax loss reconciliation includes a RMB 2.210m warranty decrease. Its expense-line allocation is undisclosed, so no adjustment to gross profit can be calculated from the filing.

Software gross margin was 85.1% against hardware's 1.3%, but software revenue fell 47.3% and hardware revenue 63.2%. Software revenue recognised over time fell from RMB 51.284m to RMB 36.012m, and contract liabilities fell from RMB 34.145m to RMB 17.426m. The company scaled back single-point AIGC tools for dubbing and digital human generation because, in its assessment, their technical barriers were falling while customer acquisition costs rose, and moved resources into CodeBanana.

Revenue fell 56.0%, faster than research and development at 29.0% and selling and marketing at 37.6%. The profit warning gives the same explanation for the larger loss. Gross profit fell RMB 69.657m and other income and losses net deteriorated by RMB 12.547m, a combined RMB 82.204m. Cost and finance-cost savings offset RMB 35.503m, leaving RMB 46.701m of additional pre-tax loss. Other income and losses net moved from RMB 12.531m of income to a RMB 0.016m loss as forex losses, lower wealth-management and interest income, lower investment income and lower government grants combined. This line is presented before operating loss in the income statement, so it is outside gross profit but inside operating results.

The vendor reports a 45.71 percentage-point rise in its expense ratio to 108.95%. Its period-expense numerator of RMB 85.677m comprises research, selling, administrative and finance costs; it excludes trade-receivable impairment and cost of sales. The vendor does not publish its denominator. Reconstructing it from the reported ratios gives revenue plus other income and losses net: RMB 191.445m in H1 2025 and RMB 78.638m in H1 2026. On the same numerator over revenue alone, the ratios are 67.67% and 108.93%, a 41.26pp rise. The broader income-statement total including receivable impairment is RMB 86.222m, which gives 109.62% of H1 2026 revenue.

Cash and cash equivalents rose from RMB 139.119m to RMB 160.774m while cash plus deposits and financial assets fell from RMB 256.938m to RMB 174.289m, down 32.2% (derived). Investing activities brought in RMB 97.570m net, mostly RMB 135.238m from disposing of financial assets against RMB 40.600m of new purchases, and the financial asset lines went from RMB 106.638m to RMB 12.362m. Cash and equivalents plus term and restricted deposits rose 7.74%, the figure the vendor reports as "monetary funds up 7.74%". Operating cash outflow narrowed from RMB 56.160m to RMB 38.398m. Bank loans fell from RMB 50.978m to RMB 22.036m, all RMB-denominated, unsecured, at fixed rates and repayable within one year. The gearing ratio fell from 35.9% to 26.7% and the current ratio rose from 2.6 to 3.3. Net current assets were RMB 153.070m against RMB 200.667m at the year end. At the H1 2026 operating burn rate, disclosed cash covers roughly four half-years before any working-capital release; this is an arithmetic runway, not a liquidity forecast.

The author's pricing-power hypothesis holds that a brand can earn through subscription once the white-label price gap falls below three times, and treats a subscription-to-hardware revenue ratio under 30% as evidence against pricing power. These are internal assumptions, not industry benchmarks. Mobvoi publishes no subscription revenue. Software revenue recognised over time divided by hardware revenue was 99.6% in H1 2026 against 52.2% in H1 2025, but that ratio combines enterprise contract revenue with device sales and cannot test device-attached subscriptions. The price comparison uses RMB 699 for the co-branded card against RMB 120 to 150 for the round white-label unit, a ratio of 4.7 to 5.8 times. Against a card-form clone at RMB 300 to 500 it falls to 1.4 to 2.3 times, inside the hypothesis's threshold band.

Point-in-time revenue fell from RMB 127.630m to RMB 42.642m, driven by point-in-time software revenue falling from RMB 29.356m to RMB 6.471m, a 78.0% decline. One hardware customer accounted for RMB 99.039m of FY2025 revenue, 30.7% of the total, and the company has not disclosed whether TicNote sits inside that concentration. Trade receivables carried a gross balance of RMB 22.796m against a loss provision of RMB 12.143m, a 53.3% provision rate (derived), and net receivables of RMB 10.653m fell from RMB 18.858m.

A product-level economic assessment requires TicNote units and average selling price; subscription, ARR or member figures; the hardware revenue split between end-of-life clearance and TicNote; gross margin for the TicNote line once clearance finishes; the identity and share of the concentrated hardware customer; and whether software revenue recognised over time is contracted recurring work or staged delivery.

## 7. Competitors

| Player | Model | Where the value goes | Disclosed price |
|---|---|---|---|
| Mobvoi | Owns capture hardware, its own Shadow AI agent, its own cloud and, since 2026-04, its own enterprise collaboration platform | Full stack: device margin plus software attachment, without an ecosystem it controls | Card at RMB 999 (2025 launch), co-branded edition at RMB 699 |
| Plaud | Hardware plus a global software subscription | Subscription ARR, company claim of about USD 100m within two years | Not disclosed in the sources checked |
| DingTalk A1 | Platform entry. Hardware is the acquisition cost for the DingTalk workspace; the data lands in the enterprise's own tables and to-dos | Office ecosystem data, not device margin | RMB 799 at launch 2025-08-25, youth edition at RMB 499, now RMB 869 to 999 in retail listings |
| Anker × Feishu recording bean | Division of labour: Anker builds the device, Feishu supplies the AI software and service, and the data lands in Feishu | Hardware margin to Anker, subscription and data to ByteDance | RMB 899 at launch 2026-01-19, now RMB 899 to 999 |
| Huaqiangbei white label | Price floor. Simplified function set, public reference designs, no brand, no subscription worth paying for | Volume at near-zero margin | RMB 120 to 150 for round units, RMB 300 to 500 for card-form clones |
| iFlytek, 360, Omi, Pocket AI, Viaim | Adjacent entrants, several using open or semi-open designs | Various, mostly price competition | iFlytek's 2026 AI recording card reported at RMB 999 |

Plaud retains subscription revenue. DingTalk retains the workflow destination and can subsidise transcription because it earns on the resulting office workflow. Anker and Feishu divide hardware and software. White-label factories compete on price and volume. Mobvoi holds hardware and software without controlling an office ecosystem, so it charges for the device and software separately.

The Mianbi Pinea Pi case provides a separate comparison between model-and-hardware businesses. Pinea Pi has no disclosed sales or subscription and deliberately accepts a thin hardware margin because the box demonstrates a B2B model business. Mobvoi has product revenue and enterprise contracts, and its hardware segment has undergone clearance at 1.3%. Neither company's segment margin establishes a product margin without a product-level split.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Hardware segment margin | Segment gross margin of 1.3% with no published split between clearance stock and TicNote; the segment has ranged from 1.2% to 29.1% across five reporting periods | High (analytical) |
| Revenue contraction | Group revenue -56.0%, software -47.3%, hardware -63.2%, with both operating segments shrinking in the same period | High (verified) |
| Loss expansion | Loss for the period RMB 49.605m against RMB 2.898m; operating loss RMB 49.173m against RMB 1.837m | High (verified) |
| Expense ratio | Vendor ratio 108.95% against 63.24%; reconstructed on the same RMB 85.677m numerator over revenue alone, 108.93% against 67.67%, a 41.26pp rise | High (verified) |
| Other income decline | Other income and losses net moved from +RMB 12.531m to -RMB 0.016m, reducing operating results by RMB 12.547m before finance costs | Medium-High (verified) |
| Recurring revenue | Contract liabilities down 49.0% to RMB 17.426m; software revenue recognised over time down 29.8%; hardware 100% point-in-time | Medium-High (verified) |
| Customer concentration | One hardware customer at RMB 99.039m, 30.7% of FY2025 revenue, identity undisclosed | Medium-High (verified) |
| Receivable quality | Gross trade receivables RMB 22.796m with a RMB 12.143m provision, a 53.3% rate (derived) | Medium (verified) |
| Liquidity of the investment portfolio | Total cash plus financial assets fell 32.2% in six months to RMB 174.289m; only RMB 12.362m of financial assets remain to redeem | Medium-High (verified) |
| Price deflation | White-label clones at RMB 120 to 500 against a RMB 699 to 999 branded price; DingTalk, Anker and iFlytek subsidise transcription | High (analytical) |
| Earnings disclosure | H1 2026 figures reviewed by the audit committee, neither audited nor reviewed by the external auditor; no TicNote unit, realised-price or subscription disclosure | Disclosure gap |
| Basis of the profit warning | Prior-year comparative in the profit warning conflicts with the interim accounts; the warning also framed the fall as a deliberate choice | Unresolved conflict, see §10 |
| Governance concentration | Chairman and chief executive roles combined, explained by the board as a deliberate Code deviation; participants in the concert arrangement have deemed interests of 27.51% to 28.05% | Medium (verified) |

## 9. Strategic Insights

1. Segment gross margin depends on the products included in the segment. Mobvoi's 1.3% combines discontinued-product clearance with current hardware, so it cannot describe TicNote alone. A product-level margin requires a product-level revenue and cost split.

2. Hardware gross margin moved from 29.1% to 5.4% to 1.3% across three consecutive halves, after 1.2% for FY2024. Product mix changed over the same periods. Without separate disclosure for each product, the series does not establish a repeatable margin for the current line.

3. Research and development fell 29.0% and selling and marketing 37.6% against a 56.0% revenue decline. Using the vendor's expense numerator over revenue alone, the expense ratio rose from 67.67% to 108.93%. Lower absolute spending therefore coincided with a higher loss ratio.

4. H1 2025 included RMB 12.531m of other income and losses net, which contains interest and government grants and sits within operating results. That line became a RMB 0.016m loss in H1 2026. The RMB 12.547m deterioration accounts for part of the RMB 46.701m increase in pre-tax loss; gross-profit erosion net of cost relief accounts for the remaining RMB 34.154m.

5. A device subscription test needs disclosed subscription revenue, member counts or attach rates. Mobvoi publishes none of them. The branded-to-white-label price ratio for a card-form product is 1.4 to 2.3 times under the cited retail observations, but price ratios alone cannot establish device-attached recurring revenue.

6. The filings cannot establish whether TicNote earns a normal hardware margin because clearance and current product revenue are combined. They also cannot establish whether enterprise revenue recognised over time is recurring or staged delivery. Both conclusions require further disclosure.

## Post-Launch Developments

> **Checked:** 2026-12-01 against the HKEX filings, the 2026 interim report published 2026-09-18, and press coverage through November 2026. No company disclosure later than the interim report was located.

| Area | At the 2026 interim results (2026-08-28) | Current public position (2026-12-01) | Evidence |
|---|---|---|---|
| Revenue | RMB 78.654m, -56.0% year on year | Unchanged; no later financial disclosure | S01, S03 |
| Hardware segment | Gross profit RMB 0.476m on RMB 36.171m revenue, a 1.3% margin (derived) | Unchanged; the company has not published a post-clearance margin | S01, S03 |
| Cash flow | Operating outflow RMB 38.398m, disclosed only in the interim report of 2026-09-18, not in the results announcement | No later cash flow statement | S03 |
| TicNote sales | Sales up about 30% against H2 2025, stated by the company | No unit or revenue figure published; no later update located | S14 |
| CodeBanana | Selected for 36Kr's 2026 AI scenario-penetration case list in 2026-05; described as validated with several group customers | No pricing, customer count or contract value published | S01, S14 |
| Ecosystem | WeCom co-branded edition launched 2026-07 | MCP opened in November 2026, connected to Tencent WorkBuddy and Baidu Wenku's 库库AI | S01, S13 |
| Balance sheet | Cash RMB 160.774m, bank loans RMB 22.036m, current ratio 3.3, gearing 26.7% | No later disclosure | S01, S03 |
| Share price | Not a reporting-period fact | HKD 0.227 on 2026-12-01, -0.44% on the day, turnover of HKD 125,829 on 567,000 shares, a 0.04% turnover rate; market capitalisation of about HKD 352m, price to book about 1.65, trailing price to earnings negative | S15 |

## What Would Change My Assessment?

- A hardware segment gross margin for H2 2026 above the FY2025 level of 18.8%, together with evidence that clearance stock is exhausted, would support recovery in the current line. A margin below that level would keep product economics unresolved.
- Any disclosure of TicNote units, average selling price or a subscription or member figure would make the pricing-power test computable for the first time. A subscription-to-hardware revenue ratio above 30% would support the brand case; below it, the brand case fails on this evidence.
- A segment note that separates CodeBanana revenue from legacy AIGC tool revenue would show whether the software decline is a transition or a hole. Rising contract liabilities above the RMB 34.145m of December 2025 would be the second signal.
- Recovery in the financial asset portfolio or a positive operating cash flow would show that the RMB 160.8m cash balance is not being sustained by redemption of investments, which is currently the case.
- A published identity and share for the RMB 99.039m hardware customer, or disclosure that this concentration sits in end-of-life products rather than TicNote, would materially change the read of the hardware line.
- A second profit warning, an audit modification, or a going-concern paragraph would flip the framing from a transition under pressure to a solvency question. Nothing in the current filings points that way.
- Evidence that TicNote Cloud membership or Shadow AI generates revenue attributable to TicNote users, rather than revenue from enterprise contracts, would let the recurring-revenue argument be tested on the right base.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | All H1 2026 and H1 2025 financial figures, including revenue, segment revenue, segment gross profit, revenue recognition timing, expenses, loss, balance sheet, cash flow, headcount and shareholdings, read from the HKEX interim results announcement, the 2026 interim report, the profit warning, the FY2025 annual results announcement and the 2025 interim results announcement. Product launches, dates and the stated reason for the gross margin decline come from the same filings. Market price and turnover data come from a market data feed |
| **Company claims** | TicNote sales up about 30% against H2 2025; CodeBanana validated with several group customers; MCP connections to WorkBuddy and 库库AI; TicNote Pods winning a Best of Innovation Award at the sixth BEYOND expo in May 2026; the hardware vice president's ceiling of 500,000 units and RMB 500m of annual revenue; AI applied across the company's own workflow reducing research headcount cost; Plaud's software subscription ARR of about USD 100m and its shipment count, relayed by 钛媒体 and 蓝鲸新闻 without a second source |
| **Analytical hypotheses** | The three-times price-gap threshold and the 30% subscription-to-hardware ratio threshold, which come from the author's source draft and are stated here as falsifiable tests rather than established facts; the derivation that the H1 2026 loss expansion splits roughly into RMB 12.5m of lost non-operating income and RMB 34.1m of gross-profit erosion net of cost relief; the reading of the hardware segment margin path as a mix effect; the reading of the five competitive routes by where each keeps the value; the derived per-employee revenue, receivables provision rate, customer concentration share and price-to-book figures |

Source conflicts and reconciliation limits:

- **Prior-year comparative in the profit warning.** The profit warning of 2026-08-21 states that the attributable loss for the period is expected at RMB 45.0m to 58.0m against RMB 7.2m in the same period of 2025. The 2025 interim results announcement and the 2026 interim report both report a loss for the period of RMB 2.898m for H1 2025, with total comprehensive loss attributable to shareholders of RMB 7.177m. The RMB 7.2m figure matches the comprehensive-loss line rather than the loss-for-the-period line. Both figures are retained; the case uses RMB 2.898m for the loss line and RMB 7.177m for the comprehensive line.
- **Where the actual result sits in the guided range.** The guided range was RMB 45.0m to 58.0m. The reported loss of RMB 49.605m is 35.4% of the way from the lower to the upper bound and below the midpoint of RMB 51.5m. The range is retained as issued.
- **Currency in third-party financial tables.** Aggregator tables publish the period loss as -57,112,428.55 and revenue as 90,557,825.92 in Hong Kong dollars. Dividing those figures by the filing's RMB amounts gives approximately 1.1513 HKD per RMB. The filing does not label that ratio as a disclosed exchange rate, so it is treated as a third-party conversion. RMB filing figures are used throughout this case.
- **2025H1 software segment gross margin.** The filing's segment note gives software gross profit of RMB 77.668m on revenue of RMB 80.640m for H1 2025, a 96.3% margin (derived). A 76.3% figure circulated in the working notes does not reconcile with any published segment note and is not used.
- **Plaud's ARR and shipment count.** The ARR of about USD 100m is software subscription ARR, not total revenue. 钛媒体 reports more than 2 million units shipped on the 2026-06-16 disclosure. 蓝鲸新闻 reports more than 3 million for a disclosure it dates 2026-06, although the article itself is dated 2025-11-20. The dates and quantities therefore cannot be reconciled from those reports. No current shipment number is adopted; the ARR is recorded as a company claim relayed by media without a second independent source.
- **White-label pricing.** The September 2025 field visit found round cards at RMB 120 to 150 and card-form clones at RMB 300 to 500. A later column describes the same mould below RMB 300 with the round simplified form at RMB 120 to 150. Both observations are retained; the pricing-power comparison uses the card-form figure.
- **Cash change.** Cash and cash equivalents rose 15.6% (RMB 139.119m to RMB 160.774m), while cash plus term and restricted deposits rose 7.74% and total cash plus financial assets fell 32.2%. The figure some vendors report as monetary funds up 7.74% uses the broader cash definition. All three are stated.
- **Expense ratio denominator.** The vendor's 63.24% and 108.95% are consistent with period expenses of RMB 121.072m and RMB 85.677m divided by revenue plus other income and losses net. The vendor does not state that denominator, so this is a reconstruction. Using the same numerator over revenue alone gives 67.67% and 108.93%, a 41.26pp rise rather than 45.71pp. Both the vendor figures and the reconstruction are retained.
- **Per-head revenue.** RMB 569,800 for H1 2026 is RMB 78.654m divided by 138 period-end employees; RMB 977,000 applies the same method to H1 2025. The vendor labels the current figure RMB 56.98万. This period-end measure differs from vendor history based on average headcount, so the two methods are not interchangeable.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference from a cited source, not a source statement.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| MV001 | H1 2026 revenue RMB 78,654k against RMB 178,914k, a 56.0% fall | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV002 | AI software solutions revenue RMB 42,483k against RMB 80,640k, -47.3% | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV003 | AI hardware revenue RMB 36,171k against RMB 98,274k, -63.2% | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV004 | Gross profit RMB 36,639k against RMB 106,296k, -65.5%; group gross margin 46.6% against 59.4% | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV005 | Segment gross profit H1 2026: software RMB 36,163k, hardware RMB 476k | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV006 | Segment gross profit H1 2025: software RMB 77,668k on RMB 80,640k revenue; hardware RMB 28,628k on RMB 98,274k | Verified | Supported | Verified (filing) | S01, S05 | 2026-08-28 |
| MV007 | Software segment gross margin 85.1% in H1 2026 and 96.3% in H1 2025, both derived from the segment note | Hypothesis | Supported | Derived | S01 | 2026-12-01 |
| MV008 | Hardware segment gross margin 1.3% in H1 2026 and 29.1% in H1 2025, both derived from the segment note | Hypothesis | Supported | Derived | S01 | 2026-12-01 |
| MV009 | Company attributes the gross margin decline to clearing end-of-life inventory at prices below original list prices, causing a significant decline in the AI hardware segment margin | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV010 | Revenue recognition timing H1 2026: point-in-time RMB 42,642k (software 6,471k, hardware 36,171k), over time RMB 36,012k, all software | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV011 | Revenue recognition timing H1 2025: point-in-time RMB 127,630k (software 29,356k), over time RMB 51,284k | Verified | Supported | Verified (filing) | S01, S05 | 2026-08-28 |
| MV012 | Point-in-time software revenue fell 78.0% from RMB 29,356k to RMB 6,471k; over-time software revenue fell 29.8% | Hypothesis | Supported | Derived | S01, S05 | 2026-12-01 |
| MV013 | Cost of sales RMB 42,015k against RMB 72,618k, the fall attributed to lower AI hardware cost | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV014 | Warranty provision fell from RMB 3,721k to RMB 1,511k, with a RMB 2,210k warranty decrease carried inside the pre-tax loss reconciliation; the filing does not state which expense line it runs through | Verified | Supported | Verified (filing) | S01, S03 | 2026-08-28 |
| MV015 | Other income and losses net moved from RMB 12,531k of income to a RMB 16k loss, on forex losses and lower wealth-management income, interest, investment income and grants | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV016 | Research and development RMB 26,995k against RMB 38,045k, -29.0%, attributed to AI applied across the working flow reducing research staff costs | Verified | Supported | Verified (filing), company claim as to reason | S01 | 2026-08-28 |
| MV017 | Selling and marketing RMB 42,985k against RMB 68,879k, -37.6%, attributed to the strategic reduction of the AIGC software business | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV018 | Administrative expenses RMB 15,271k against RMB 13,087k, +16.7%, on non-cash share-based payments; company says broadly flat excluding them, while deducting the total group share-based charge gives a 10.4% decrease | Hypothesis | Supported | Verified (filing), company description; derived sensitivity | S01 | 2026-08-28 |
| MV019 | Share-based payment charge RMB 4,878k against RMB 1,490k | Verified | Supported | Verified (filing) | S01, S03 | 2026-08-28 |
| MV020 | Operating loss RMB 49,173k against RMB 1,837k; loss before tax RMB 49,599k against RMB 2,898k; loss for the period RMB 49,605k against RMB 2,898k | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV021 | Adjusted net loss (non-IFRS) RMB 44,727k against RMB 1,408k, defined as loss for the period adjusted for share-based payment | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV022 | Loss bridge: gross profit -RMB 69,657k and other income -RMB 12,547k against cost relief of RMB 35,503k, leaving -RMB 46,701k pre-tax | Hypothesis | Supported | Derived | S01 | 2026-12-01 |
| MV023 | Vendor expense ratio 108.95% against 63.24%, with numerator RMB 85.677m against RMB 121.072m; denominator reconstructed as revenue plus other income and losses net. Same numerator over revenue alone gives 108.93% and 67.67%, a 41.26pp rise | Hypothesis | Supported | Vendor-computed ratios; denominator and reconciliation derived | S01, S06 | 2026-09-18 |
| MV024 | Profit warning guides an attributable loss of RMB 45.0m to 58.0m against a stated RMB 7.2m prior-year comparative, and states that research and selling expense declines were smaller than the revenue decline | Verified | Supported | Verified (filing) | S02 | 2026-08-21 |
| MV025 | H1 2025 loss for the period was RMB 2,898k while total comprehensive loss attributable to shareholders was RMB 7,177k, which is the basis of the RMB 7.2m comparative | Hypothesis | Supported | Verified (filing), reconciliation is author inference | S01, S05 | 2026-08-28 |
| MV026 | Cash and cash equivalents RMB 160,774k against RMB 139,119k at 2025-12-31 and RMB 253,956k at 2025-06-30; term and restricted deposits RMB 1,153k against RMB 11,181k | Verified | Supported | Verified (filing) | S01, S03, S05 | 2026-08-28 |
| MV027 | Cash plus deposits and financial assets fell 32.2%, from RMB 256,938k to RMB 174,289k; financial assets fell from RMB 106,638k to RMB 12,362k | Hypothesis | Supported | Derived | S01, S03 | 2026-12-01 |
| MV028 | Investing activities net inflow RMB 97,570k, including RMB 135,238k from disposal of financial assets against RMB 40,600k of purchases | Verified | Supported | Verified (filing) | S03 | 2026-09-18 |
| MV029 | Operating cash outflow RMB 38,398k against RMB 56,160k, a 31.6% narrower gap; this line appears only in the interim report of 2026-09-18 | Verified | Supported | Verified (filing) | S03 | 2026-09-18 |
| MV030 | Current ratio 3.3 against 2.6; net current assets RMB 153,070k against RMB 200,667k; gearing 26.7% against 35.9% | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV031 | Bank loans RMB 22,036k against RMB 50,978k, all RMB-denominated, unsecured, fixed rate, repayable within one year | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV032 | Gross inventory RMB 35,157k at 2026-06-30 against RMB 52,165k at 2025-12-31; net inventory RMB 18,782k against RMB 35,339k; RMB 3,391k of write-downs charged in the period | Verified | Supported | Verified (filing) | S01, S03 | 2026-08-28 |
| MV033 | Contract liabilities RMB 17,426k at 2026-06-30 against RMB 34,145k at 2025-12-31 and RMB 47,388k at 2025-06-30 | Verified | Supported | Verified (filing) | S01, S03, S05 | 2026-08-28 |
| MV034 | Trade receivables gross RMB 22,796k with a RMB 12,143k provision and RMB 10,653k net, against RMB 18,858k net; provision rate 53.3% derived | Hypothesis | Supported | Verified (filing), derived rate | S01, S03 | 2026-08-28 |
| MV035 | Net assets RMB 185,106k against RMB 233,783k at 2025-12-31 and RMB 301,227k at 2025-06-30; accumulated losses RMB 4,208,598k; share capital RMB 509k | Verified | Supported | Verified (filing) | S01, S03 | 2026-08-28 |
| MV036 | Geography: mainland China RMB 41,202k, 52.4% of revenue; other countries and regions RMB 37,452k, 47.6%, against RMB 102,541k and 57.3% a year earlier | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV037 | 138 full-time employees at 2026-06-30 against 183 at 2025-06-30 and 150 at 2025-12-31; staff cost RMB 32,737k against RMB 41,929k | Verified | Supported | Verified (filing) | S01, S03, S04, S05 | 2026-08-28 |
| MV038 | Revenue per employee about RMB 570,000 for H1 2026 against about RMB 977,000 for H1 2025, on period-end headcount | Hypothesis | Supported | Derived | S01, S03, S05 | 2026-12-01 |
| MV039 | FY2025 revenue RMB 323,033k with a RMB 68,852k loss; FY2024 revenue RMB 390,348k with a RMB 721,490k loss including RMB 480,455k from the fair-value change on redeemable preferred shares | Verified | Supported | Verified (filing) | S04 | 2026-03-27 |
| MV040 | FY2025 segment gross profit: software RMB 128,958k on RMB 148,802k revenue, hardware RMB 32,761k on RMB 174,231k; FY2024 hardware RMB 1,778k on RMB 152,248k | Verified | Supported | Verified (filing) | S04 | 2026-03-27 |
| MV041 | Hardware segment gross margin path of 29.1% in H1 2025, 5.4% in H2 2025 and 1.3% in H1 2026, and 1.2% for FY2024 | Hypothesis | Supported | Derived | S01, S04, S05 | 2026-12-01 |
| MV042 | One hardware customer accounted for RMB 99,039k of FY2025 revenue, 30.7% of the total (share derived) | Hypothesis | Supported | Verified (filing), derived share | S04 | 2026-03-27 |
| MV043 | Mobvoi AGI Limited holds 24.27%; the concert arrangement among Li Zhifei, Li Yuanyuan and Lei Xin gives participants deemed interests of 27.51% to 28.05%; options over 14,867,279 shares each for Li Zhifei and Li Yuanyuan, of which 6,852,778 lapsed unexercised on 2025-11-01 | Verified | Supported | Verified (filing) | S03 | 2026-09-18 |
| MV044 | Board explains the combination of chairman and chief executive roles as a deliberate deviation from the Corporate Governance Code | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV045 | H1 2026 interim figures reviewed by the audit committee, neither audited nor reviewed by the external auditor; FY2025 accounts carry an unmodified KPMG opinion dated 2026-03-27; no material post-balance-sheet events through the results announcement | Verified | Supported | Verified (filing) | S01, S03, S04 | 2026-08-28 |
| MV046 | TicNote sales up about 30% against H2 2025 | Company claim | Supported |  | S14 | 2026-08-28 |
| MV047 | CodeBanana described as validated with several group customers; selected for 36Kr's 2026 AI scenario-penetration case list in 2026-05 | Company claim | Supported |  | S14, S01 | 2026-08-28 |
| MV048 | TicNote matrix: card, Pods with an independent 4G module streaming recordings to the cloud, Watch launched 2026-06 with exercise, sleep and health functions, TicNote Cloud, Shadow AI | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV049 | CodeBanana released 2026-04, using the project as the unit of AI collaboration and integrating group chat, files, project context and agent execution | Verified | Supported | Verified (filing) | S01 | 2026-08-28 |
| MV050 | Legacy AIGC tools for dubbing and digital human generation scaled back because their technical barriers were falling while customer acquisition costs rose | Verified | Supported | Verified (filing) as the company's stated reason | S01 | 2026-08-28 |
| MV051 | New products still in market expansion and commercialisation, with some enterprise customers running longer procurement cycles | Verified | Supported | Verified (filing) as the company's stated reason | S01 | 2026-08-28 |
| MV052 | TicNote Pods won a Best of Innovation Award at the sixth BEYOND expo in Macau, May 2026 | Company claim | Supported | Company claim in filing | S01 | 2026-08-28 |
| MV053 | TicNote opened MCP in November 2026, connected to Tencent WorkBuddy and Baidu Wenku's 库库AI | Company claim | Supported | Company claim, media reported | S13 | 2026-11-23 |
| MV054 | WeCom co-branded TicNote launched 2026-07 at RMB 699 with more than 32 hours of continuous recording | Verified | Supported | Verified (filing) for the launch; media reported for the price and specification | S01, S11 | 2026-07 |
| MV055 | TicNote card launched in China on 2025-06-25 at RMB 999; more than 30,000 units sold globally by 2025-08-20, stated by the founder at the 2025 interim results | Company claim | Supported | Company claim, media reported | S09, S16 | 2025-09 |
| MV056 | Plaud software subscription ARR rose from USD 1m to about USD 100m in under two years, with shipments reported as more than 2 million units | Company claim | Supported | Company claim relayed by media, no second source | S07 | 2026-06-21 |
| MV057 | Plaud shipment count reported as more than 3 million units for a June 2026 disclosure in an article dated 2025-11-20, conflicting with both the 2 million figure and its own publication date | Unconfirmed claim | Conflict; Unconfirmed | Unconfirmed, conflicting | S08 | 2025-11-20 |
| MV058 | DingTalk A1 launched 2025-08-25 at RMB 799 with a youth edition at RMB 499; topped domestic recorder retail sales in Q1 2026 on third-party data | Verified as reported | Unconfirmed |  | S07, S09 | 2025-09 |
| MV059 | Anker and Feishu launched the AI recording bean on 2026-01-19 at RMB 899, Anker building the hardware and Feishu supplying the AI software and service | Verified as reported | Unconfirmed | Verified as reported (launch, price); company claim (division of labour) | S12 | 2026-01-19 |
| MV060 | Huaqiangbei field visit in September 2025 found round simplified cards at RMB 120 to 150 and card-form clones at RMB 300 to 500, with translation and live transcription in the app | Verified as reported | Unconfirmed |  | S09, S10 | 2025-09-14 |
| MV061 | Independent teardown reference for the card form: five omni-directional microphones, one bone-conduction microphone, an audio chip, a 660mAh battery and 64GB of storage, with a rough bill of materials of RMB 80 to 120 and an estimated unit cost near RMB 200 | Third-party estimate | Unconfirmed | Media estimate, unverified | S11 | 2026-07 |
| MV062 | Subscription pricing mechanics: free tier of 300 credits a month, member tier of 1,500 credits, and a top-up of 150 credits for RMB 22, implying about RMB 0.147 per minute of transcription against an estimated interface cost below RMB 0.05 | Third-party estimate | Unconfirmed | Media estimate, unverified | S11 | 2026-07 |
| MV063 | Hardware vice president on hardware features as a core competency: the company lacks the resources to compete head-on with the large platforms and AI is the core | Company claim | Supported | Company claim, media reported | S11 | 2026-07 |
| MV064 | Founder on the pivot: foundation models were not affordable for the company, so it returned to the hardware market it knew and competes through software | Company claim | Supported | Company claim, media reported | S11 | 2026-07 |
| MV065 | Founder in 2025 described Mobvoi as a software company with more than 70% of investment in software and hardware as the application carrier | Company claim | Supported | Company claim, media reported | S16 | 2025-08-21 |
| MV066 | QYResearch puts the global AI audio tools market at about RMB 9.3bn in 2024 rising to about RMB 18.9bn by 2031 at roughly 10% a year | Third-party estimate | Unconfirmed | Third-party forecast cited in media | S11 | 2026-07 |
| MV067 | Hardware vice president's illustrative scenario of 500,000 units a year at RMB 1,000, or RMB 500m, about 5% of a RMB 10bn market | Company claim | Supported | Company claim, not a forecast or measured ceiling | S09, S11 | 2025-09-21 |
| MV068 | iFlytek launched a RMB 999 AI recording card in 2026 with ten-language translation and 30-hour battery life; 360, Omi at USD 89, Pocket AI and Viaim also in the field | Verified as reported | Unconfirmed |  | S07, S08 | 2025-11-20 |
| MV069 | Price-gap test against the source thresholds: RMB 699 against a RMB 120 to 150 white label is 4.7 to 5.8 times, and against a RMB 300 to 500 card-form clone 1.4 to 2.3 times, inside the three-times band | Hypothesis | Supported | Derived, thresholds are the author's hypothesis | S09, S10, S11, S17 | 2026-12-01 |
| MV070 | Proxy for subscription-to-hardware revenue of 99.6% in H1 2026 against 52.2% in H1 2025, which is enterprise contract revenue rather than device subscription and therefore not informative for the pricing-power test | Hypothesis | Supported | Derived, and stated as non-informative | S01, S05 | 2026-12-01 |
| MV071 | Disclosed cash of RMB 160.774m covers roughly four half-years at the H1 2026 operating burn rate of RMB 38.398m | Hypothesis | Supported | Derived | S03 | 2026-12-01 |
| MV072 | Hardware revenue of RMB 36.171m at the RMB 999 list price would correspond to roughly 36,000 units if the whole period were TicNote at list; actual units are unknown because clearance revenue and multiple products are mixed in, and lower realised prices could make units higher or lower | Hypothesis | Supported | Derived, with stated caveat | S01, S09 | 2026-12-01 |
| MV073 | Share price HKD 0.227 on 2026-12-01, -0.44% on the day, turnover HKD 125,829 on 567,000 shares, 0.04% turnover rate, year to date -59.46% from the HKD 0.56 close of 2025-12-31 | Verified | Supported | Verified (market data) | S15 | 2026-12-01 |
| MV074 | Market capitalisation of about HKD 352m from 1,548,844,356 shares at HKD 0.227; price to book about 1.65 from the quote feed, reproduced using net assets of RMB 185,106k and the third-party conversion of about 1.1513 HKD per RMB; trailing price to earnings negative | Hypothesis | Supported | Market capitalisation derived; price to book verified and reproduced | S03, S15 | 2026-12-01 |
| MV075 | 52-week range HKD 0.206 to 0.74; the quote feed shows a 2026 intraday low of HKD 0.206 on 2026-11-24 and a high of HKD 0.74 on 2026-02-02 | Verified as reported | Unconfirmed | Verified as reported, market data | S15 | 2026-12-01 |

### Sources

- **S01** — Mobvoi Inc. interim results announcement for the six months ended 2026-06-30, HKEX, Chinese version — https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0828/2026082800660_c.pdf — published 2026-08-28 — primary company filing — supports MV001–MV005, MV007–MV021, MV022, MV023, MV026, MV030–MV032, MV034–MV036, MV038, MV044, MV045, MV048–MV052, MV054, MV069, MV070
- **S02** — Mobvoi Inc. profit warning, HKEX — https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0821/2026082100409_c.pdf — published 2026-08-21 — primary company filing — supports MV024
- **S03** — Mobvoi Inc. 2026 interim report, HKEX — https://www.hkexnews.hk/listedco/listconews/sehk/2026/0918/2026091800532_c.pdf — published 2026-09-18 — primary company filing — supports MV019, MV026–MV029, MV032–MV035, MV037, MV038, MV043, MV045, MV069–MV072, MV074
- **S04** — Mobvoi Inc. annual results announcement for the year ended 2025-12-31, HKEX — https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0327/2026032700789_c.pdf — published 2026-03-27 — primary company filing — supports MV037, MV039–MV042, MV045
- **S05** — Mobvoi Inc. interim results announcement for the six months ended 2025-06-30, HKEX — https://www.hkexnews.hk/listedco/listconews/sehk/2025/0821/2025082100597_c.pdf — published 2025-08-21 — primary company filing — supports MV006, MV011, MV012, MV025, MV026, MV033, MV037, MV038, MV041, MV070
- **S06** — 中证网, summary of Mobvoi's 2026 interim report, including the 108.95% expense ratio, the RMB 56.98万 per-head revenue figure and the 7.74% monetary-funds change — https://newzzbcx.cs.com.cn/cxnews.html?name=new20260918193326uecmgcfq — published 2026-09-18 — third-party data vendor summary of the filing — supports MV023
- **S07** — 钛媒体出海参考 (WeChat publication), on Plaud's software subscription ARR and the DingTalk A1's Q1 2026 retail position — http://mp.weixin.qq.com/s?__biz=MzkzNjQ0NzQ2MQ==&mid=2247498477&idx=1&sn=f91840dddcf15f8cd98bd6f45863fac8 — published 2026-06-21 — third-party reporting relaying company claims — supports MV056, MV058
- **S08** — 蓝鲸新闻 via 新浪, on Plaud's shipment count, its China organisation change and the domestic competitive set including iFlytek's RMB 999 card — https://k.sina.cn/article_5617041192_14ecd3f2802001rrr8.html — published 2025-11-20 — third-party reporting — supports MV057, MV065, MV068
- **S09** — 时代周报 via 网易, on the TicNote launch of 2025-06-25, 30,000 units by 2025-08-20, the Huaqiangbei price floor and DingTalk A1 pricing — https://www.163.com/dy/article/KA023VTR0550U0A7.html — published 2025-09-21 — third-party reporting — supports MV055, MV058, MV060, MV066, MV067, MV069, MV072
- **S10** — 时代周报, "AI录音卡激战", on the Huaqiangbei card-form clone price band and the wider field — https://xueqiu.com/7567647478/352675238 — field visit 2025-09-14, republished 2025-09-15 — third-party reporting — supports MV060, MV069
- **S11** — 吕盈辉, 曼昆律师事务所, on the card's cost structure, the co-branded edition at RMB 699, subscription unit pricing, market size estimates and the statements by Mobvoi's hardware vice president and founder — https://www.mankunlaw.com/insights/ai-recorder-hardware-subscription-compliance — published 2026-11-02 — third-party analysis with its own estimates — supports MV054, MV061–MV067, MV069
- **S12** — 中国日报网, on the Anker and Feishu recording bean launched 2026-01-19 at RMB 899, and 每日经济新闻 via 网易 on early sales — https://ex.chinadaily.com.cn/exchange/partners/82/rss/channel/cn/columns/snl9a7/stories/WS696f14d0a310942cc499c00d.html — published 2026-01-19 — third-party reporting relaying company statements — supports MV059
- **S13** — 新浪财经, on TicNote opening MCP and connecting WorkBuddy and 库库AI, with parallel coverage from 中国日报网 and AI产品库 — https://finance.sina.com.cn/roll/2026-11-23/doc-iniztmue0624627.shtml — published 2026-11-23 — third-party reporting relaying a company product announcement — supports MV053
- **S14** — 中国财富网, on the interim results, the 30% TicNote sales increase against H2 2025 and the CodeBanana customer validation — https://www.cfbond.com/ejy/qyzxpd/4896210862.shtml — published 2026-08-28 — third-party reporting relaying company statements — supports MV046, MV047
- **S15** — 腾讯证券 02438.HK quote and historical market data — https://gu.qq.com/hk02438/gp and https://web.ifzq.gtimg.cn/appstock/app/hkfqkline/get?param=hk02438,day,2025-12-31,2026-12-01,500,qfq — accessed 2026-12-01 — market data — supports MV073, MV074, MV075
- **S16** — 中国证券网, interview with founder Li Zhifei at the 2025 interim results on software-first positioning and TicNote sales through 2025-08-20; 时代周报 via 腾讯新闻 provides the earlier product interview — https://www.cnstock.com/commonDetail/492900 and https://news.qq.com/rain/a/20250730A02VR600 — published 2025-08-21 and 2025-07-30 — third-party reporting of first-hand interviews — supports MV055, MV065
- **S17** — Author's internal Chinese research notes, 2026-12-01, including the five-route comparison map, the three-times price-gap and 30% subscription-ratio thresholds, the data-caliber table and the list of retained source conflicts (not publicly distributed; retained for provenance) — provenance only — supports MV069, MV070, and the conflict list in §10

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
