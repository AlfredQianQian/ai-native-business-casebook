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
