# Coding Protocol — AI-Native Business Casebook

**Status:** Draft for Stage 2 re-coding test. Definitions follow the Stage 1 construct audit (`CONSTRUCT_AUDIT.md`); no data has been migrated.
**Baseline:** v2.0.0 · 26 cases / 27 entities / 30 entity-periods · 552 evidence claims
**Scope:** This protocol governs how an entity is coded on the seven descriptive dimensions. It does **not** change JSON keys, taxonomies in the published repository, or any case file.

---

## 1. Coding unit and sequence

1. **Unit:** the AI product or business that carries AI capability to a paying customer — not the legal company, not the case, not the parent group.
2. **Time frame:** code the entity's current state from its latest dated record. A `launch` record is coded separately and never merged into the current classification.
3. **Paired case:** Explorium and Base44 are coded separately. The case-level union is a convenience summary and is never used as an entity classification.
4. **Evidence first:** assign a tag only where the Evidence Register contains a claim supporting it. Record the claim ID in the coder's worksheet. A tag without an evidence back-reference is not a valid code.
5. **Evidence weighting:** `Verified` claims may support any tag. `Company claim`, `Verified as reported`, `Third-party estimate` and `Unconfirmed claim` may support a tag only when marked as such in the note; tags resting solely on these types must be flagged for the sensitivity check. `Hypothesis` cannot by itself establish a tag.

---

## 2. Dimension-by-dimension decision rules

### D1 — AI Position (`ai_position`)
*Question: where in the value chain does AI act relative to the customer and the firm?*

| Value | Code when |
|---|---|
| `back-office` | AI performs internal work; the customer interacts with a human |
| `front-office` | AI interacts directly with the customer or end user |
| `workflow` | AI operates inside the professional's own workflow |
| `connection-layer` | AI links existing systems without replacing them |
| `execution-layer` | AI performs operating tasks inside the customer's systems |
| `application-delivery` | AI produces and runs the artefact the customer buys |
| `data-infrastructure` | AI-derived data is an input to someone else's decision |
| `end-to-end` | AI covers the request-to-result process |

**Boundary rule:** locus (front/back office), system role (connect/execute), delivery form (application-delivery) and scope (end-to-end) are distinct questions. Multi-label is permitted where two genuinely answer different questions (e.g. Copperlane `workflow` + `back-office`; Corgi `end-to-end` + `execution-layer`). **Do not** assign `application-delivery` here and in D7 on the same evidence alone — that is the confirmed overlap; flag such cases for review rather than treating them as two independent findings.

### D2 — Operating / Delivery Model (`business_model`, legacy key)
*Question: how is the value proposition organised and delivered?*

**Proposed values for the re-coding test** (not yet in the schema): Managed AI Service; AI-Augmented Professional Service; AI Software / Tool; AI Infrastructure / Platform; AI Product / Device; Hybrid Model.

**Current legacy values and their status:** `ai-native-service` (6) and `ai-enabled-service` (4) are AI-nativeness values, not delivery modes; `ai-tooling` (4) is a product form; `subscription` (9), `usage-based-platform` (6) and `outcome-based-service` (1) are charging labels that belong in D4.

**Rule in force:** under v2.0.0, code with legacy values as published, but mark charging labels as `provisional_duplicate` when the same charging mode also appears in D4. Never count an AI-nativeness value as a delivery mode in analysis.

### D3 — Human Oversight & Accountability (`human_relationship`)
*Question: who performs the work, who owns judgement, who bears responsibility?*

| Value | Code when |
|---|---|
| `human-led` | A named human owns judgement and responsibility; AI supports |
| `human-supervised` | AI acts; humans review outputs or exceptions |
| `ai-led` | AI acts in a scoped domain with limited human intervention |
| `graded-autonomy` | Authority is earned progressively and remains revocable |

**Boundary rule:** the first three are states at `as_of`; `graded-autonomy` is a trajectory. When coding a current state, use `graded-autonomy` only where the *current* arrangement is explicitly conditional and revocable (Evos). Record the progression narrative in a separate note; do not infer it from a vendor claim of autonomy.

### D4 — Monetization / Charging Mechanism (`pricing`)
*Question: how is the paying customer billed?*

| Value | Code when |
|---|---|
| `subscription` | Recurring fee per time period |
| `usage-based` | Metered calls, credits or consumption |
| `outcome-based` | Completed task, role or result |
| `transaction-based` | Transaction occurrence or processed value |

**Rules:** multi-label allowed (Base44, Fish Audio, Higgsfield, EssilorLuxottica × Meta). `not-disclosed` is forbidden as a value; record absence in `evidence_gaps.pricing` with the affected period. A published price is a `Verified` fact about the price, not evidence of actual revenue.

### D5 — Customer Type (`customer_type`)
*Question: who pays, and what kind of organisation is it?*

Two facets are recorded in one multi-label field under the current schema:

- **Scale:** `enterprise`, `smb`
- **Institution type:** `professional-firm`, `research-lab`
- **Individual:** `individual`

**Boundary rule:** a professional firm may also be SMB; multi-label is expected (15 entities already carry two or more tags). Identify the **payer** separately from the **user** in the case narrative; a tag describes the payer. Where payer and user differ, note both in the case text but code only the payer.

### D6 — Customer-Facing Deliverable (`deliverable`)
*Question: what is the primary object or result the paying customer receives?*

| Value | Distinguishing test |
|---|---|
| `software` | A tool or running application the customer operates |
| `completed-work` | A finished professional work product delivered to the customer |
| `decision` | An input to the customer's own judgement |
| `outcome` | The customer's operation is performed on their behalf |
| `data` | A reusable data or evaluation asset |
| `physical-device` | A physical product carrying the AI capability |

**Boundary examples:** Corgi sells underwritten insurance cover and risk bearing, not insurance software → `outcome` (with `completed-work` only if a distinct work artefact is delivered). Arena sells a paid evaluation input → `decision`. Bindwell licenses molecules → the deliverable is `data`/IP while the capture logic is `ip-licensing`.

### D7 — Candidate Economic Value-Capture Logics (`economic_value_capture_mechanism`)
*Question: through what logic does the business seek to retain value?*

The ten values remain candidates under examination. Apply four probes before assigning one:

1. What scarce resource creates the value?
2. Which value-chain position does the firm control?
3. Through what mechanism is value retained?
4. Is the position durable, or a temporary rent?

**Rules:** single-case values (`professional-augmentation`, `ip-licensing`, `shared-operating-platform`, `borrowed-capability-arbitrage`) are candidates only and must not be described as established patterns. Do not infer `application-delivery` from D1's `application-delivery`; require a separate claim about how revenue is obtained.

---

## 3. Multi-label and conflict rules

1. **Multiple tags in one dimension** are allowed only when each tag answers the dimension's question from a distinct evidence claim. Record the claim ID per tag.
2. **Contradictory evidence** is never averaged. Retain both claims with their evidence types; code the value supported by the stronger evidence and note the conflict in the register.
3. **Historical change** creates a dated record, not a replacement. A tag valid only at launch stays in `launch`.
4. **Uncodable entity:** if no value in a dimension fits, leave the dimension absent and record the reason in `evidence_gaps`. Do not create ad hoc values; propose them in the construct audit first.

---

## 4. Re-coding test design (Stage 2)

Apply this protocol to a copy of the dataset, independently of the current labels. Report:

- **Duplicate-label rate:** entities with identical labels in D1 and D7 (baseline: 6/27) and in D2 and D4 charging labels (baseline: 2 entities with identical pairs).
- **Uncodable rate:** entities with no fit per dimension.
- **Label-change rate:** entities whose current label changes under the revised definitions, split by `Verified`-only versus full evidence.
- **Coder divergence:** two coders, raw agreement plus Krippendorff's α for skewed dimensions (D3: 17/9/1), Jaccard for secondary tags. Do not report Cohen's κ alone on skewed categories.
- **Drift validity:** check whether the three multi-period entities' changes reflect business shifts rather than rule changes.

**Gate:** schema changes (Stage 3) are permitted only if the test shows the revised definitions reduce duplicate and uncodable cases without creating sparse new fields. Inter-coder testing occurs after rule stabilisation, not before.

---

## 5. Evidence-coverage audit rules

These rules govern the V/P/H assignment used in the working paper's Table 3.

### 5.1 Assignment unit

One primary tag per dimension per entity: 189 units (27 entities × 7 dimensions). Secondary tags are recorded but not coded as separate units.

### 5.2 Judgement object

The coder judges only whether a single claim, read on its own, states the attribute the primary tag asserts. The coder does not judge where a tag came from.

### 5.3 Derivation

- **V**: at least one linked claim is typed Verified.
- **P**: linked claims exist but none is Verified (Company claim, Verified as reported, Third-party estimate, Unconfirmed claim).
- **H**: no linked claim, or the only linked claim is Hypothesis.
- **NA**: the dimension has no tag for this entity.

### 5.4 Ordering rules

1. Single claim rule: a claim must state the attribute by itself; do not combine two claims.
2. Literal rule: each tag has a fixed set of allowed phrasings.
3. When in doubt, do not link: an empty link produces H, biasing coverage downward.
4. A tag is matched to what it says, not to what it might imply.
5. Match the tag's defining attribute, not an associated fact.
6. A published price matches `pricing`, not `business_model`.
7. A company statement relayed by media stays P.
8. Author inference stays H.
9. When two rules conflict, apply the narrower one.

### 5.5 Verified definition

Verified covers two independent public sources, a regulatory filing, or company-results disclosure. Product facts (price, tier, feature, product form) published on the company's own page are also Verified, because the company page is the first-hand source for those facts. Company-reported operating metrics (revenue, customer count, growth) require a filing or two independent sources; otherwise they are Company claim.

### 5.6 Data file

The audit table is `audit/coverage_audit.csv` (189 rows). `scripts/generate_paper_tables.py` derives Table 3 from it. `scripts/validate_casebook.py` checks that V/P/H matches the evidence types of linked claims.

---

## 6. Change control

- This protocol is documentation only. It does not alter `DATASET.json`, `TAXONOMY.md` or case files in v2.0.0.
- Version tags are immutable. Any schema change requires a new tag and a new DOI.
- Every rule change must be recorded here with date, rationale and affected dimension before it is applied in a re-coding round.
