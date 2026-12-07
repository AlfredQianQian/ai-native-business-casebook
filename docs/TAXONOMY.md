---
title: "TAXONOMY"
description: "Controlled vocabulary for AI position, business model, human relationship, pricing, customer, deliverable, and value capture."
---

# AI-Native Business Taxonomy

A controlled vocabulary for describing cases consistently as the collection grows. Tags are **descriptive**, not evaluative: assigning `back-office` or `outcome-based` does not imply that a model is better or that a business works.

Use these values in `INDEX.md`, `DATASET.json`, and each case's `Quick Reference`. Where a company spans two categories, record one `primary` value and one or more `secondary` values; explain the reason in the case.

### Field semantics in `DATASET.json`

Each entity carries two classification fields, and they answer different questions:

| Field | Shape | What it is for |
|---|---|---|
| `classification` | Flat object; every dimension is an array | The **current** state as of that entity's `classification_as_of`. Use this when you only need the present classification. |
| `classification_history` | Array of dated records with `period`, `as_of`, `primary`, `secondary` | The **time-stamped** record. Use this for any comparison across time. Its last record is the current state and equals `classification`. |

The case-level `classification` is a convenience union of all entities in that case. For the paired case, read the two entities separately — the case-level union is not a company.

## 1. AI Position in the Value Chain (`ai_position`)

| Value | Meaning |
|---|---|
| `back-office` | AI performs internal work; the client interacts with a human |
| `front-office` | AI interacts with the client or end user directly |
| `workflow` | AI works inside the professional's own workflow |
| `connection-layer` | AI connects existing systems without replacing them |
| `execution-layer` | AI performs operating tasks inside the customer's systems |
| `application-delivery` | AI produces and runs the artefact the customer buys |
| `data-infrastructure` | AI-enabled data is an input to someone else's decision |
| `end-to-end` | AI covers the full process from request to delivered result |

## 2. Business Model (`business_model`)

| Value | Meaning |
|---|---|
| `ai-native-service` | Service delivered by an AI-native organisation, with humans retaining judgement |
| `ai-enabled-service` | Existing service model with AI improving delivery cost or speed |
| `ai-tooling` | Automation sold to professionals or enterprises |
| `usage-based-platform` | Access metered by calls, credits, or volume |
| `subscription` | Recurring access to a product |
| `outcome-based-service` | Charged against a task, role, or completed outcome |

## 3. Human Relationship (`human_relationship`)

| Value | Meaning |
|---|---|
| `human-led` | A named human owns judgement and responsibility; AI supports |
| `human-supervised` | AI acts; humans review exceptions or outputs |
| `graded-autonomy` | Autonomy is earned progressively and remains revocable |
| `ai-led` | AI acts within a scoped domain with limited human intervention |

## 4. Pricing (`pricing`)

| Value | Meaning |
|---|---|
| `subscription` | Fixed recurring fee |
| `usage-based` | Credits, calls, or metered consumption |
| `outcome-based` | Task, role, or result based |
| `transaction-based` | Fee tied to a transaction or processed value |

Unreported pricing is **not** a value of this dimension. When no reliable public pricing mechanism exists, the `pricing` dimension is omitted from that entity's current classification and the absence is recorded in `evidence_gaps.pricing` in `DATASET.json`. `not-disclosed` was removed in v2.0.0.

## 5. Customer Type (`customer_type`)

| Value | Meaning |
|---|---|
| `enterprise` | Large organisations |
| `smb` | Small and mid-size businesses |
| `individual` | Individual users or founders |
| `professional-firm` | Accountancy, law, audit, or similar firms |
| `research-lab` | AI / robotics or R&D laboratories |

## 6. Deliverable (`deliverable`)

| Value | Meaning |
|---|---|
| `software` | A tool or running application |
| `completed-work` | Finished professional work product |
| `decision` | An input to a customer decision |
| `outcome` | An operational result completed on the customer's behalf |
| `data` | Records, environments, or evaluations |
| `physical-device` | A physical product that carries the model capability; priced as a one-time purchase |

## 7. Candidate Economic Value-Capture Logics (`economic_value_capture_mechanism`)

Added in v0.3.0. This dimension asks **where the money is actually made**, not what the product does. Its ten values are **candidate logics under examination**, not a validated taxonomy of mechanisms and not a quality ranking.

Three boundaries apply when using these values:

1. Ten candidate logics are not ten verified stable types. Four are each observed in a single entity and must be described as candidates only.
2. A single case matching a logic does not establish that logic's prevalence or generality.
3. The value `application-delivery` is currently identical to a value in `ai_position` for six entities. Until that construct overlap is resolved, its frequency must not be interpreted as an established cross-case finding. See the [Construct Audit](docs/methodology/CONSTRUCT_AUDIT.md) and [Coding Protocol](docs/methodology/CODING_PROTOCOL.md). These are descriptive working documents: they record proposed revisions and re-coding rules, and do not change the published schema.

| Value | Meaning |
|---|---|
| `professional-augmentation` | AI lowers delivery cost; a licensed human retains judgement and liability |
| `workflow-automation` | Automation sold into an existing professional workflow |
| `knowledge-data-infrastructure` | The recorded expertise or data is the asset; the interface changes with the buyer |
| `decision-input` | AI supplies an input to someone else's decision |
| `application-delivery` | AI produces and runs the artefact the customer buys |
| `operational-outcome` | Charged against an operational result completed on the customer's behalf |
| `borrowed-capability-arbitrage` | Revenue from the gap between model capability and user proficiency; the supplier can close it |
| `workflow-completion` | Value from chaining a commodity capability into a complete paid workflow |
| `ip-licensing` | AI produces an owned asset (e.g. a molecule); revenue comes from licensing the IP, not selling the tool |
| `shared-operating-platform` | One operating record compounds across multiple units (brands, sites, teams); scale comes from reuse, not per-unit labour |

## Current case mapping

| Case / entity | AI position | Business model | Human relationship | Pricing | Customer | Deliverable | Value capture |
|---|---|---|---|---|---|---|---|
| Gradient | `back-office` | `ai-native-service` | `human-led` | `subscription` | `smb` | `completed-work` | `professional-augmentation` |
| Billow — launch | `workflow` | `ai-tooling` | `human-supervised` | — | `professional-firm` | `completed-work` | `workflow-automation` |
| Billow — current | `workflow` + `front-office` | `ai-tooling` + `ai-native-service` | `human-supervised` | `subscription` | `professional-firm`, `smb` | `completed-work` | `workflow-automation` |
| Enjamb — launch | `connection-layer` | `ai-tooling` | `human-supervised` | — | `enterprise` | `completed-work` | `knowledge-data-infrastructure` |
| Enjamb — current | `data-infrastructure` | `ai-tooling`¹ | `human-supervised` | — | `research-lab` | `data` | `knowledge-data-infrastructure` |
| Explorium | `data-infrastructure` | `usage-based-platform` | `human-supervised` | `usage-based` | `enterprise` | `data` | `decision-input` |
| Base44 | `application-delivery` | `subscription` | `human-led` | `subscription`, `usage-based` | `smb`, `individual` | `software` | `application-delivery` |
| Evos | `execution-layer` | `outcome-based-service` | `graded-autonomy` | `outcome-based` | `smb` | `outcome` | `operational-outcome` |
| Jasper — launch | `front-office` | `subscription` | `human-supervised` | `subscription` | `smb`, `individual` | `software` | `borrowed-capability-arbitrage`³ |
| Jasper — current | `workflow` | `ai-enabled-service` | `human-supervised` | — | `enterprise` | `completed-work` | `workflow-automation` |
| Coconote | `front-office` | `subscription` | `human-led` | `subscription` | `individual` | `completed-work` | `workflow-completion` |
| Bindwell | `back-office` | `ai-tooling`² | `human-supervised` | — | `enterprise` | `data` | `ip-licensing` |
| Light Anchor | `execution-layer` | `ai-native-service` | `human-supervised` | — | `smb` | `completed-work` | `shared-operating-platform` |
| Unbabel | `workflow` | `ai-enabled-service` | `human-supervised` | — | `enterprise` | `completed-work` | `borrowed-capability-arbitrage` |
| EidonAI | `data-infrastructure` | `usage-based-platform` | `human-supervised` | `usage-based` | `research-lab` | `data` | `knowledge-data-infrastructure` |
| Fish Audio | `application-delivery` | `usage-based-platform`, `subscription` | `human-supervised` | `usage-based`, `subscription` | `individual`, `enterprise` | `software` | `application-delivery` |
| Copperlane | `workflow`, `back-office` | `ai-native-service` | `human-supervised` | — | `professional-firm` | `completed-work` | `workflow-automation` |
| Corgi | `end-to-end`, `execution-layer` | `ai-native-service` | `human-supervised` | — | `smb` | `outcome` | `operational-outcome` |
| doola | `connection-layer`, `workflow` | `subscription` | `human-supervised` | `subscription` | `smb`, `individual` | `completed-work` | `workflow-completion` |
| June | `front-office` | `subscription` | `human-led` | `subscription` | `smb`, `enterprise` | `decision` | `decision-input` |
| Arena | `data-infrastructure` | `usage-based-platform` | `human-led` | `usage-based` | `enterprise`, `research-lab` | `decision` | `decision-input` |
| Bizmark | `execution-layer` | `ai-native-service` | `human-supervised` | — | `smb` | `completed-work` | `workflow-automation` |
| Chatbase | `front-office` | `subscription` | `human-supervised` | `subscription` | `smb` | `software` | `application-delivery` |
| Higgsfield | `application-delivery` | `subscription`, `usage-based-platform` | `human-led` | `subscription`, `usage-based` | `individual`, `enterprise` | `software` | `application-delivery` |
| Polsia | `end-to-end` | `subscription` | `human-supervised` | `subscription` | `individual`, `smb` | `completed-work` | `workflow-completion` |
| Mobvoi | `application-delivery` | `ai-enabled-service` | `human-led` | `transaction-based` | `individual`, `enterprise` | `physical-device` | `application-delivery` |
| EssilorLuxottica × Meta | `application-delivery` | `ai-enabled-service` | `human-led` | `transaction-based`, `subscription` | `individual` | `physical-device` | `application-delivery` |
| 面壁 Pinea Pi | `application-delivery` | `ai-tooling` | `human-led` | `transaction-based` | `individual`, `professional-firm` | `physical-device` | `application-delivery` |
| Fathom AI | `workflow` | `subscription` | `human-supervised` | `subscription` | `smb`, `individual` | `completed-work` | `workflow-completion` |
| Naive | `connection-layer` | `usage-based-platform` | `human-supervised` | `usage-based` | `individual`, `smb` | `software` | `application-delivery` |

¹ Enjamb's current revenue model is **not disclosed**. `ai-tooling` describes the product shape (data, environments, evals, custom models), not a verified billing mechanism. The `usage-based-platform` label was removed in v0.2.1 to avoid implying an undisclosed billing model. Authoritative records are in `DATASET.json`: `classification` for the current state and `classification_history` for the dated launch/current comparison.

² Bindwell's `ai-tooling` describes the internal product shape (Foldwell / PLAPT / APPT); billing is **not disclosed** and revenue is expected from IP licensing, not tool sales. It does not imply a verified subscription or usage model.

³ Jasper's launch-era value capture is recorded as `borrowed-capability-arbitrage` because the reported gross margin came from a temporary gap between model capability and user proficiency, not from a proprietary asset. The current value capture moves to governance/workflow. See `cases/jasper.md`.

## Rules for use

1. Assign tags from **public evidence at `sources_last_checked`**, not from the company's self-description alone.
2. A positioning change creates a second tag row with a date, as with Billow and Enjamb — it does not erase the earlier row.
3. **A tag retained in history is not automatically a current tag.** If a value describes only the earlier positioning (for example Enjamb's `connection-layer`, `enterprise` and `completed-work`), keep it in the `launch` record and remove it from the entity's current `classification` and from the current record's `secondary`. Only carry a secondary tag forward when the case evidence supports it as currently valid — as with Billow's `front-office` and `smb`, or Base44's `usage-based` and `individual`.
4. For paired cases, classify each entity separately; see Explorium and Base44 above.
5. Do not aggregate tags into rankings. Cross-case patterns belong in `CROSS_CASE_ANALYSIS.md` and must stay descriptive until the sample supports more.
6. When adding a tag that is not in this vocabulary, add it to this file first with a definition and the date introduced.

## Legacy Schema Mapping (Stage 1 construct audit)

This section records proposed conceptual names alongside the JSON keys that remain in use. **Renaming here is documentation-only; no data has been migrated and no key has changed.** The keys are preserved for backward compatibility with v1.x and v2.0.0 citations.

| JSON key (unchanged) | Proposed construct name | Migration status |
|---|---|---|
| `business_model` | Operating / Delivery Model | **Proposed only.** The field still contains charging labels (`subscription`, `usage-based-platform`, `outcome-based-service` — 16 labels across the dataset). It is not yet a clean operating/delivery dimension. |
| `human_relationship` | Human Oversight & Accountability Configuration | Proposed only. `graded-autonomy` is a trajectory value mixed with state values; separation deferred to Stage 3. |
| `pricing` | Monetization / Charging Mechanism | Proposed only. Structurally sound; rename is terminological. |
| `deliverable` | Customer-Facing Deliverable | Proposed only. Needs an explicit coding rule; no schema change. |

**AI nativeness / positioning.** `ai-native-service` and `ai-enabled-service` are conceptually a separate positioning variable answering: *is AI the core production logic of the focal business, or does it enhance an existing business model?* They are **not** part of Operating / Delivery Model. In the current data they remain stored inside `business_model`. Rules in force:

- conceptually distinct from delivery form and from charging mechanism;
- currently stored under `business_model` — no independent JSON key exists;
- must not be double-counted as both an operating/delivery mode and an AI-nativeness value during analysis;
- an independent key is a Stage 3 decision, contingent on the re-coding test.

**Compatibility.** Existing citations to v1.x and v2.0.0 point to these keys. Any future schema change will be published under a new version tag; old tags are immutable. See `VERSIONING.md`.

---

*Prepared by QIAN QIAN (Alfred) — [LinkedIn](https://www.linkedin.com/in/qian-qian-alfred/). Licensed under [CC BY-NC 4.0](LICENSE).*
