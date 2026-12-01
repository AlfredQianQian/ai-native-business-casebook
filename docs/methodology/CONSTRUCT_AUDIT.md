# Seven-Dimension Construct Audit — AI-Native Business Casebook

**Status:** Stage 1 (conceptual only). No change to `DATASET.json`, `TAXONOMY.md` or case files.
**Date:** 2026-12-01 · **Baseline:** v2.0.0 (`5cd3587`)
**Purpose:** Decide which dimensions need revision before any v2.1.0 schema change, and supply the conceptual basis for the Research Design and Coding Protocol sections of the SSRN paper.

---

## 0. Executive judgment

The seven fields are currently a **multi-dimensional descriptive coding scheme**, not a validated taxonomy in the strict sense. Controlled vocabularies guarantee consistent labels; they do not guarantee that the dimensions are distinct, exhaustive or at one level of abstraction. Three problems are confirmed by data, not merely suspected:

1. **Duplicate measurement is real.** Six of 27 entities carry the *identical* label `application-delivery` in both `ai_position` and `economic_value_capture_mechanism`. Two entities (Fish Audio, Higgsfield) carry the same two charging modes in both `business_model` and `pricing`, under slightly different names.
2. **`business_model` mixes three levels of analysis.** Nine `subscription`, six `usage-based-platform` and one `outcome-based-service` labels are charging mechanisms that belong to `pricing`.
3. **`AI-native / AI-enabled` is both a coding variable and a hidden inclusion gate.** The README says it is a coding variable; the taxonomy still stores it inside `business_model`.

I accept the six-test framework and the three-stage sequence proposed in the external review. I do **not** accept an immediate split of seven fields into a dozen sub-dimensions. Section 6 gives a data-grounded reason for that restraint.

---

## 1. Audit criteria

Each dimension is assessed on six tests:

| Test | Question |
|---|---|
| Construct clarity | What does this dimension actually measure? |
| Level consistency | Are all values at one level of abstraction? |
| Discriminant validity | Does it substantially overlap another dimension? |
| Mutual exclusivity | Can two values for one entity be meaningfully distinguished? |
| Exhaustiveness | Do current values cover the observed cases? |
| Observability | Can it be coded stably from public evidence? |

---

## 2. Dimension-by-dimension findings

### D1 — AI Position (`ai_position`): mixed levels, needs definition repair

**Values (8):** back-office, front-office, workflow, connection-layer, execution-layer, application-delivery, data-infrastructure, end-to-end.

The values mix *interaction locus* (front/back office), *system role* (connection/execution), *delivery form* (application-delivery) and *process scope* (end-to-end). These can all be true at once; multi-coding is allowed for Copperlane (workflow+back-office) and Corgi (end-to-end+execution-layer), which confirms they are not mutually exclusive as currently framed.

**Verdict:** Levels inconsistent. Do not split into three new fields now (see §6). Minimum repair: rewrite each value's definition to state which single question it answers, and document the multi-label rule.

### D2 — Business Model (`business_model`): highest priority, needs reconstruction

**Values (6) with observed counts:** ai-native-service 6, ai-tooling 4, usage-based-platform 6, subscription 9, outcome-based-service 1, ai-enabled-service 4.

Three distinct constructs are stored in one field:

| Group | Values | What it measures |
|---|---|---|
| Organisational positioning | ai-native-service, ai-enabled-service | Whether AI is the core production logic or an enhancement |
| Product / delivery form | ai-tooling | What the customer receives |
| Charging mechanism | subscription, usage-based-platform, outcome-based-service | How revenue is metered |

**Hard evidence of duplication:** Fish Audio is coded `business_model = [usage-based-platform, subscription]` and `pricing = [usage-based, subscription]` — the same two charging modes in two fields. Higgsfield shows the same pattern. Sixteen `business_model` labels across the dataset are charging mechanisms.

**Verdict:** Construct clarity fails; discriminant validity against `pricing` fails. Rename the field to **Operating / Delivery Model**, remove all charging values, and move `ai-native / ai-enabled` to a separate positioning variable. Keep `ai-tooling` only if it is redefined as a delivery form rather than a product category.

### D3 — Human Relationship (`human_relationship`): retain, separate trajectory

**Values (4):** human-led 9, human-supervised 17, graded-autonomy 1 (Evos), ai-led 0.

This is the strongest comparative variable in the dataset. One defect: `graded-autonomy` describes a *trajectory of delegated authority*, while the other three describe a *state at a point in time*. Only one entity carries it, so a dedicated field would be sparse — but sparsity is itself a finding, not a reason to mix levels.

**Verdict:** Level inconsistency, one value only. Rename to **Human Oversight & Accountability Configuration**; keep the three state values here and record autonomy progression as a separate, optional `autonomy_trajectory` note or field with only Evos populated at present.

### D4 — Pricing (`pricing`): retain, rename and tighten definitions

**Values (4):** subscription 12, usage-based 7, transaction-based 3, outcome-based 1. Nine entity-periods have an explicit evidence gap.

The v2.0.0 repair (moving `not-disclosed` to `evidence_gaps`) was correct. The remaining issue is nomenclature: the field answers *how the firm charges*, not *what the price is*.

**Verdict:** Structurally sound. Rename to **Monetization / Charging Mechanism** and write explicit rules: subscription = periodic fee; usage-based = metered consumption; outcome-based = completed task or result; transaction-based = transaction occurrence or value. Multi-label is allowed and already used (Base44, EssilorLuxottica × Meta, Fish Audio, Higgsfield). Do not change data in Stage 1.

### D5 — Customer Type (`customer_type`): split size from nature

**Values (5):** individual 11, enterprise 9, smb 13, professional-firm 3, research-lab 3.

`enterprise` and `smb` are size bands; `professional-firm` and `research-lab` are institutional types. A professional firm can be an SMB, so the set is not mutually exclusive — 15 entities already carry multiple tags.

**Verdict:** Mixed levels; acceptable as a multi-label descriptive field but not as a taxonomy. Minimum repair: document two layered facets — **Buyer / Payer Type** (individual / business / institution / partner) and **Customer Segment** (enterprise / SMB / professional firm / research lab). Also state explicitly who pays versus who uses; the dataset currently records only one customer field.

### D6 — Deliverable (`deliverable`): retain, add one coding rule

**Values (6):** software 5, completed-work 11, decision 2, outcome 2, data 4, physical-device 3.

The values mix product form, service output, decision input and business result. They are nevertheless the closest thing the schema has to a "what the buyer receives" field, and all 27 entities carry a value.

**Verdict:** Keep under the name **Customer-Facing Deliverable**. Add one decision rule: *what is the primary object or result the paying customer receives?* Clarify three boundaries in the codebook: completed-work (a finished professional artefact), outcome (the customer's operation is performed for them), decision (an input to the customer's own judgement), data (a reusable asset).

### D7 — Economic Value Capture (`economic_value_capture_mechanism`): deepen, do not delete single-case values

**Values (10):** application-delivery 8, workflow-automation 4, workflow-completion 4, decision-input 3, operational-outcome 2, knowledge-data-infrastructure 2, and four single-case values (professional-augmentation, ip-licensing, shared-operating-platform, borrowed-capability-arbitrage).

Two problems. First, the definitions of `application-delivery` here and in D1 are textually identical; six entities carry the same label in both fields. Second, the ten values sit at different economic levels — some describe a cost structure (professional-augmentation), some a controlled resource (ip-licensing), some a temporary rent (borrowed-capability-arbitrage), some a reuse logic (shared-operating-platform). Ten values are not necessarily ten commensurate mechanisms.

**Verdict:** Treat the ten values as **Candidate Economic Value-Capture Logics**, not as validated types. Re-examine each against four questions: what scarce resource creates value, which value-chain position is controlled, how is value retained, and is the position durable. Single-case values remain candidates and must not be reported as recurring patterns. Resolve the D1 overlap before any cross-case analysis.

---

## 3. Priority

| Priority | Dimensions | Reason |
|---|---|---|
| P0 | D2 Business Model, D1 AI Position, D7 Value Capture | Affect construct validity; duplicate measurement confirmed |
| P1 | D3 Human Relationship, D5 Customer Type, D6 Deliverable | Boundary clarity; data usable meanwhile |
| P2 | D4 Pricing | Structurally sound; rename only |

---

## 4. Why not split into a dozen sub-dimensions now

The external review proposes, across D1 and D5 alone, six new fields; D2 adds another. Against that, three facts from the data:

- **Multi-label fields already carry the information.** Fifteen entities already hold two or more customer tags; two hold two AI-position tags. The current schema records overlap rather than forcing a single choice. Splitting would not add information that is currently lost.
- **New fields would be extremely sparse.** `graded-autonomy` has one observation; four value-capture values have one each. A schema with a dozen fields populated by zero or one case is harder to audit, not easier.
- **Every schema change propagates** to 26 case files, `DATASET.json`, `TAXONOMY.md`, `INDEX.md`, the validator, the docs build and the paper. That cost is justified only after an empirical re-coding test shows the new fields discriminate better.

Position taken: **Stage 1 repairs definitions and rules without changing the schema.** Splitting is a Stage 3 decision contingent on test results.

---

## 5. Two paper-level corrections

1. **Do not present all seven dimensions as an original contribution.** Contribution hierarchy: (a) evidence-auditable protocol; (b) AI business description schema; (c) exploratory value-capture logics. The schema is an instrument, not a theoretical claim.
2. **Align the organising question.** `README.md` and `CROSS_CASE_ANALYSIS.md` should move from "Where does economic value accumulate in an AI-native business?" to "Where and through what mechanisms does economic value accumulate in AI products and businesses?" — otherwise the terminology contradicts the widened unit of analysis. *(Action: pending — to be applied with the Stage 1 documentation pass.)*

---

## 6. Three-stage execution plan

**Stage 1 — Conceptual audit (this document).** Definitions, boundaries, coding rules only. No data modification. Output: this file plus a revised `TAXONOMY.md` preamble if approved.

**Stage 2 — Empirical re-coding test.** Apply the revised definitions to all 27 entities and 30 periods on a copy. Check: identical labels across two dimensions; entities that cannot be classified; coders' divergence; whether historical changes reflect real business shifts rather than rule changes. Report results before touching the canonical dataset.

**Stage 3 — Schema decision.** Decide per dimension: keep, rename, split, merge or retire. Publish v2.1.0 only if the test justifies it. Inter-coder agreement testing belongs after rule stabilisation, not before.

---

## 7. Decisions recorded (approved 2026-12-01)

All three proposals were approved, subject to two boundary conditions:

1. **Documentation-only renaming approved.** D2 → Operating / Delivery Model, D3 → Human Oversight & Accountability Configuration, D4 → Monetization / Charging Mechanism, D6 → Customer-Facing Deliverable. JSON keys unchanged for backward compatibility. A `Legacy Schema Mapping` section now records each key, proposed name and migration status in `TAXONOMY.md`. The names are *proposals*, not a claim that data is clean: `business_model` still holds 16 charging labels.
2. **AI-native / AI-enabled approved as a separate positioning construct — conceptually only.** Concept: core production logic versus enhancement. Data: still stored in `business_model`. Analysis: must not be double-counted as both a delivery mode and a nativeness value. Schema: independent key deferred to Stage 3. An explicit mapping table now appears in the paper's §3.1.
3. **"Candidate Economic Value-Capture Logics" approved as the unified term** across README, TAXONOMY, CROSS_CASE_ANALYSIS and the paper. Three boundaries in force: ten candidates are not ten validated types; single-case matches do not prove prevalence; `application-delivery` frequency must not be read as an established finding until the D1/D7 overlap is resolved.

Additional approved changes: the organising question now reads "How do AI products and businesses position AI within value chains, organise human–AI work, and seek to capture economic value?" in README and CROSS_CASE_ANALYSIS; the paper title changed to "Studying AI Products and Businesses Through Public Evidence…"; §4 no longer claims pricing/business-model separation or treats `application-delivery` as a finding; §3.4 no longer implies theoretical saturation.

**Data status unchanged:** no `DATASET.json`, schema or case-file modification. v2.0.0 remains frozen. Stage 2 (`CODING_PROTOCOL.md`) is drafted and ready for an independent re-coding test; v2.1.0 is not authorized.
