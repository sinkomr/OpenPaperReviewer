# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Guo et al. 2022 | metadata | could not open | — | kept unverified; E-02 stays Cannot Evaluate |
| C-010 | Jiang et al. 2009 | none | could not open | — | kept unverified; no verdict rests on it |
| C-011 | Liu et al. 2019 | metadata | could not open (record only) | — | added to the table; D-01 does not rest on it |
| C-012, C-014 to C-019 | Pamato 2018, Overbeck 2019, Klemens 1966 and 1975, Borin Barin 2019, Cai 2010, Chang 2014 | metadata | record matches; not opened | — | added to the table as unverified |
| C-013 | NIST sapphire database | none | not opened | — | added as unverified; no finding rests on a new reading of it |

Valid: C-001 to C-008 (8 sources). Records were looked up by identifier (all match). The statements attached to them were compared with the saved source text (C-007 re-fetched from OSTI). C-001's recorded quotation was replaced by one that bears on the statement it supports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 78%, 82% | 78.1%, 81.9% | (0.0064−0.0014)/0.0064; (0.0094−0.0017)/0.0094 | yes |
| B-04 | anharmonic change −0.039·A3 (G) | +0.039·A3 = −0.050 cm^-1 (III G) | 2·A3·[n(290)−n(80)], n at ω0/2 = 797 cm^-1: n(290) = 0.0195, n(80) ≈ 0 | no: sign corrected |
| B-04 | allowed range −0.002 to −0.05 cm^-1 | +0.002 to −0.050 | Table S3, G, I to IV | no: corrected |
| B-04, Table S3 | share 97.5-105% | 97.5-104.8% | Table S3; G III TE: 1594.52×0.468×0.0025688 = 1.917 vs 1.915 | yes |
| B-04 | graphene total ≈ −2.0 cm^-1 | −2.01 | C-004 footnote 31 polynomial, Δω(290)−Δω(80) = −2.18−(−0.17) | yes |
| B-05 | mismatch ratio 4.45; about 61 with Si; about 14 times smaller | 4.446; 61.0; 13.7 | trapezoidal integrals of the S5 curves and of C-003 Table II, 80-290 K (Au 2.750e-3, sapphire 7.59e-4, CNT 1.81e-4, Si 2.23e-4) | yes |
| Methods Topic 3 | 2.2 and 3.4 with −4e-6 /K ribbon | 2.25, 3.38 | same integrals, ribbon term −4e-6×210 | yes |
| A-03 | III G ≈ 1592.6 at 95 K | ≈ 1592.55 | re-read of the Fig. 3 G panel | yes |
| A-05 | 3.73 ± 1.29, 10.50 ± 0.51 | same | differences and quadrature | yes |
| C-01 | 1.61 ± 0.55 (RBLM) | same from Table S1 (text prints 1.60) | 314.37−312.76 | yes |
| C-02 | G at 290 K: II ≈ 1593.3, I ≈ 1595.6 | ≈ 1593.2, 1595.6 | Fig. 3 | yes |

## 3. Quotations

All 26 claim texts were matched mechanically against the non-layout text: 19 exact. A-01, A-03, B-07, C-02, C-05, D-03 and E-02 were not matched; each was checked by eye in the layout text and is verbatim apart from line breaks and hyphenation (none of them is Critical or Major). Source quotations in the citations table were compared with the saved source text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below (`claims.json` is built from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (was Major) | The sentence only reports what the model assigns under a stated convention; A3 is declared an effective term with an intercept correction; the split is said to depend on assumptions; no conclusion uses the share. | partly | severity lowered to Minor; verdict kept (the "consistent with" inference from the share adds no independent evidence) | Sec. 2.5 (A3 not a unique cubic self-energy), Sec. 3.3 ("The fitted partition depends on the empirical reference and the mechanical approximations"), Secs. 3.5 and 4 (separation model-dependent). The conclusion on the substrate effect survives because it rests on the III to IV slopes (Table S2). The paper does not name the anharmonic form as a limitation. |
| E-01 (Major) | I and II hold substrate and alignment fixed and differ twofold in D/G slopes, with a D shift that agrees with an earlier dose series; Sec. 4 says only "provide a basis"; Sec. 3.5 asks for more data. | partly (the slope contrast was missing) | answered with evidence: contrast added; kept Major because one film each, alignment never isolated, and the abstract says "establish"; confidence lowered from High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sign of the anharmonic change (−0.039·A3) and its range | +0.039·A3; +0.002 to −0.050 cm^-1 | group_B, synthesis | B-04 | no |
| 2 | B-04 rated Major although no conclusion rests on the share | Minor; moved from Main problems to Minor points; remaining issue renumbered I-1 | group_B, synthesis | B-04 | no (severity only) |
| 3 | E-01 omitted the twofold slope difference between I and II | added; confidence High to Medium | group_E, synthesis | E-01 | no |
| 4 | SiN substrate (C-001) described as an oxide | "surface dielectric (SiO2, SiN)" | 05_methods | B-05 | no |
| 5 | Sources cited in phases 1, 3 and the synthesis were missing from the citations table | C-011 to C-019 added | citations.json, synthesis | D-01 | no |
| 6 | C-001 quotation did not bear on the statement | replaced | citations.json | B-02 | no |

Final sweep: no source is marked as an error, so none is in use; a search for the corrected values and wording found no remaining instance.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (E-02; the Guo precedent mentioned in D-04), C-010 (ribbon expansion curve, a paper input), C-011 (the graphite minimum noted in D-01), C-012 to C-019 (reference triage and paper inputs only). No Contradicted verdict or Major finding rests on any of them.
