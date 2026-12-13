# Conservative-link sensitivity analysis (frozen v2.4.8 inputs; original coding untouched)

## AC1 audit (Task 1)
- Full scored sample (40, incl. 2 corrected rows): raw 30.0%, AC1 -0.346, p_e 0.480 (matches reported 30.0% / -0.346)
- Endorsement-only design (38 author-established links, main position constant Agree): raw 26.3%, AC1 -0.378
- Design note: 38 of 40 pairs are links the author accepted; main position is constant Agree on them. The statistic is second-coder endorsement under a literal reading, not symmetric blind double-coding. Two corrected rows are scored against the amended audit (both Disagree/Disagree).

## S0 baseline replication
- broad 30/189 = 15.9% (expect 30/189=15.9%); strict 10/189 = 5.3% (expect 10/189=5.3%)
- regulated strict 8/21 = 38.1% (38.1%); private strict 2/168 = 1.2% (1.2%)
- regulated broad 11/21 (52.4%); private broad 19/168 (11.3%)

## S6 contested-link removal (all 28 links dropped; V/P/H recomputed mechanically)
- S6: broad 28/189 = 14.8%; strict 9/189 = 4.8%
  - regulated: broad 10/21 = 47.6%, strict 7/21 = 33.3%
  - private: broad 18/168 = 10.7%, strict 2/168 = 1.2%
  - group strict gap 32.1 pp
- units whose broad code changes: 7
  - Gradient / deliverable: V -> P
  - Coconote / ai_position: P -> H
  - Light Anchor / human_relationship: P -> H
  - Light Anchor / customer_type: P -> H
  - Copperlane / economic_value_capture_mechanism: P -> H
  - Polsia / deliverable: P -> H
  - mobvoi / economic_value_capture_mechanism: V -> P

## S7 = S6 + EL020 downgraded (second coder Task-2 challenge: Verified -> Verified as reported)
- S7: broad 25/189 = 13.2%; strict 9/189 = 4.8%
  - regulated: broad 7/21 = 33.3%, strict 7/21 = 33.3%
  - private: broad 18/168 = 10.7%, strict 2/168 = 1.2%
  - group strict gap 32.1 pp

## S8 = S7 + MP012 out of externally accountable class
- S8: broad 25/189 = 13.2%; strict 8/189 = 4.2%
  - regulated: broad 7/21 = 33.3%, strict 7/21 = 33.3%
  - private: broad 18/168 = 10.7%, strict 1/168 = 0.6%
  - group strict gap 32.7 pp

## S9 = S8 + exclude Base44/business_model (XB008 overlap) and Mobvoi/pricing (MV054 media price)
- S9: broad 23/189 = 12.2%; strict 6/189 = 3.2%
  - regulated: broad 5/21 = 23.8%, strict 5/21 = 23.8%
  - private: broad 18/168 = 10.7%, strict 1/168 = 0.6%
  - group strict gap 23.2 pp

## LOEO under S6, S7, S8, and S9 (strict)
- S6: pooled strict 2.7-4.9%
  - regulated 21.4-42.9%; private 0.0-1.2%
  - min group gap 20.2 pp
- S7: pooled strict 2.7-4.9%
  - regulated 21.4-42.9%; private 0.0-1.2%
  - min group gap 20.2 pp
- S8: pooled strict 2.2-4.4%
  - regulated 21.4-42.9%; private 0.0-0.6%
  - min group gap 20.8 pp
- S9: pooled strict 1.6-3.3%
  - regulated 14.3-28.6%; private 0.0-0.6%
  - min group gap 13.7 pp

## Strict-support detail under S9 (6 surviving strict units)
- Base44 / pricing: ['XB008']
- mianbi-pineapi / ai_position: ['MP013']
- mobvoi / ai_position: ['MV048', 'MV049']
- mobvoi / business_model: ['MV048']
- mobvoi / deliverable: ['MV048', 'MV054']
- essilorluxottica-meta / ai_position: ['EL004']
