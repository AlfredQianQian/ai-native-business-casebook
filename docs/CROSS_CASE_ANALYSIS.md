---
title: "CROSS_CASE_ANALYSIS"
description: "Descriptive cross-case comparison. Not a theory and not a ranking."
---

# Cross-Case Analysis — Descriptive Comparison

This file compares the **current twenty-four cases**. It is deliberately descriptive: with 24 cases (25 company entities) the sample cannot support general claims about AI-native businesses. It can support clearer questions, consistent vocabulary, and a small number of bounded observations.

No theoretical framework, proposition, or model from separately prepared academic manuscripts is reproduced here. Additions to this file should stay within what the cases show; theoretical development belongs in those manuscripts.

Tags follow [`TAXONOMY.md`](TAXONOMY.md). Entity-level metadata is in [`DATASET.json`](DATASET.json).

## 1. Comparison table

| Entity | AI position | Human role | Main constraint | Value capture path |
|---|---|---|---|---|
| Gradient | `back-office` | `human-led` — CPA judgement and signature | Professional liability and CPA hours per client | Sells finished work; keeps the licensed human as the trust-bearing interface |
| Billow (launch) | `workflow` | `human-supervised` — exception review | Exception rate and integration maintenance | Sells automation into the professional's workflow |
| Billow (current) | `workflow` + direct service | `human-supervised` — CPA oversight claimed | Same, plus a second go-to-market motion | Combines tool positioning with an AI-accountant service narrative |
| Enjamb (launch) | `connection-layer` | `human-supervised` — pharma specialists | Validation, access and trust in closed systems | Sells the path into systems the customer will not replace |
| Enjamb (current) | `data-infrastructure` | `human-supervised` | Proprietary expert record; buyer shift to labs | Sells custom models, data, environments and evals |
| Explorium | `data-infrastructure` | `human-supervised` — analysts and sales teams | Value must be proved inside somebody else's workflow | Sells an input to a customer decision |
| Base44 | `application-delivery` | `human-led` — customer operates the result | Inference cost per unit of use | Sells the running artefact by subscription plus credits |
| Evos | `execution-layer` | `graded-autonomy` — earned and revocable | Stale rules, exception drift and human review minutes | Sells a completed operational outcome by task / role / function |
| Jasper (launch) | `front-office` | `human-supervised` — user edits output | Supplier owns the capability; user learning gap closes | Rents a temporary gap between model capability and user proficiency |
| Jasper (current) | `workflow` | `human-supervised` — approval and compliance | Enterprise procurement; larger competitors | Sells governance: what may be published, approval trail, accountability |
| Coconote | `front-office` | `human-led` — student checks material | Consent, accuracy, creator volatility | Chains a commodity capability into a complete paid study workflow |
| Bindwell | `back-office` | `human-supervised` — validation and field trials | Regulation, customer concentration, pre-revenue runway | Owns the molecule; licenses IP instead of selling the tool |
| Light Anchor | `execution-layer` | `human-supervised` — brand and supply judgement | Cross-brand transfer, platform fragility, metric clarity | One operating record compounds across multiple consumer brands |
| Unbabel | `workflow` | `human-supervised` — post-editors | Supplier capability becomes free | A quality gap that generative translation closed |
| EidonAI | `data-infrastructure` | `human-supervised` | Cost front-loaded, data price collapsed | Sold recorded demonstrations as a metered input |
| Fish Audio | `application-delivery` | `human-supervised` | Voice licensing and platform dependency | Open-source community feeds a metered API |
| Copperlane | `workflow` + `back-office` | `human-supervised` | Integration maintenance and exception rate | Removed the most expensive review step in origination |
| Corgi | `end-to-end` | `human-supervised` | Underwriting judgement and regulation | Sells a bound policy, not software |
| doola | `connection-layer` | `human-supervised` | Compliance rules and support load | Chains formation, tax and registered agent into one subscription |
| June | `front-office` | `human-led` | Signal quality vs dashboard noise | An analytical input to a product team's decision |
| Arena | `data-infrastructure` | `human-led` | Evaluation cost and preference bias | Sells a paid evaluation as a release decision input |
| Bizmark | `execution-layer` | `human-supervised` | Manufacturing exceptions and data access | Absorbs quoting and scheduling inside the customer's systems |
| Chatbase | `front-office` | `human-supervised` | Answer accuracy and support escalation | Packages a website-trained bot as a subscription |
| Higgsfield | `application-delivery` | `human-led` | Rented models and GPU cost | Orchestrates external models into a paid creative workspace |
| Polsia | `end-to-end` | `human-supervised` | Jurisdiction rules and trust | Chains a cross-border legal workflow into a subscription |
| 面壁 Pinea Pi | `application-delivery` | `human-led` | Hardware margin and channel | A model company delivers inference as a device |
| Fathom AI | `workflow` | `human-supervised` | Attribution and name collision | Agents encode a sales veteran's territory judgement |
| Naive | `connection-layer` | `human-supervised` | Agent-platform dependence | Sells the control layer between agents and business systems |

## 2. Where AI captures economic value — a working question

The most useful question emerging from these cases is:

> **Where does economic value accumulate in an AI-native business?**

The `economic_value_capture_mechanism` dimension in `TAXONOMY.md` records the candidate answers as a working vocabulary. A narrower version of the question asks what work AI performs: replacing labour, augmenting a professional, connecting systems, supplying an input, or delivering the final outcome.

The current cases illustrate all ten mechanisms in the taxonomy without proving that any one is superior:

1. **Augmenting a professional whose responsibility cannot be automated** (`professional-augmentation`) — Gradient. The scarce asset is the licensed human willing to sign.
2. **Automating inside a professional workflow** (`workflow-automation`) — Billow, Copperlane, Bizmark. The economic variable is how much work closes without human exception handling.
3. **Connecting systems the customer refuses to migrate** (`knowledge-data-infrastructure`) — Enjamb at launch. Institutional inertia becomes the entry ramp.
4. **Supplying an input to someone else's decision** (`decision-input`) — Explorium, June, Arena. Value depends on lift inside a workflow the vendor does not own.
5. **Delivering a running artefact** (`application-delivery`) — Base44, Fish Audio, Higgsfield. The customer pays for software or an API call, and inference cost sits inside the price.
6. **Completing an operation on the customer's behalf** (`operational-outcome`) — Evos, Corgi. The unit of sale is a finished operational result, not the tool that produced it.
7. **Renting a knowledge gap** (`borrowed-capability-arbitrage`) — Jasper at launch, Unbabel. Revenue came from users not yet able to use the model directly; the supplier closed the gap by distributing the same capability for free.
8. **Completing a workflow around a commodity input** (`workflow-completion`) — Coconote, doola, Polsia, Fathom AI. The capability was available everywhere; the paid unit was the chain around it.
9. **Owning the asset the AI produces** (`ip-licensing`) — Bindwell. The company stopped selling model access and now licenses molecules found by its own models; revenue waits on validation and regulation.
10. **Compounding a shared operating record** (`shared-operating-platform`) — Light Anchor. Value comes from reusing one brand's decisions across many brands, so coordination cost need not grow with headcount.

v0.3.0 introduced `economic_value_capture_mechanism` in `TAXONOMY.md`; v1.0.0 extends it to ten values. The mechanisms sharpen the contrast: a margin that depends on **what the user does not yet know** (Jasper) is structurally different from one that depends on **work the user does not want to assemble** (Coconote), **an asset the model creates** (Bindwell), or **a record that gets more useful with every unit** (Light Anchor). The first can be closed by the supplier; the others must be replicated by a competitor.

These are **descriptions of mechanisms**, not a ranking. The sample contains too few companies, no matched cohorts, and no audited unit economics for most entities.

## 3. Observations bounded by this sample

- **Human responsibility does not disappear when AI enters the workflow.** It moves. Gradient keeps it in front, Billow retains CPA oversight, Enjamb keeps specialist approval, and Evos makes it a gate that governs autonomy. Only Base44 places the artefact directly with the user, and its invoice cost still appears in gross margin.
- **Pricing follows what is delivered.** Fixed monthly fees appear where the deliverable is professional work; usage credits where the deliverable is a tool; task / role tiers where the deliverable is an operation. This is an observed alignment in five cases, not a general rule.
- **Positioning is not a stable classification input.** Billow and Enjamb both changed their public story within months. Any taxonomy row therefore carries a date, and a change creates a second row rather than overwriting the first.
- **A negative case prevents a success-only narrative.** Explorium's closure and Base44's growth under Wix are kept together precisely so that outcome cannot be reduced to one founder trait. The public evidence supports structural differences, not a causal proof. Jasper adds a second negative case with a different mechanism: not closure, but a valuation reset forced by the supplier entering the market.
- **Rejected and conflicting claims are part of the record, not noise.** The Jasper case rejects the widely circulated "$120m → $55m ARR" figure for lack of audit support; the Coconote case retains both the founder-reported $6.7m ARR and a competitor's $200k MRR without averaging them. A case library that silently drops inconvenient numbers is not a research source.
- **The most transferable single observation comes from Evos:** autonomy is earned and revocable, not switched on at deployment. This is a design principle visible in one case, not an industry finding.

## 4. What this sample does NOT support

- Which AI-native model achieves better margins at scale.
- Whether professional firms or end customers are the better buyer.
- Whether AI position correlates with valuation or growth.
- Whether the companies described will sustain their current economics.
- Any causal claim about why Explorium shut down or why Base44 grew.

Each of these needs more cases, comparable definitions, and audited financial evidence.

## 5. Research questions for future cases

As the collection grows, add cases that help answer:

1. Which business models remain dependent on scarce licensed humans, and which remove that dependency?
2. How does the exception rate affect delivered margin in workflow automation?
3. When does a connection layer become a durable asset versus a maintenance burden?
4. How does pricing shift as autonomy moves from supervised to graded?
5. In input products, how is value measured inside the customer's workflow — and who captures it?

Do not promote these from questions to findings until the sample and evidence standards support it.

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qqian/). Licensed under [CC BY-NC 4.0](LICENSE).*
