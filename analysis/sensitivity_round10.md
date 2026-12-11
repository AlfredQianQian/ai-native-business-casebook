# Round-10 sensitivity recomputation (released v2.4.8 inputs)

## S0 baseline replication
- units=189 (expect 189), broad V=30 (30), strict V=10 (10), NA=8 (8)
- broad 15.9% (15.9%), strict 5.3% (5.3%)
- regulated: 21 units, broad 11 (52.4%), strict 8 (38.1%)
- private: 168 units, broad 19 (11.3%), strict 2 (1.2%)
- private entities with zero broad V: 15/24 (expect 15)
- private entities with broad V: 9 (9); retaining strict V: ['mianbi-pineapi'] (expect only mianbi-pineapi)
- broad V units supported by >=1 class-B claim: 21 (expect 21; B-only units that downgrade = 20, since EL ai_position also has class-A claim EL004)

## LOEO under S0
- pooled strict range 2.7-5.5% (expect 2.7-5.5)
- regulated 21.4-50.0% (21.4-50.0); private 0.0-1.2% (0.0-1.2)
- min group gap 20.2 pp (expect 20.2)
  - drop Base44: pooled 8/182=4.4%, regulated 6/14, private 2/168
  - drop essilorluxottica-meta: pooled 9/182=4.9%, regulated 7/14, private 2/168
  - drop mianbi-pineapi: pooled 8/182=4.4%, regulated 8/21, private 0/161
  - drop mobvoi: pooled 5/182=2.7%, regulated 3/14, private 2/168

## S1 MP012 downgrade (syndicated single-announcement not externally accountable)
- pooled strict 9/189 = 4.8% (expect 9/189=4.8%)
- regulated 8/21 = 38.1%; private 1/168 = 0.6% (expect 1/168=0.6%)
- LOEO pooled strict 2.2-4.9%; private 0.0-0.6%; min gap 20.8 pp

## S2 independent-only limb (class A with basis != 'disclosure')
- regulated 0/21 = 0.0% (expect 0/21); private 2/168 = 1.2% (expect 2/168); pooled 2/189 = 1.1%
- rule note: split by the released 'basis' field; MV054 basis=disclosure (filing records the launch; the price is media-reported within the same claim), so it stays in the disclosure limb. MP012 (syndicated) and MP013 (multi-source) are the only independent-limb strict supports.

## S3 Base44 moved to private (related-party disclosure)
- regulated 6/14 = 42.9% (expect 6/14=42.9%); private 4/175 = 2.3% (expect 4/175=2.3%)
- broad: regulated 9/14 = 64.3%; private 21/175 = 12.0%

## S4 181 denominator (exclude NA units)
- broad 30/181 = 16.6% (expect 16.6%); strict 10/181 = 5.5% (expect 5.5%)

## S5 EL results presentation not externally accountable (EL004 out of A)
- regulated 7/21 = 33.3% (expect 7/21=33.3%); pooled 9/189 = 4.8%
