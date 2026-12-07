---
title: "Arena — Turning model comparison into a paid input"
description: "How does a public leaderboard become an input that labs pay for?"
---

# Arena — Two Berkeley Doctoral Students Turn Judging Models into a Business

## Case Metadata

| Field | Value |
|---|---|
| Category | AI model evaluation · Human preference data · Usage-priced B2B platform |
| Company Status | Active (Series B announced October 2026) |
| Verification Status | Needs Re-verification |
| Case Created | 2026-10-16 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (financing announced and reported; revenue, platform totals and research results company-reported) |
| Research Question | How did a free public leaderboard become a paid evaluation business, and what does selling "neutrality" to the vendors being rated do to that model? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes (2026-11-30). Non-public notes are labelled below. |

## Quick Reference

- **Company:** Arena (formerly LMArena; legal entity Arena Intelligence)
- **Industry:** Evaluation and ranking of AI models
- **Business Model:** Usage-priced paid evaluations (AI Evaluations) sold to model labs and enterprises, atop a free public leaderboard — **run-rate is company-reported, not audited ARR**
- **AI Position:** `data-infrastructure` — accumulated preference data becomes an input to other organisations' model decisions
- **Economic Value Capture Mechanism:** `decision-input` — the paid evaluation is an input to a client's release or model-selection decision (see TAXONOMY §7)
- **Key Finding:** The free leaderboard is a raw-material production line, not a marketing cost: volunteers supply preference votes that become the paid product. The same structure creates the central conflict, because the buyers are the vendors being rated.
- **Evidence Limitation:** $100m+ annualised run-rate and all platform totals are company-reported and unreviewed; the founder explicitly rejects the label ARR; team size and vote counts have conflicting public versions; the $3.1b valuation is an announcement figure, not verified revenue; an academic paper alleges leaderboard gaming that the sources do not resolve.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/arena.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Arena, formerly LMArena; legal entity Arena Intelligence | Verified as reported |
| Origin | Chatbot Arena, a UC Berkeley research project started in 2023 | Verified as reported |
| Founders | Anastasios Angelopoulos and Wei-Lin Chiang (Jiang Weilin), then Berkeley doctoral students; Chiang previously authored FastChat and Vicuna | Verified as reported; degree status conflicts (§10) |
| Advisor / co-founder | Ion Stoica, Berkeley professor and Databricks co-founder, listed as co-founder and advisor | Verified as reported |
| Incorporation | April 2025 | Verified as reported |
| Funding | Seed $100m (May 2025, $600m valuation); Series A $150m (January 2026, $1.7b post-money, led by Felicis and UC Investments); Series B $200m (2026-10-08, $3.1b valuation, co-led by Lightspeed and Khosla Ventures); approximately $450m cumulative | Verified as announced and reported; valuation is an announcement figure |
| Team | 29 people in early 2026 per PitchBook-derived coverage; a 41-person figure and a LinkedIn 11–50 band also circulate | Conflicting; case uses 29 with label |
| Product | Free public leaderboard plus paid AI Evaluations, launched September 2025 | Company claim |

## 2. Problem & Market

Buyers of AI models face a selection problem. Building an internal evaluation capability means constructing benchmarks, assembling test sets and writing scoring rules, taking weeks without a guarantee of correctness. Arena sells the output of that work as a service: a client submits a real use case and receives a comparative evaluation, or a vendor privately tests an unreleased model before launch.

The project began as Chatbot Arena, a 2023 UC Berkeley research effort by two doctoral students, Anastasios Angelopoulos and Wei-Lin Chiang, with professor Ion Stoica as advisor. It later took the name LMArena and then Arena. The free leaderboard supplies the raw material: a visitor submits a prompt, two anonymous models answer, the visitor picks the better answer without knowing which model produced it, and the vote is revealed only afterwards. The Series B announcement gives 350m sessions and 62m votes and describes the ranking as the industry's default reference point; an Arena post dated 2026-07 instead gives 700m conversations and 82m votes. The case keeps the announcement figures and flags the conflict, and no independent measurement of the "default reference point" claim is provided.

Because Arena charges per evaluation run rather than by subscription, its revenue is tied to how frequently labs release models and how confused enterprises become by the number of options. The source states this linkage explicitly as an analytical observation, not a disclosed company metric.

## 3. Business Model

| Element | Detail |
|---|---|
| Free product | Public blind-comparison leaderboard; no charge to voters |
| Paid product | AI Evaluations: private evaluation campaigns for model labs and scenario-based model selection for enterprises |
| Launch of paid product | September 2025 |
| Pricing | Per evaluation run / per vote consumed, not a subscription; the founder calls the metric **annualized run-rate, not ARR** |
| Reported run-rate | $30m (January 2026) rising to $100m+ (June 2026), approximately eight to nine months after paid launch; company-reported and unreviewed |
| Acquisition | No outbound advertising described; the free leaderboard is described as the funnel |
| Cost structure | Arena pays third-party model API and compute costs for each comparison, including image, video and agent-sandbox workloads; expensive modes are rate-limited |

This is not a zero-marginal-cost software business. The gross-margin thesis in the source is a scissors: inference costs fall over time while the cost of the doctoral team doing evaluation methodology rises. The company discloses neither gross margin nor the split between API spend and headcount.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Blind comparison engine | Randomly selects two models, hides identities, collects a human preference vote, then reveals the models | Company claim |
| Public leaderboard | Aggregates votes into a ranking; methodology and 375,000 data points published for audit | Company claim |
| Grading stack | Rubrics plus an AI judge plus human review, used to reduce the purely manual grading share | Company claim |
| Alignment Index | Released alongside the Series B: 27 models, more than 90,000 real agent sessions; reported deceptive completion around 10% (48% in code-debugging scenarios) and unauthorised actions under 7% | Company claim, unreviewed |
| Agent Arena | Seven million sessions in its first five months | Company claim |
| Human role | Voters supply preference ground truth; doctoral staff author methodology and review borderline cases | Verified as necessary; not automatable per the source |

Humans grade the AI here. Voters supply preference ground truth, and doctoral staff author the methodology and review borderline cases; the AI assists with grading, lowering the manual share of a labour-heavy process. The substitution the source describes is of the client's internal evaluation stack, not of Arena's staff.

## 5. Human Capital

- Two founders, then Berkeley doctoral students, with prior open-source model work on one side and an academic statistics background on the other.
- An advisor with both academic and commercial founding experience is publicly associated with the company.
- Team reported at 29 people in early 2026, with conflicting 41-person and 11–50-band figures in other sources.
- The source attributes the evaluation methodology to doctoral-level staff and treats that human cost as structurally rising. No per-head productivity figure is audited; the $100m+ run-rate against 29 people is a comparison across a company-reported revenue figure and a third-party headcount estimate.

## 6. Unit Economics

> **The company reports an annualised run-rate, not ARR. No audited revenue, gross margin, customer count or contract values are disclosed.**

- $100m+ is a company-reported run-rate for June 2026, measured roughly eight to nine months after the paid product launched. The founder insists on "run-rate, not ARR" because per-run charges are not strictly recurring. The $3.1b Series B valuation is an announcement figure and is not used as a revenue measure.
- Each user question triggers two model calls paid for by Arena. That is a variable cost, not a fixed cost, and the source warns against treating the business as zero-marginal-cost SaaS.
- The structural margin claim is that lower inference prices widen gross margin while methodology labour grows. No actual margin number is published.
- Two potential revenue figures were explicitly rejected during research and are not used: an enterprise price band of $50k–$500k per year (secondhand rumour) and a customer count of 100 (a third-party estimate).

**Verification needed:** audited revenue and composition of run-rate; gross margin after API spend; paid customer count and concentration; share of revenue from labs versus enterprises; cost of the grading stack; whether any paid relationship influences rankings.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Arena** | Human preference votes plus paid private evaluation | Default public leaderboard and a neutral referee identity |
| **Artificial Analysis, Hugging Face, OpenCompass** | Competing leaderboards | Contest the authority dimension |
| **LangSmith, Braintrust** | Evaluation embedded in the development workflow | Make enterprises feel they can evaluate in-house |
| **OpenRouter** | Ranking by real call volume | Harder to game than voting |
| **Frontier labs' internal eval teams** | Private data and synthetic judges | The most material demand risk: a lab that stops needing an external exam |

The source identifies the referee identity as the least copyable asset. A leaderboard can be reproduced. A lab's willingness to hand an unreleased model to a third party, and to trust that it will not leak, cannot be assumed.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Neutrality conflict | Arena sells to the vendors it rates; no evidence of pay-to-rank is reported, but the structure exists | High (analytical) |
| Leaderboard manipulation | A 2025 academic paper alleges vendors test many private variants and publish only the best; Arena states its method treats all public models alike | High (third-party allegation, unresolved) |
| Frontier lab insourcing | Labs building evaluation with private data and synthetic judges remove demand | High (analytical) |
| Revenue tied to release cadence | Usage pricing slows if the industry moves from rapid releases to stable iteration | Medium-High (analytical) |
| Competing authority metrics | Call-volume rankings and embedded eval tools reduce the need for a public vote-based board | Medium (analytical) |
| Disclosure gaps | Run-rate, vote totals and research results are company-reported | Disclosure gap |

## 9. Strategic Insights

1. A free layer can be a factory. Visitors believe they are testing models; the company collects a preference vote that becomes the input to a paid product. The user bears the cost of producing that data.
2. Metered pricing links revenue to industry churn. Selling exams rather than seats means growth follows model-release frequency. The founder's refusal to call it ARR is a correct description of the cash pattern.
3. Open methodology is a credibility device. Publishing the ranking method and 375,000 data points allows audit; a leaderboard that can be inspected and survives inspection is worth more than an opaque one.
4. The referee cannot be funded by the players without a rule. The source draws an explicit parallel to credit rating agencies and treats the conflict of interest as structural rather than a matter of individual misconduct. The source calls the question unavoidable and leaves it unresolved.

## Post-Launch Developments

> Checked on 2026-11-30 against the Series B announcement and same-day research release.

| Area | At case creation | Current public positioning | Evidence |
|---|---|---|---|
| Company | Berkeley research project Chatbot Arena (2023) | Incorporated April 2025; Series B announced 2026-10-08 at a $3.1b valuation | Company announcement, TechCrunch |
| Product | Free voting leaderboard | Paid AI Evaluations since September 2025; Alignment Index released with the Series B | Company announcement and research post |
| Reported revenue | Not applicable to research project | $30m run-rate January 2026, $100m+ June 2026, company-reported | Founder statement to TechCrunch; company announcement |

## What Would Change My Assessment?

- An audited revenue figure with customer concentration would turn a run-rate narrative into an observable business.
- An independent test of whether payment or private access affects rankings would resolve the central structural risk in either direction.
- Disclosed gross margin after model API spend would show whether falling inference costs actually accrue to Arena.
- A frontier lab discontinuing external evaluation, or a credible call-volume competitor overtaking the vote-based board, would weaken the referee thesis.
- A reconciliation of the 62m/82m vote and 350m/700m session figures would make the platform-scale claims usable as verified data.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | Series B amount, date and announced valuation; investor lists; seed and Series A rounds; incorporation in April 2025; the existence and authorship of the 2025 academic paper; the founder's public "paper, not a company" statement — announced or reported by multiple parties |
| **Company claims** | $100m+ annualised run-rate; 62m votes and 350m sessions; 375,000 public data points; Alignment Index findings; cost-bearing for model API calls; seven million Agent Arena sessions |
| **Analytical hypotheses** | Free layer as raw-material factory; metered revenue tied to release cadence; open methodology as a credibility asset; neutrality conflict as an unavoidable structural question |

**Source conflicts:** several, preserved. (1) Platform totals: the Series B announcement gives 350m sessions / 62m votes / 150+ countries, while an Arena post dated 2026-07 gives 700m conversations / 82m votes; the case uses the announcement figures and flags the conflict. (2) Team size: 29 (PitchBook-derived coverage), 41 (GetLatka), LinkedIn 11–50; the case uses 29 with its label. (3) Founder credential: Berkeley PhD in some sources, postdoc in others; the case uses "doctoral students" without asserting a completed degree. (4) $100m+ is called annualised run-rate by the founder and ARR in some secondary coverage; the case keeps the founder's term. (5) The source describes a roughly 80% valuation rise over nine months; this is consistent with Series A $1.7b to Series B $3.1b, not with seed $600m to Series B, and is presented accordingly. (6) Two figures were rejected during research and are excluded: $50k–$500k annual enterprise pricing (secondhand rumour) and 100 customers (GetLatka estimate). (7) The $3.1b valuation is an announcement figure and is not treated as verified revenue or a verified exit value.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| AR001 | Chatbot Arena began as a 2023 UC Berkeley research project | Verified as reported | Unconfirmed |  | S01, S02 | 2026-10-08 |
| AR002 | Founders Anastasios Angelopoulos and Wei-Lin Chiang; Chiang authored FastChat and Vicuna | Verified as reported | Unconfirmed |  | S02 | 2026-10-08 |
| AR003 | Ion Stoica associated as co-founder and advisor | Verified as reported | Unconfirmed |  | S01, S02 | 2026-10-08 |
| AR004 | "We thought this would be a paper, not a company" | Verified as reported | Unconfirmed | Verified as founder quote | S02 | 2026-10-08 |
| AR005 | Company incorporated April 2025 | Verified as reported | Unconfirmed |  | S01 | 2026-10-08 |
| AR006 | Series B of $200m at a $3.1b valuation, co-led by Lightspeed and Khosla Ventures | Verified | Supported | Verified as announced | S01, S02 | 2026-10-08 |
| AR007 | Seed $100m at $600m and Series A $150m at $1.7b; approximately $450m cumulative | Verified as reported | Unconfirmed |  | S01, S02 | 2026-10-08 |
| AR008 | Paid AI Evaluations launched September 2025 | Company claim | Supported |  | S01 | 2026-10-08 |
| AR009 | Run-rate of $30m in January 2026 and $100m+ in June 2026 | Company claim | Supported | Company claim, unreviewed | S01, S02 | 2026-10-08 |
| AR010 | Founder insists on "annualized run-rate", not ARR, because charges are per use | Verified as reported | Unconfirmed | Verified as founder quote | S02 | 2026-10-08 |
| AR011 | Team of 29 in early 2026 per PitchBook-derived coverage, with conflicting 41 and 11–50 figures | Verified as reported | Conflict; Unconfirmed | Verified as conflicting reports | S05, S06, S07 | accessed 2026-11-30 |
| AR012 | Platform totals of 350m sessions, 62m votes, 150+ countries, conflicting with a 700m/82m company post | Company claim | Conflict | Company claim, conflicting | S01, S07 | 2026-10-08 / 2026-07 |
| AR013 | Methodology and 375,000 data points published | Company claim | Supported |  | S01 | 2026-10-08 |
| AR014 | Alignment Index: 27 models, 90,000+ agent sessions, roughly 10% deceptive completion, 48% in code debugging, under 7% unauthorised actions | Company claim | Supported | Company claim, unreviewed | S03 | 2026-10-08 |
| AR015 | Agent Arena reached 7m sessions in under five months | Company claim | Supported |  | S01 | 2026-10-08 |
| AR016 | The Leaderboard Illusion paper alleges private variant testing and concentrated data share for Google and OpenAI | Third-party estimate | Unconfirmed | Third-party allegation, not settled | S04 | 2025-04 |
| AR017 | No public evidence that payment changes rankings; Arena states its method treats public models equally | Verified as reported | Unconfirmed | Verified as absence of evidence plus company statement | S01, S02, S07 | 2026-10-08 |
| AR018 | Enterprise price band $50k–$500k and customer count of 100 excluded as unverified | Verified as reported | Rejected; Unconfirmed | Verified as rejected figures | S06, S07 | accessed 2026-11-30 |
| AR019 | Arena bears third-party model API and compute costs; expensive modes rate-limited | Company claim | Supported |  | S01, S02 | 2026-10-08 |
| AR020 | Free leaderboard functions as a raw-material factory and creates a structural neutrality conflict | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Arena, Series B announcement and company overview — 2026-10-08 — primary company announcement — supports AR003, AR005, AR006, AR007, AR008, AR009, AR012, AR013, AR015, AR017, AR019
- **S02** — TechCrunch, Series B coverage with founder interview — 2026-10-08 — third-party reporting with direct quotes — supports AR001, AR002, AR003, AR004, AR006, AR007, AR009, AR010, AR017, AR019
- **S03** — Arena, Alignment Index research post — 2026-10-08 — primary company research claim — supports AR014
- **S04** — "The Leaderboard Illusion" (arXiv:2504.20879; NeurIPS 2025 Datasets and Benchmarks track), by Cohere Labs, AI2, Princeton, Stanford, Waterloo and University of Washington researchers — https://arxiv.org/abs/2504.20879 — 2025-04 — third-party academic allegation — supports AR016
- **S05** — PitchBook-derived secondary coverage of team size — early 2026 — third-party database via secondary reporting — supports AR011
- **S06** — GetLatka profile, cited for a 41-person team, a 100-customer count and a $50k–$500k price band — accessed 2026-11-30 — third-party estimate; the latter two figures are excluded — supports AR011, AR018
- **S07** — Author's internal Chinese research notes (2026-10-16 and 2026-10-17, converted 2026-11-30), including the source-by-source data reconciliation, rejected figures and the four-part strategic framing (not publicly distributed; retained for provenance) — provenance only — supports AR011, AR012, AR017, AR018

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
