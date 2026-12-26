# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 17 entries matched (`verify_citations.py`: 17 matches; C-014 carries a published correction notice). Abstracts were re-fetched from OpenAlex for C-003, C-004, C-005, C-006, C-007, C-009, C-010 and C-013; the recorded quotations that rest on them are present. C-002 and the other abstracts were not re-read; their recorded quotations were accepted.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Nataf et al. 2020 | metadata | could not open (open copy at pure.qub.ac.uk refused by network policy) | none | stays unverified; only F-03 (Cannot Evaluate, Minor) touches it |

Valid: C-001 to C-013, C-015 to C-017 (16 sources). One source cited from recollection without an entry (reference [27], in A-06) was reworded so that no unopened source is cited.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, d(-2 4 12) and Bragg angle | 0.8597 Å, 53.24° | same | a* = 4π/(√3·5.15) = 1.4089 Å⁻¹; −2a*+4b* = 3.464a* = 4.881 Å⁻¹ along x only; Qz = 5.440; abs(Q) = 7.309; λ = 1.3776 Å | yes |
| A-03, tilt and incidence | 41.89°, 95.1° | same | atan(4.881/5.440); 53.24 + 41.89; Fig. 1(b) draws the scattering plane across the walls | yes |
| A-03, lateral spread | 0.09 µm/µm; 0.43–0.52 µm | same | cot 95.1°; L/(1/sin 95.1° + 1/sin 11.35°) = L/6.08 | yes |
| A-07, (3 0 12) incidence, depths | 86.9°; 10, 6, 6 µm | same | Q along y, tilt 37.85°, θ = 49.0°; L = 35 µm | yes |
| A-02, footprint | 86–97 nm | same | 51/sin 36.6°, 58/sin 36.6° | yes |
| A-02, step | 140 nm period | 70 nm half-period | Nyquist; the argument was overstated | corrected |
| A-04 | about 1/90 | 1/92 | (0.01/5.44)/2×10⁻⁵ | yes |
| D-01 | 3.3 and 1.7 kV/mm | same | 2×10⁻⁵/6 pm/V; half of that for reversal | yes |
| B-09 | −1.4 and +0.7×10⁻⁵ rad | same | 0.8 and 0.4 ×10⁻³ deg × π/180 | yes |
| B-08, ωzx slopes | about −0.3 everywhere | −0.28, −0.34, −0.40 ×10⁻³ deg/µm | read from Fig. 3(b) | yes, range now stated |
| D-02 | 32 % | 32 % | 3.3/2.5 | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 34 exact; E-01 not found because of a line-break hyphen ("X-ray"), checked by hand and verbatim on p. 13. The paper quotations in the synthesis were checked against the paper's text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; verdicts, severities and confidences agree with the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | 65 nm is about the probe size and the 70 nm step | partly | answered with evidence (footprint, projection); step argument weakened | — |
| A-03 | η is about 90°, so no projection | yes | answered: 5° off normal over several µm of depth | — |
| A-03 | Fig. 2 has sharp wall spikes although (-2 4 12) is used | no | answered (differences with a sharp field); Fig. 1(e) support withdrawn and figure removed | — |
| A-04, A-05 | wall diffuse scattering gives the alignment; sub-pixel fits | yes | none | — |
| A-07 | three non-coplanar reflections determine the tensor | yes | none | — |
| B-01 | εzz contrast also seen before irradiation | yes | none | — |
| B-02, B-03 | the beam-modified patch is finite, or depth averaging allows a step | partly | answered: εyy is continuous at a coherent wall regardless; earlier wording on the patch corrected | — |
| B-08 | the bulge rests on εzz, not on ω | no | severity lowered to Minor | p. 9 and Fig. 2 (εzz), with Fig. 4(a) on p. 13: the bulge picture survives without ω, and neither abstract nor conclusion uses it |
| C-01 | features are seen at both walls | yes | none | — |
| C-03, D-04 | offered as possible reasons and support, with literature | yes | none | — |
| C-04 | the text says "likely" and prior work shows defects shape walls | partly | verdict Partially Supported, severity Major, confidence Medium | Abstract ("likely originate") and p. 12 (defect accumulation as one of several reasons, refs [45, 46]); it survives as a plausible contributor, also on C-007 |
| C-05 | congruent crystals have such a field | yes | none | — |
| D-01 | the paper says εzz and E are underestimated (p. 12) | partly | answered: clamping may bring the value back towards 3.3; wording weakened | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 1(e) offered as agreeing with the 0.5 µm smear; its ramps are far wider | Withdrawn; figure removed | group_A, synthesis | A-02, A-03 | no |
| 2 | Nyquist argument overstated | Called marginal | group_A, synthesis | A-02 | no |
| 3 | Said a finite patch could give a small εyy step | Gradual difference only, no jump at a coherent wall | group_B, synthesis | B-02 | no |
| 4 | ωzx slope stated as one value; severity too high | Range given; Minor | group_B, synthesis | B-08 | severity |
| 5 | C-04 rated as not standing in any form | Narrower statement given | group_C, synthesis | C-04 | yes: Unsupported/Critical to Partially Supported/Major |
| 6 | "3.3 does not stand" overstated | "Not established by the stated calculation" | group_D, synthesis | D-01 | no |
| 7 | Source cited from recollection | Reworded | group_A | A-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (part of F-03). Also not checkable at abstract level: the value of d33 (C-013; D-01's factor of 2 does not depend on it), the 1.2–2.5 kV/mm field range (D-03), strain statements attributed to reference [14] (F-01), and the 9 % structure-factor contrast.
