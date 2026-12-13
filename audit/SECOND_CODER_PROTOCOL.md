# Second Coder Protocol — Inter-Coder Reliability Check

## Purpose

To establish inter-coder reliability for the evidence-type adjudications and claim-to-tag links in the AI-Native Business Casebook (v2.4.8), addressing the limitation stated in §3.4 of the manuscript that "two low-cost validation checks had been designed but were not executed."

**Frozen-sample note (v2.4.8).** The sampling materials were drawn before the link-integrity corrections and are kept frozen. Two sampled Task-1 pairs reference links that were later removed: Explorium × business_model (XB008, corrected in v2.4.7) and Explorium × ai_position (XB003, adjudicated to H in v2.4.8). Both units now carry H with no linked claim. Before execution, score these two pairs against the corrected `coverage_audit.csv` and record the substitution in the results log; do not silently re-draw the sample. The four claims downgraded in v2.4.8 (EI001, EI019, MP025, NV020) are not in the Task-2 claim sample.

## Materials

- `second_coder_sample.json`: 40 randomly sampled claim-to-tag pairs (entity, dimension, tag, claim ID, V/P/H code)
- `second_coder_claims.json`: 60 randomly sampled claims (entity, claim ID, claim text, evidence type)
- `SECOND_CODER_PROTOCOL.md`: this protocol

## Task 1: Claim-to-Tag Link Check (40 pairs)

For each of the 40 pairs, judge whether the linked claim, read on its own, states the attribute that the tag asserts.

- **Agree**: the claim directly states the attribute
- **Disagree**: the claim does not directly state the attribute (it may be related but not sufficient)

Record your judgment in a spreadsheet with columns: `entity`, `dimension`, `tag`, `claim_id`, `coder_judgment` (Agree/Disagree).

## Task 2: Evidence Type Re-Adjudication (60 claims)

For each of the 60 claims, assign an evidence type using the definitions in the manuscript §3.3:

- **Verified**: supported by two independent public sources, or by a regulatory filing or company-results disclosure; or product facts (price, tier, feature, product form) published on the company's own page
- **Company claim**: reported by the company, its founders, investors or partners, without independent confirmation
- **Verified as reported**: confirms that a source said something; does not establish that the proposition is true
- **Third-party estimate**: an estimate, forecast, rating or measurement produced by a third party
- **Hypothesis**: an inference or interpretation by the researcher, not a claim made by a source
- **Unconfirmed**: a claim that has not been independently confirmed

Record your assignment in a spreadsheet with columns: `entity`, `claim_id`, `claim_text`, `coder_evidence_type`.

## Output

1. Completed spreadsheet for Task 1 (40 rows)
2. Completed spreadsheet for Task 2 (60 rows)
3. A brief note on any cases where you were uncertain

## Analysis

The lead researcher will compute:
- Raw agreement (percentage of matching judgments)
- Gwet's AC1 for Task 1 (link check)
- Gwet's AC1 for Task 2 (evidence type)

Results will be reported in the revised manuscript §3.4.

## Follow-Up Addendum: Symmetric Blind Claim-to-Tag Check (40 Fresh Pairs)

Because Task 1 used an endorsement design (38 active author-linked pairs plus 2 corrected pairs), it tested only link deletion and left the addition direction (unlinked false negatives) untested. To close this gap without modifying frozen v2.4.8 coding, a follow-up **dimension-stratified symmetric blind sample** (`audit/second_coder_symmetric_sample.json`, reproducible via `python analysis/reproduce_symmetric_blind.py`) was constructed from the frozen v2.4.8 repository files as follows:

1. **Sampling universe (all 27 entities, 181 active non-NA units):**
   - Total active v2.4.8 linked claim–tag pairs in `audit/coverage_audit.csv`: **243**. Excluding the **38** active pairs already audited in Task 1 (`audit/second_coder_sample.json`, which also holds 2 removed Explorium links) yields **205** remaining active linked pairs.
   - Total eligible within-entity non-links across **all 27 entities** (181 active non-NA units): **3,486** pairs (using each entity's own claims in `cases/*.md`, respecting the `Entity` column in the paired `cases/explorium-base44.md` register, excluding the Wix-group-only claim `XB010`, and excluding all 40 Task 1 pairs). Every entity contributes eligible non-links (range: 26–513 per entity).
2. **Stratified draw (`seed = 20261213`) and blinding:**
   - Allocated proportionally by largest remainder to the 181 active units: 3 pairs per arm for each of the six 27-unit dimensions (`ai_position`, `business_model`, `human_relationship`, `customer_type`, `deliverable`, `economic_value_capture_mechanism`) and 2 pairs per arm for 19-unit `pricing`, yielding **20 linked + 20 unlinked = 40 pairs** with **0 overlap** against Task 1, spanning **20 of the 27 entities** (15 in the linked arm, 13 in the unlinked arm).
   - For the unlinked arm, the required number of active units per dimension was drawn uniformly without replacement (equal unit weight matching the manuscript's entity-level analysis), then one eligible within-entity unlinked claim was drawn uniformly at random per chosen unit.
   - All 40 rows were randomly shuffled under the same seed into a blind workbook containing only entity, dimension, tag, bilingual `TAXONOMY.md` definitions, verbatim claim text and source descriptions, with **zero author stance, zero V/P/H codes, zero evidence types, and no disclosure of the 20/20 arm balance**.
3. **Procedural independence:**
   - The second coder is a doctoral-level non-coauthor who had no involvement in compiling the casebook or designing the audit, received only the frozen blind workbook and the identical Task 1 literal single-claim rule, and had no discussion of any case with the author before returning completed judgments.
4. **Executed results (`analysis/second_coder_symmetric_scoring.xlsx`, verified via `analysis/reproduce_symmetric_blind.py`):**
   - **Overall raw agreement:** 28 / 40 (**70.0%**)
   - **Gwet's AC1 (`q = 2`):** **0.450** (`p_e = 0.455`; Cohen's kappa = 0.400)
   - **Linked arm (deletion direction):** 8 / 20 endorsed (40.0%), 12 / 20 rejected (60.0%)
   - **Unlinked arm (addition / false-negative direction):** 20 / 20 confirmed non-links (**100.0%**), **0 / 20** added (0.0%)
   - **Sensitivity impact and `EL020` convergence:** 11 of the 12 newly rejected links sit on P or H units. The sole broad-Verified rejection is `EL020` on `essilorluxottica-meta / pricing` (Class B; rejected on the link-level ground that the claim states launch prices rather than a transaction-based pricing rule). That link-level rejection is independent of S7's evidence-type downgrade of `EL020` (single-media pricing source, `Verified` → `Verified as reported`), yet both grounds converge on the same unit-level outcome: removing broad Verified support on that Class B unit (lowering S6 broad coverage by one unit to 27 of 189 if applied before S7) while leaving S7–S9 broad counts and all S6–S9 strict counts unchanged.
