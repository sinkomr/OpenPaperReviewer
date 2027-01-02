# Verification log

Done in a fresh context: yes
Web access: yes

Method: record lookup with `scripts/verify_citations.py` (15 of 15 match); recorded quotations matched mechanically against the downloaded arXiv texts; claim texts matched with `scripts/build_claims.py`; Figs. 3b and S10b re-read; passages behind the Critical and Major findings re-read in the paper and sources. Outside sources were read by searching for the relevant passages, not end to end.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Haxell et al. 2023 | full_text | error | unsupported | patched: "field-linear ... resemble" and "shifts of this type" narrowed to what the source shows; C-03 unchanged |
| C-002 | Zhang and Vishwanath 2010 | full_text | error | other | patched: quotation was not verbatim; replaced. The source supports E-01 as used |

Valid: C-003 to C-015 (13 sources). C-012 to C-015 were added in this phase: the review relied on [17]-[19] and [21] for A-03 without having opened them. Their abstracts (arXiv versions) were read now. C-015 reports a π jump of the junction phase, and A-03 says only that. C-012 has an erratum on record, not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-4: effective area | 0.24-0.33 µm² | 0.24-0.33 µm² | 116 and 158 T⁻¹ × 2.07e-15 Wb | yes |
| C-03: length for that area | about 1-4 µm | 1.2-3.8 µm | 0.24 µm²/0.2 µm; 0.33 µm²/0.088 µm | yes |
| D-01: sine fit | 71.1° ± 1.2°, 0.158 mT⁻¹ | 70.9° ± 1.2°, 0.157 mT⁻¹ | least squares on the 13 vector points of Fig. 3b | yes |
| D-01: compensation effect on phase | 3-5° | 3.1-4.7° | asin(0.0086/0.158), asin(0.013/0.158) | yes |
| D-02: sample B against A | factor 2-3 (x) or 0.7 (y) | 1.9-2.8; 0.70 | 0.105/0.055, 0.105/0.038; 0.105/0.149 | yes |
| E-02: g needed | 17 000-23 000 (L = 250 nm) | 2 300-3 200 | paper's model: 0.26 periods/103 mT = 0.0025 mT⁻¹ at g = 50; 50 × (0.116 to 0.158)/0.0025 | **no**: the bare estimate gµBBL/ħvF omits the proximity length and gives about 7 times less than the paper's own simulation; corrected |
| E-04: shortfall at g = 600 | 4-5 | 3.9-5.3 | 0.0025 × 12 = 0.030 mT⁻¹ | yes |
| E-05: factor 45 | 45 | 46 | 0.116/0.0025 | yes |
| C-02: spread between methods | 1.7 µT | 2.1 µT | +0.94 − (−1.11) µT at 4 mT | **no**; corrected |
| B-01: prefactor | factor 2 | factor 2 | derivative of the paper's E(φ) gives Δτ sin φ/(4φ0√…) | yes |
| A-04 | about 9π rad/T | 9π rad/T | 0.9π/0.1 T | yes |
| B-05: β | 1.06e-2, 7.9e-3 | same | 2 × 250 nA × 43.9 pH (32.6 pH)/Φ0 | yes |
| S.16 (minor list) | about 840 nm | 838 nm | ħ × 1.3e6 m/s / (π × 325 µeV) | yes |

## 3. Quotations

All 29 claim texts were compared with the paper's text: 28 matched exactly. D-01 did not match because the sentence is split around Fig. 3 in the extraction; checked by hand (pp. 3-4), verbatim. The source quotations of C-001 to C-011 were matched mechanically; C-005 differs only by a page number inside the sentence, and C-002 was wrong (section 1).

## 4. Consistency

`claims.json` is built from the registry and the scrutiny blocks; the synthesis table was updated with the same changes. `build_claims.py` reports no disagreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The faces are not equivalent: Nb sits on a partly etched top surface (S III), so one face may dominate and act as a single cone | partly (named as an alternative) | reply added; confidence High to Medium; severity kept, since the paper does not make the argument and its model treats the whole circumference alike | — |
| D-02 (Critical) | S I: orbital terms do not matter for a field along y; 19° is far outside the angle error (S VII) | no for S I | answered: that holds in the unfolded plane, not for the real side cross-section | — |
| D-02 (wording) | S II defines x ∥ [100], so the crystal direction is given | no | wording corrected: S II does not say either wire runs along x ∥ [100] | — |
| F-01 (Critical) | The field-angle method has a theoretical basis ([44]) | yes | none | — |
| C-03 (Major) | CPR amplitude is constant (S V.D), so no large flux threads the junction | no | reply added and answered: lead or loop flux adds phase without suppressing amplitude | — |
| D-01 (Major) | ±3° is already a pessimistic linear sum and 19° is far larger (S VII) | yes | none. The finding alone is a missing uncertainty; it stays Major because the rubric gives Major to a headline claim that stands only in a narrower form | — |
| D-03 (Major) | C1 symmetry allows any θ (S II) | yes | none | — |
| E-02 (Major) | A larger g is expected in HgTe | yes; the number used was wrong | estimate corrected; verdict and severity kept (g is not measured) | — |
| E-04 (Major) | The sentence says "could"; L and Δ* of the model are not the device's | no | reply added; confidence High to Medium; verdict kept, because the sentence offers g as the reason and the cited range (peaks near 600) falls short within the paper's model | — |
| E-05 (Major) | The sentence is comparative, "compared to parabolic Rashba dispersion", and the factor 45 is stated openly | no | verdict lowered: Contradicted to Partially Supported; severity kept | p. 5 (Conclusion wording; "45 times smaller") and S I (factor about 30 between the two models): the comparison holds for flat sheets, not for the measured size or a wire |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | g estimate about 7 times too high and inconsistent with E-04 | linear scaling of the paper's model, 2 300-3 200 | group_E, synthesis I-6 | E-02 | no |
| 2 | E-05 read a comparative sentence as a claim about absolute size | Partially Supported | group_E, synthesis | E-05 | yes |
| 3 | E-01 confidence overstated | Medium; top-contact asymmetry discussed | group_E, synthesis | E-01 | confidence only |
| 4 | E-04 confidence overstated | Medium; reply discussed | group_E, synthesis | E-04 | confidence only |
| 5 | Method spread given as 1.7 µT | 2.1 µT at 4 mT | group_C | C-02 | no |
| 6 | Haxell's orbital shifts described as like the linear shifts here | narrowed; amplitude argument added | group_C, synthesis I-4, citations | C-03 | no |
| 7 | "Crystal direction is not given" | S II's axis choice acknowledged; S I orbital argument answered | group_D | D-02 | no |
| 8 | Bulk holes quoted without the paper's statement that surface electrons dominate conductivity | added | group_A | A-02 | no |
| 9 | [17]-[19], [21] relied on but not opened | abstracts read; C-012 to C-015 added | group_A, citations, synthesis | A-03 | no |
| 10 | C-002 quotation not verbatim; C-004 title truncated | fixed | citations | E-01, E-04 | no |

Severity changes: none.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; C-012 to C-015 were read as abstracts only.
