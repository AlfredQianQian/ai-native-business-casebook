---
title: "Fish Audio — From a bedroom GPU to a $21m revenue run rate"
description: "How does an open-source community become a paid API business?"
---

# Fish Audio — Open Source for Distribution, Metered API for Revenue

## Case Metadata

| Field | Value |
|---|---|
| Category | AI speech · Text-to-speech and voice conversion API · Chinese-founded outbound playbook |
| Company Status | Active |
| Verification Status | Needs Re-verification (ARR and user counts company-reported; pricing and licence terms verified as published) |
| Case Created | 2026-10-21 |
| Case Created (Casebook entry) | 2026-11-30 |
| Case Updated | 2026-11-30 |
| Sources Last Checked | 2026-11-30 (seed round corroborated by primary blog and press; pricing, API billing and licence terms checked on official pages 2026-10-21) |
| Research Question | How did a bedroom open-source project become a $21m-ARR API business in one year, and what does the licence tiering actually protect? |
| Method | Structured case research with a claim-level Evidence Register and controlled evidence vocabulary (see README). |
| Provenance | Converted from the author's Chinese research notes, v1.1 (2026-10-21), with a first-party source re-check dated 2026-11-30. Non-public notes are labelled below. |

## Quick Reference

- **Company:** Fish Audio (Chinese operating entity in Shanghai; US entity Hanabi AI Inc.)
- **Industry:** AI speech generation; text-to-speech and voice-agent infrastructure
- **Business Model:** `usage-based-platform` (metered API) with `subscription` tiers (see TAXONOMY §2)
- **AI Position:** `application-delivery` — AI produces and runs the artefact the customer buys (see TAXONOMY §1)
- **Economic Value Capture Mechanism:** `application-delivery` — the generated voice is the product, delivered through API calls and paid tiers (see TAXONOMY §7)
- **Key Finding:** Open source bought distribution and a preference dataset; the paid API and licence tiering converted that distribution into revenue. The business-model question is whether the licence wall holds as the open model improves.
- **Evidence Limitation:** ARR, user counts, community model count and blind-listening rankings are company-reported. The voice-authorization takedown time is a company statement, not independently verified. GitHub star counts and cloning-sample length differ across sources.
- **Last Source Check:** 2026-11-30
- **Canonical Source:** https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/cases/fish-audio.md

## 1. Company Profile

| Item | Detail | Status |
|---|---|---|
| Company | Fish Audio — AI speech API; Chinese operating entity in Shanghai, US entity Hanabi AI Inc., headquartered in Palo Alto | Verified as reported |
| Chief Scientist | Shijia Liao, born after 2000; Maryland CS, former NVIDIA visual-model researcher; left NVIDIA 2024-07 | Verified as reported |
| CEO | Rissa Cao, formerly Amazon Alexa and Meta speech AI; co-founder of PixAI | Company statement |
| Origin | Fish Speech, an open-source speech project trained on a single consumer RTX 4090 in a bedroom | Verified as reported |
| Seed | $52m, 2026-07, co-led by Coreline Ventures and Capital Today; participants include 359 Capital, Play Time, HF0, 645 Ventures, Parable, Carya and Alphalist | Verified (primary + press) |
| Team | 22 people at the first anniversary; about three a year earlier | Company claim |
| Scale | 8m+ platform users; 2m+ community voice models; five SOTA models (four TTS, one STT) | Company claim |
| Product | Fish Audio API and platform: text-to-speech, speech-to-text, and voice design; flagship model Drama 3 | Verified as published |

This case describes the business model only. It does not provide instructions for voice cloning, and it does not discuss any public figure's voice.

## 2. Problem & Market

Traditional voice production requires an actor, a studio, a director and post-production. Reported industry rates for a finished hour start around $300, and a change to a single line requires re-booking and re-recording. A language variant means another actor and another session.

Fish Speech started as an open-source project trained on a single consumer RTX 4090 in a bedroom. Fish Audio's stated position is that the industry spent a decade on reading characters correctly and little on speaking well. The company positions the product on expressive speech; intelligibility is treated as solved. A company-published line ("Five seconds is easy. Five minutes is the test.") is used to separate short demos from sustained performance. The commercial wedge is a metered API: text in, speech out. The company reports that enterprise and developer customers supply about two-thirds of revenue.

## 3. Business Model

| Element | Detail |
|---|---|
| Core product | A speech API sold by usage: text-to-speech, speech-to-text and voice design |
| Subscription tiers | Free (about 7 minutes/month), Plus $11/month, Pro $75/month, Max $749/month with ten seats, and custom Enterprise contracts |
| API billing | TTS $15 per million UTF-8 bytes (about $1.25 per audio hour at the company's own conversion); ASR $0.36/hour; Voice Design $0.01 per call |
| Enterprise options | On-premise deployment, zero data retention, SOC2, and an HIPAA-configurable option |
| Acquisition channel | Open-source Fish Speech repository, community voice models, Product Hunt placement and developer word of mouth |
| Revenue mix | Enterprises and developers about two-thirds of revenue (company statement via press) |
| Monetisation boundary | Community code is openly licensed; flagship model weights are under a research licence, with commercial production routed to the paid API |

The sequence is worth separating from the product description: open source created the distribution, the community voice library created a preference signal, the metered API created the cash flow, and enterprise contracts raised the average account value.

## 4. AI Architecture (Division of Labor)

| Component | Claimed capability | Status |
|---|---|---|
| Text-to-speech | Converts text into expressive speech; company reports an 83-language coverage figure | Verified as published (coverage figure disputed — see §10) |
| Voice design | Generates a new voice from a specification, billed per call | Verified as published |
| Speech-to-text | Transcription billed by the hour | Verified as published |
| Flagship models | Five SOTA models reported: four TTS, one STT; flagship Drama 3 | Company claim |
| Open-source base | Fish Speech repository with roughly 31k–33.3k stars depending on source and date | Conflicting — see §10 |
| Human role | Users supply the text and choose the voice; the platform supplies generation, metering and rights controls | Verified as product structure |

The community both distributes Fish Audio's product and supplies the preference signal for post-training. The company calls that loop a data flywheel: more users produce more signal about what listeners prefer. The case records it as a company claim, not an independently audited pipeline. On the model side, the company reports a Dual-AR design with a 4B Slow AR and a 400M Fast AR, 64 concurrent streams at over 8,000 tokens/s on H200 hardware, and a median first-audio latency of about 110 ms. These performance figures are company-reported; no independent benchmark was located.

Compliance boundary: the case records the existence of voice-generation and voice-design capabilities as commercial features. It does not describe how to create or misuse a voice sample, and it does not name any public figure in connection with the technology.

## 5. Human Capital

- A technical founder with a research background paired with a CEO from large speech-AI organisations — the reported division is technology and growth.
- A 22-person team at the one-year mark, up from about three, with $21m ARR attributed to that team (company claim).
- No audited headcount-cost data; the $950k-per-person figure circulating in secondary coverage is an arithmetic derivation from company-reported ARR, not a disclosed efficiency metric.
- The community of contributors is not counted as staff, but it is material to both distribution and the claimed preference flywheel.

## 6. Unit Economics

> **ARR, user counts and revenue mix are company-reported. No audited accounts were located. Pricing and API rates below are verified as published.**

- Reported ARR path: $400k (early 2025) → $5m (2025-04) → $10m (2026-02) → $21m (2026-07). Only the endpoints are company-published; the intermediate nodes are press figures consistent with them.
- Reported team: about three people a year earlier, 22 at the seed announcement.
- Derived output per person: roughly $950k, calculated from company-reported ARR and headcount. This is an analytical derivation, not a disclosed figure.
- Pricing architecture: subscription tiers for individuals and small teams, per-byte TTS and per-hour ASR for developers, custom contracts for enterprise.
- Structural cost claim: voice generation has near-zero marginal cost per additional call once a model is trained, so usage revenue scales without proportional headcount. This is a company-side description, not a measured gross-margin figure.
- Comparison used in the company's positioning: a finished hour of studio voice-over reported around $300 versus about $1.25 per generated hour at the API's own conversion. The $300 figure is an industry estimate, not a single sourced price.

**Verification needed:** audited ARR and gross margin; the share of revenue from subscriptions versus API versus enterprise contracts; actual inference cost per generated hour; retention of community users after licence tiering; and independent measurement of the blind-listening rankings.

## 7. Competitive Landscape

| Player | Model | Position |
|---|---|---|
| **Fish Audio** | Open-source base plus metered API and licence tiering | Developer distribution converted into paid usage |
| **ElevenLabs** | Large speech platform; press reports 580 staff, $500m ARR, $11bn valuation and 41% of Fortune 500 usage | Scale and enterprise procurement as a trust signal |
| **Traditional voice production** | Actors, studios, directors, post-production | The cost benchmark the API displaces |
| **Other open speech models** | Public model weights and weights with research-only licences | Compete for the same developer attention |
| **Platform-native speech features** | Bundled into video, agent and call products | Can absorb the API layer |

The company reports that S2.1 Pro won 66% blind-listener preference against competing models and held the top TTS-Arena position for seven months. Those are company-reported figures, not independent benchmarks. Developer reputation from the open-source Fish Speech repository is the other reported edge. ElevenLabs is far larger at the procurement table, with reported $500m ARR and 41% of Fortune 500 usage, so the conversion of listener preference into enterprise contracts remains untested.

## 8. Risks

| Risk | Basis | Level |
|---|---|---|
| Voice authorization | The community permits user-uploaded voices; unauthorized voice cloning is a reported dispute. The company says it runs an automated takedown process and that a creator's submission can be handled in as little as three minutes — this is a company statement, not independently verified | Material — unverified |
| Open-source cannibalisation | A stronger community model weakens the case for paying for the API; licence tiering is the current defence | Medium-High (analytical) |
| Enterprise trust gap | Reported competitor scale is far larger at the procurement table | Medium (analytical) |
| Claim hygiene | ARR, user count, blind-listening preference and takedown speed are all company-reported | Disclosure gap |
| Regulatory direction | Voice-generation rules are tightening in multiple jurisdictions; platforms are adding authorization checks | Medium (analytical) |
| Price compression | Per-unit speech generation prices can fall as model costs fall | Medium (analytical) |

## 9. Strategic Insights

1. **Open source bought the distribution.** A public repository reached developers and the game and anime communities; metered access and enterprise terms turned that reach into revenue.
2. **The licence wall is the defence.** Flagship weights stay outside commercial use, so production runs through the paid API. Whether that wall holds is a legal and product question; a better model alone would not settle it.
3. **Sell the result the buyer values.** The company positions on expressive speech and leaves transcription accuracy to the side. That is a claim about buyer preference, not a benchmark score.
4. **Rights enforcement is a cost line.** A generated-speech business has to pay for authorization and takedown work alongside inference. The company states a three-minute takedown; the case records no independent verification of that claim.
5. **The $950k revenue-per-person figure is derived.** It comes from company-reported ARR and a 22-person team. Without audited margin, it says nothing about durability.

## Post-Launch Developments

> **Checked:** 2026-11-30 against the company's seed announcement, official pricing and API documentation, and first-party press confirmation of the funding round.

| Area | At open-source launch | Current public record | Evidence |
|---|---|---|---|
| Product | Fish Speech open-source model | Five SOTA models; flagship Drama 3; TTS / voice design / STT product tabs | Company blog + homepage |
| Revenue | None disclosed | ARR 0 → $21m in one year (company-reported) | Company blog + press |
| Funding | Bootstrapped; single consumer GPU | $52m seed, 2026-07, co-led by Coreline Ventures and Capital Today | Company blog + press |
| Licensing | Open code | Community licence plus research-only flagship weights; commercial use through paid API | Repository licence notice |
| Rights controls | Not disclosed in early materials | Automated takedown stated; three-minute handling claimed | Company statement via press |

## What Would Change My Assessment?

- **Audited ARR and gross margin** would convert the central growth figure from a company claim to a verified fact.
- **Independent blind-listening results** would test whether "expressive speech" holds up beyond the company's own ranking.
- **A signed enterprise contract with disclosed value** would show whether the company can move beyond developer usage.
- **Verified takedown performance and authorization rates** would change the assessment of the rights-control layer from a company statement to an observable control.
- **Relaxation of the flagship weights' research licence** would test the "licence tiering is the wall" thesis directly.

## 10. Evidence Standard + Sources

| Category | Examples in this case |
|---|---|
| **Verified facts** | $52m seed round and investor list; 2026-07 timing; published pricing tiers and API rates; licence notices; partner logos — primary company pages plus press confirmation |
| **Company claims** | ARR of $21m; 8m users; 2m community voice models; five SOTA models; seven months of blind-listening leadership and 66% preference; two-thirds of revenue from enterprises and developers; the three-minute voice-takedown process |
| **Analytical hypotheses** | Open source as distribution; licence tiering as the durable wall; revenue per person as a derived rather than disclosed metric |

**Source conflicts and rejected claims (retained, not reconciled):**

- **Voice authorization and takedown** — the community allows user-uploaded voices and unauthorized cloning is a reported dispute. The company states it uses an automated takedown process and that a creator's submission can be handled in as little as three minutes. This is a company self-report, not independently verified, and is recorded here as a claim rather than a control that has been confirmed.
- **Seed round** — $52m is confirmed by the company blog and first-party press. An earlier working-note reference to a different round size was a cross-case transcription error and is rejected, not reconciled.
- **GitHub stars** — roughly 31k–33.3k depending on source and date (first-party screenshot 33.3k; secondary sources 31k–33k). No single figure is adopted.
- **Role naming** — earlier Chinese working notes flagged a CTO-name conflict; the current first-party record names Shijia Liao as Chief Scientist and Rissa Cao as CEO. The earlier conflict is retained as an unresolved provenance item.
- **Cloning sample length** — sources range from about five to fifteen seconds. The case does not adopt a specific figure and gives no procedural detail.
- **Language coverage** — 83 languages in the platform description versus "more than 30" in the public hook. Both are retained.
- **Industry voice-over rate** — about $300 per finished hour is an industry estimate, not a single sourced price.
- **Derived figures** — $950k revenue per person is calculated from company-reported inputs and is not a disclosed metric.

### Evidence Register

Stable IDs for the material claims in this case. `Derived` means author inference, not a source.

| ID | Claim | Evidence Type | Evidence Status | Evidence Note | Source | Source Date |
|---|---|---|---|---|
| FA001 | $52m seed round, 2026-07, co-led by Coreline Ventures and Capital Today, with seven named participants | Verified | Supported |  | S01 / S06 | 2026-07-28 |
| FA002 | Team of 22 at the first anniversary, up from about three | Company claim | Supported |  | S01 | 2026-07-28 |
| FA003 | ARR from 0 to $21m in one year | Company claim | Supported |  | S01 / S06 | 2026-07-28 |
| FA004 | ARR nodes $400k, $5m and $10m before the $21m endpoint | Verified as reported | Unconfirmed | Verified as reported (media) | S08 | 2026-07 |
| FA005 | 8m+ users; 2m+ community voice models | Company claim | Supported |  | S01 / S05 | 2026-07-28 |
| FA006 | Five SOTA models: four TTS and one STT | Company claim | Supported |  | S01 | 2026-07-28 |
| FA007 | Shijia Liao, chief scientist, former NVIDIA researcher; Fish Speech trained on one consumer RTX 4090 | Verified as reported | Unconfirmed |  | S01 / S08 | 2024-07 |
| FA008 | Rissa Cao, CEO, formerly Amazon Alexa and Meta; PixAI co-founder | Company claim | Supported | Company statement | S01 / S08 | 2026-07-28 |
| FA009 | Fish Speech GitHub stars in the 31k–33.3k range across sources | Unconfirmed claim | Conflict | Source conflict retained (reclassified v2.4.0) | S04 / S08 | 2026-10-21 |
| FA010 | Subscription tiers: free, Plus $11, Pro $75, Max $749, Enterprise custom | Company claim | Supported | Verified as published | S02 | 2026-10-21 |
| FA011 | API rates: TTS $15/million bytes, ASR $0.36/hour, Voice Design $0.01/call | Company claim | Supported | Verified as published | S03 | 2026-10-21 |
| FA012 | Community licence; flagship weights under research licence; commercial use via paid API | Company claim | Supported | Verified as published | S04 | 2026-10-21 |
| FA013 | TTS-Arena first for seven months; 66% blind-listener preference for S2.1 Pro | Company claim | Supported |  | S01 / S08 | 2026-07-28 |
| FA014 | Enterprises and developers contribute about two-thirds of revenue | Company claim | Supported | Company claim via press | S06 | 2026-10 |
| FA015 | Partner logos including HeyGen, LiveKit, Retell, Sanas and OpenArt | Company claim | Supported | Verified as published | S05 | 2026-10-21 |
| FA016 | Language coverage: 83 in platform description versus "more than 30" in public hook | Verified as reported | Conflict | Conflicting | S05 / S07 | 2026-10-21 |
| FA017 | Voice-sample length estimates range from about five to fifteen seconds | Verified as reported | Conflict | Conflicting | S08 | 2026-10 |
| FA018 | User-uploaded voices raise an unauthorized-cloning dispute; company states automated takedown with handling as fast as three minutes | Company claim | Supported | Company claim — not independently verified | S07 | 2026-11-30 |
| FA019 | Earlier Chinese notes flagged a CTO-name conflict; current record names Shijia Liao and Rissa Cao | Unconfirmed claim | Unconfirmed | Unresolved provenance item | S09 | 2026-10-21 |
| FA020 | Finished studio voice-over reported around $300 per hour | Third-party estimate | Unconfirmed | Industry estimate, not single source | S08 | 2026-10 |
| FA021 | ElevenLabs reported at 580 staff, $500m ARR, $11bn valuation, 41% of Fortune 500 | Third-party estimate | Unconfirmed | Media claim | S08 | 2026-10 |
| FA022 | Open source as distribution, metered API as monetisation, enterprise contracts as uplift | Hypothesis | Supported |  | Derived | 2026-11-30 |
| FA023 | Licence tiering is the barrier against open-source cannibalisation | Hypothesis | Supported |  | Derived | 2026-11-30 |

### Sources

- **S01** — Fish Audio official blog, "5 Models, 22 People, 1 Year", and the seed-funding announcement — published 2026-07-28 — primary-source company statement — supports FA001, FA002, FA003, FA005, FA006, FA007, FA008, FA013
- **S02** — Fish Audio official pricing page — accessed 2026-10-21 — primary source — supports FA010
- **S03** — Fish Audio official API documentation, pricing section — accessed 2026-10-21 — primary source — supports FA011
- **S04** — Fish Speech GitHub repository and licence notice — accessed 2026-10-21 — primary source — supports FA009, FA012
- **S05** — Fish Audio homepage — accessed 2026-10-21 — primary source — supports FA005, FA015, FA016
- **S06** — The Paper, first-party confirmation of the seed round, ARR and revenue mix — published 2026-10 — third-party reporting — supports FA001, FA003, FA014
- **S07** — The Paper and platform reporting on voice-upload authorization and the company's takedown statement — checked 2026-11-30 — third-party reporting of a company claim — supports FA016, FA018
- **S08** — AITNT, Baidu Baike and related secondary coverage of ARR nodes, founders, rankings, sample lengths and competitor figures — checked 2026-10-21 — third-party reporting — supports FA004, FA007, FA008, FA009, FA013, FA016, FA017, FA020, FA021
- **S09** — Author's internal Chinese research notes, v1.1 (2026-10-21), including the data-caliber table, the CTO-name conflict and the four-part strategic framing (not publicly distributed; retained for provenance) — provenance only — supports FA019

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). For research and internal decision-making only; not investment advice. Licensed under [CC BY-NC 4.0](https://github.com/AlfredQianQian/ai-native-business-casebook/blob/main/LICENSE).*
