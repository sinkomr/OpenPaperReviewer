# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by `verify_citations.py`; source texts checked in the copies downloaded in this run)

## 1. Sources

No source has a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records: 7 match; C-003 differs only in year (record 2022 online, reference list 2023). Quotations of C-001 to C-007 matched the downloaded texts mechanically; C-008's was checked by hand (level diagram). The passages behind A-04, B-02, E-01 and D-03 in C-001 and C-002 were reread. C-002 to C-008 are preprint versions. Ref. [25] and [26] of the paper were not opened; no verdict rests on either.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 coherent field ratio | 2×10⁻² | 2.2×10⁻² | 1.4×10⁻⁷ × 1.6×10⁵ | yes |
| A-04 incoherent/probe | ≈10⁻⁸ | 10⁻⁸ | (10⁻⁷)² × 2×10⁵ × 5 | yes (order of magnitude) |
| A-04 absorptive/dispersive | about 2 % (added) | 1.9 % | Γ/2Δ = 29.1/1500 | yes |
| D-03 column density, cross section | 4.6×10³ µm⁻², 2.9×10⁻⁵ µm² | same | (4/3)·720·4.8; 0.0760/(1+4·(750/29.1)²) | yes |
| D-03 OD, phase, angle | 0.13, 3.4 rad, 0.045 rad | 0.13, 3.4, 0.045 | OD·Δ/Γ; 3.4/(15.75·4.8) | yes |
| A-07 scattering rate, heating | 3.1×10⁵ s⁻¹, about 2 µK | 3.09×10⁵, 2.1 µK | 9.14×10⁷·9/2667; 3.1·2·0.35 µK | yes |
| A-07 exposure ratio | threefold in C | 3.1 | √(7.1/0.75); (25/4)² = 39 | yes |
| A-06 | 24-fold | 23.8 | 1.43/0.06 | yes |
| I-1 density share of rise | 60–75 % | 63–73 % | Fig. S6: (1.05 to 1.155 − 0.435)/(1.37 to 1.415 − 0.435) | yes |
| C-05 gap at T/Tc = 0.94 | "2.6 σ" | 2.7 error bars | (0.766−0.64)/0.047; bar is a standard deviation | wording corrected |
| C-06 inset | N 5.7→1.7×10⁵; spans 5.3, 3.4, 1.5 | same | N = (1+Dtot/8)/x, Dtot = 1.202 (Tc/T)³ | yes |
| C-06 (added) | C² against Dtot | slope 0.39, intercept 0.06 (×10⁻¹⁴), reduced χ² 1.1 | weighted line through 16 points of Fig. 3, T/Tc ≥ 0.63 | changes the verdict |

## 3. Quotations

All 29 claim texts were compared with the paper's text by `build_claims.py`: 24 exact, 2 matching as words only (A-05, C-06), 3 not found (A-07, B-02, B-04). The three were checked by hand against the layout text: A-07 is split across columns, B-02 and B-04 contain equations. All are verbatim and correctly located.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference remained between blocks, synthesis table and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04, B-02, B-04, C-07 | Correlations do reach the mean field (refractive index, extinction of the beam) | partly | answered with evidence (size about the percent level) | — |
| E-01 | OD_eff measures light lost from the beam, which includes stimulated scattering, as in [14] | no | answered; confidence High → Medium | — |
| E-01 | Fig. S6: the density term alone falls 25–35 % short | partly | answered; the review now says it has not shown that density explains the whole rise | — |
| E-02 | The signals level off where interactions act | yes (ideal gas also levels off) | none | — |
| F-02 | Forward transmission can respond to correlations | no | answered; confidence High → Medium | — |
| A-07 | The figure shows linearity as stated | yes, but with a wrong alternative | reasoning corrected; claim split | — |
| C-05 | The paper claims only the overall trend and states its fit | partly | answered: the conclusions rest on the agreement without the reservation; severity kept | — |
| D-03 | [14] found lensing by density shape a minor effect | no | stated; that was a different comparison, and lensing here is not modelled | — |
| C-06 | The text claims a linear dependence, not a proportionality | no | verdict lowered in weight (Contradicted → Partially Supported), severity Major → Minor | §III p. 4 ("linear dependence"), Dtot = ζ(3)(Tc/T)³ and Fig. 3: a straight line with intercept fits. No conclusion about enhancement or suppression uses the proportionality beyond what B-02 and B-04 already cover |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 judged the inset's proportionality, not the claim's wording | Rejudged: Partially Supported, Minor, Medium; issue removed from section 3 | group_C, synthesis | C-06 | yes |
| 2 | A-07 said C² ∝ t would follow from a fixed normalization (it would give C² ∝ t²) | Reasoning corrected | group_A, synthesis | A-07 | no |
| 3 | A-07 held two statements with different support | Split: A-07 (linear response) and A-08 (motion negligible, Supported) | registry, group_A, synthesis | A-07, A-08 | new claim |
| 4 | Mean field described as the density's Fourier transform without limit; extinction not addressed | Weak-phase condition and percent-level higher-order terms stated | group_A, synthesis | A-04, E-01 | no |
| 5 | The strongest reply through OD_eff and the density-curve gap were not answered | Added | group_D, group_E, group_F, synthesis | D-03, E-01, F-02 | confidence only |
| 6 | Gap at 0.94 given as "σ" for standard-deviation bars | Wording | group_C | C-05 | no |
| 7 | [26] described without having been opened | Marked as title only | group_A | A-06 | no |
| 8 | Verification line "partial" although every source used is confirmed | Set to "all" | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. Preprint versions stand in for C-002 to C-008.
