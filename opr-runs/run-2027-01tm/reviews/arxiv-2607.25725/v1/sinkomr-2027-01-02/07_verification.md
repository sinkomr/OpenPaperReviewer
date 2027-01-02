# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies the review read, by matching each recorded quotation in text extracted from the PDF and reading the passages behind Critical, Major and Contradicted findings. Records were looked up with `verify_citations.py`. Publisher and datasheet hosts noted as refused by the network were not retried.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mandal et al., ref [30] | full text (preprint v3) | error | unsupported | The review said it treats only another symmetry class. Its τ-linear term is stated to be finite in nonmagnetic, centrosymmetric systems. Statement corrected; source now also supports A-01 and A-02. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The first record lookup reported a year mismatch for C-002 to C-005 because the reference text gave no year; the years were added and all 8 records then matched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | β ≈ −2.8×10⁻³ K⁻¹ | −2.88×10⁻³ | (1.955−2.260)/(50 K × 2.12 kΩ) | yes |
| D-01, I-1 | ΔT2ω ≈ 0.18 K | 0.176 K | 2 × 2.53×10⁻⁴ / 2.88×10⁻³ | yes |
| D-01, I-1 | 125-700 µV (line source) | 129-739 µV | power 5.8-11.6 µW × line-source \|Z\| (0.98-2.8×10⁵ K/W for κ 0.4-0.12) × ½\|β\|V1ω | yes; restated as 130-740 |
| D-01, I-1 | tenfold reduction leaves heating comparable | finite 34 × 1.9 µm strip: 111-676 µV; with κ-matched upper half-space 58-359 µV | numerical average of exp(−qr)/2πκr over the strip, q² = 2iω/D | no: a tenfold cut of the low end would be a third of the signal; sentence replaced |
| D-01 | healing length about 3 µm | about 3.7 µm | √(κ_film d w / g), κ_film 8 W/mK, g ≈ 0.11 W/mK | restated as about 4 |
| D-01, I-1 | R(3)/R(1)³ constant to ±1% | 1.017-1.044, ±1.3% | seven values read from Fig. 3(c,e) | restated as ±1.5% |
| B-03, I-3 | 4.1×10³ S/cm; factor 4.9-6.3 | 4.12×10³; 4.90-6.27 | q(nμ + pν) from Fig. 2(f,g) | yes |
| D-03, I-2 | σ3 +9%, n +23% (283-323 K) | +9.4%, +22.9%; σ +10.5% | interpolation of Fig. 3(f), 2(g), 2(e) | yes |
| B-06, I-5 | intercept 1.78 (three points), 0.88 (four) | 1.78, 0.88 ± 0.63 | least squares on Fig. 2(j) | yes |
| B-06 | 160 nm point 27% above line | 25% | 15.15/(1.81 + 0.0646×160) − 1 | yes within reading error |
| D-04, I-4 | E_R 0.16 meV, n0 1.4×10⁹ cm⁻² | 0.164 meV, 1.37×10⁹ cm⁻² | mα²/2ħ²; k0²/4π | yes |
| B-04 | 11 fs; 0.3 fs | 11.4 fs; 0.34 fs | μm*/e with m* = 0.1 and 0.003 me | yes |
| B-05 | 15.0 ± 3.8 fs | 15.0 ± 3.77 fs | quadrature | yes |
| C-01 | 2.5×10⁻⁴ | 2.53×10⁻⁴ | 39.7 µV / 157 mV | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text by `build_claims.py`: 29 exact, 1 as words only (B-03), 2 not found (B-05, E-02). The three were checked by hand: B-03 differs in superscript layout, B-05 is split across a page and figure, E-02 by a hyphenated line break. All are verbatim. Panel references in the synthesis were checked against page 4: Rashba bands are panel 2(c) and SEM is the inset of 2(d).

## 4. Consistency

After the changes below, scrutiny blocks, Appendix A and `claims.json` agree (`claims.json` was rebuilt from the blocks). No disagreement was found before the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The gap meant is experimental, and earlier works speak of polarizability, not quantum metric | partly | answered with evidence: ref [30] names the quantum metric quadrupole for nonmagnetic centrosymmetric systems | — |
| A-02 | p. 3 states the small-gap regime in which the quadrupole term dominates | yes | none | — |
| A-04 | The bulk and Rashba models and the metric are given in the main text, so finiteness can be checked without the supplement | no | verdict raised to Supported after integrating both | p. 3 (Dirac model, Tr g and G), Fig. 1(b-f), Fig. 3(g) caption: the integrals are non-zero |
| A-06 | Second-order signals need inequivalent surfaces (p. 4); the third-order one survives by symmetry | partly | severity lowered to Minor | p. 2 (isotropic component survives averaging) and p. 4: the survival conclusion (A-05) stands without the contrast clause |
| B-03 | Fig. 2(e) and the 12 T fit may be different films | partly | answered with evidence: every other film is near 700-950 S/cm, including a Si/SiO2 film in ref [15] | — |
| B-06 | The 160 nm film differs in microstructure | yes (no reason is given in the paper) | none | — |
| C-06 | Ref [15] shows terahertz third harmonic in same-recipe films | yes | none; that is not this study's data | — |
| D-01 | Ref [15] estimated negligible heating; out-of-phase parts were recorded; transverse signal vanishes | partly | answered with evidence: the estimate is for Si at 787 Hz, the out-of-phase data are not reported, heating also gives no transverse signal (C-04); finite-size estimate added | — |
| D-02 | Surface conductance, theory estimate and ref [15] thickness dependence support surfaces | yes | none | — |
| D-03 | The polyimide film's own single-carrier density (p. 7) may follow σ3 | no | noted; verdict kept on the only n(T) shown, confidence lowered to Medium | — |
| D-04 | Only order-of-magnitude agreement is claimed | yes (density is free) | none | — |
| D-05 | The supplement shows the mobility scaling | yes (heating gives the same) | none | — |
| D-06 | Within the model the Drude term is negligible | yes (other origins absent) | none | — |
| E-01 | The symmetry argument makes third order a natural probe | yes | none | — |
| E-02 | The supplement and ref [15] show terahertz response | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref [30] described as covering another symmetry class | Corrected; added to the basis of A-01 and A-02 | group_A, ref_30, synthesis, citations.json | A-01, A-02 | no |
| 2 | A-04 left unevaluated although checkable from the main text | Verdict Cannot Evaluate (Major) → Supported, confidence Medium | group_A, synthesis | A-04 | yes |
| 3 | A-06 severity too high for a contrast clause | Major → Minor | group_A, synthesis | A-06 | severity only |
| 4 | Self-heating estimate: overstated robustness sentence, no finite-length check, rounding | Range restated, finite-strip result added, out-of-phase size and ref [15] estimate addressed | group_D, synthesis | D-01 | no |
| 5 | Mechanism in C-005 described as "found" | It is a theoretical result | group_D | D-01 | no |
| 6 | Independent zero-field conductivity from ref [15] not used | Added | group_B, synthesis, citations.json | B-03 | no |
| 7 | D-03 did not mention the unshown polyimide-film density | Noted; confidence High → Medium | group_D, synthesis | D-03 | confidence only |
| 8 | Source-distortion check called unverified judgement | Supported by ref [15] practice and its 5 ppm figure | 05_methods | C-01, C-03 | no |
| 9 | Reference strings lacked years | Added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous sense.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in `citations.json`. Four were read as preprints only. The Kapton thermal values used in D-01 are the reviewer's assumption, not a source. The paper's refs [43] and [48]-[51] were not read and no finding rests on them.
