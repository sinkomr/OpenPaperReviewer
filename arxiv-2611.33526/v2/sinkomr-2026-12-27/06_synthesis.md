# Review of "Soft Matter, Hard Rules: Emulsions Follow the Laws of Granular Suspension Rheology"

| | |
|---|---|
| Paper | arXiv:2611.33526v2 |
| Notices on the paper | none found on the arXiv page or in Crossref; the publisher's page was not reached |
| Review | standard; 2026-12-26 to 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures a silicone-oil emulsion with a rheometer that fixes the droplets' osmotic pressure, and fits granular-suspension laws with a jamming volume fraction that rises with pressure. The pressure-imposed data support that picture: friction and packing fraction follow power laws in the viscous number, and the jamming fraction rises as roughly a 0.4 power of pressure. The stronger statements do not hold as written. The predictions of the volume-imposed curves used parameters adjusted within their uncertainties, and for dilute samples the median measured stress is 63-83% of the predicted one (I-3); the collapse of volume-imposed data uses variables computed from the model (I-4); the plotted pressures do not follow from the stated stiffness and friction constants (I-1); the plotted points do not give the published static osmotic law with the quoted coefficient (I-2); and the stated data deposit holds only a figure.

**In plain language.** The authors squeeze an emulsion at a controlled pressure and find that it flows much like a suspension of hard grains, once the point where it jams is allowed to move with pressure. That basic finding looks sound. The claim that this predicts other experiments with nothing left to adjust is overstated, and several numbers do not add up.

## 2. What the paper establishes

- The pressure-imposed device gives friction and volume fraction against viscous number at fixed pressure (A-01, B-01, B-02, D-01).
- Friction is nearly pressure-independent; its quasi-static value falls slowly from about 0.09 (B-04, B-05, B-06).
- The exponent 2.3 lies between hard-sphere reference values (B-03), and the model's asymptotic pressure exponent is about 0.5 (D-06, D-07).
- Shear stress has no simple scaling form in this model (D-08).
- With prior soft-particle work, the results point to a common granular-like description (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The pressure axis of the compressibility law does not follow from the stated constants (C-01)

Marker positions read from the vector figure put the 25, 50 and 75 Pa points at Π/E = 0.0110, 0.0221, 0.0331, implying E = 2.27 kPa against the stated 1.8 kPa. The yield-stress points of Fig. 2B sit at Π/E smaller by a factor 1.40 than τy/(0.0602 × 1813 Pa) computed from Fig. 4A; Fig. S3C shows a factor 1.13. The line drawn in Fig. 2B is also not the one in its legend: it is 0.63 (Π/E)^0.42, not 0.61 (Π/E)^0.43. The shift of the jamming point and an approximate power law survive; the coefficient A is not established. A table of Π in Pa, ϕ'J, and the E and µc used would resolve it.

#### I-2: The plotted points do not give the static osmotic law with K ≃ 3.2 (C-04)

With the paper's own E and ϕJ, the points of Fig. 2B give K of about 0.4 to 0.5 in Eq. S1, and the curve drawn for that equation in Fig. S2 corresponds to K = 0.32 to 0.39. With K = 3.2 the relation predicts a pressure about 8 times the plotted one. The data follow the functional form, but the stated agreement with statically compressed emulsions and foams is not shown. A different droplet radius in the source (not verified) would narrow the gap but not close it. A comparison in Pa, with the source's definitions, would resolve it.

#### I-3: The predictions used adjusted parameters and are inaccurate for dilute samples (D-02, D-03)

SI.6 says parameters were varied within their uncertainties to obtain agreement, and the Fig. 4 caption says they are fixed "within uncertainties"; the main text says there were no free adjustable parameters. From Fig. 4A, the seven curves below ϕJ have median data/prediction stress ratios of 0.63 to 0.83; the denser curves agree to a few percent in the median, except the one nearest ϕJ (0.82). Predictions with unadjusted parameters, measured ϕ, and residuals would resolve it.

#### I-4: The collapse of volume-imposed data is not an independent test (D-04)

Π and Δϕ for those runs are computed from the measured stress with the model itself, so Fig. 4B restates Fig. 4A in other variables. Direct pressure readings during volume-imposed runs would test it.

#### I-5: The Herschel-Bulkley law for Π is an approximation (D-05)

Eq. 7 adds two asymptotes, as the paper says, but the size of the error is not given: it differs from the exact solution of Eqs. 2 and 4 by up to about 35%, and Π was not measured at fixed ϕ.

#### I-6: The second emulsion was not measured under imposed pressure (E-01)

No pressure-imposed data exist for the soybean emulsion (SI.6), although the conclusion speaks of its "pressure-imposed constitutive exponents". The similar exponents come from a collapse fit to volume-imposed curves.

## 4. Minor and cosmetic points

- ϵ = 9/15 is 0.60, not 0.73 (A-03).
- The quoted formula gives 0.759 for ϵ = 0.73 and 0.721 for 0.60, not 0.730, and is shown in its source only up to polydispersity of about 0.4 [C-001] (A-04).
- ϕ is calibrated from the jamming limit given by that formula (Methods), so the yield-onset value of ϕJ is not an independent determination, and the parameters are not "tightly" constrained (A = 0.61 ± 0.10) (C-03).
- The three protocols agree to about 15% in ϕ'J − ϕJ: the triangles lie about 13% above the drawn line (about 21% above the legend formula) (C-02).
- The soybean parameters are not all close to the silicone ones: B and A differ by factors of about 4 and 2 (E-02).
- Two dissimilar samples cannot show a polydispersity effect on α (C-05).
- Closeness of 0.62 to elastoplastic exponents is not an explanation (D-09).
- The data record holds only Fig1.pdf (E-04). This does not change a conclusion, but it prevents anyone from checking the numbers except by reading figures.
- ηf is never stated; the drawn lines imply a value of order 1 mPa s, not the droplet oil's 0.1 Pa s.
- ϕJ 0.73 ± 0.005 and 0.74 ± 0.01; µc 0.060 and 0.053; ϕ range 0.90 and 0.93; "Eq. (5)" for Eq. 7 in the Fig. 4C legend; β' ≈ β − γ written as 1.4 (2.30 − 0.99 = 1.31).

## 5. Concerns raised at intake

Not a focused review.

## 6. References

The checked sources support their use for the prior framework [C-003], [C-004], [C-005], the reference exponent and friction values [C-007], [C-008], and the instrument [C-006] (abstract). The jamming formula [C-001] is quoted as published but extrapolated. The data deposit [C-002] does not hold data tables. The static osmotic law [C-009] could be read only as an abstract, which does not give the coefficient. Other references of the paper were not opened.

## 7. Methods

The pressure-imposed protocol is a real strength, and SI.5 writes out the derivations clearly enough to be checked. Gaps: geometry, steady-state, repeats and ηf are unstated; ϕ rests on a formula; the static-law comparison states no radius convention; fits and uncertainties are not described; data and code are not available.

## 8. What would settle the open questions

1. Deposit raw (ϕ, γ̇, τ, Π) data and the constants used per panel.
2. Redraw Fig. 4 with unadjusted parameters and residuals, and Fig. S2 with the cited law's own coefficient and definitions.
3. Measure ϕ independently and Π during volume-imposed runs.
4. Run pressure-imposed ramps on the soybean emulsion.
5. Report repeats, strain per point and an up-down ramp.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: compressibility law | established in part |
| D-02: predictive, parameter-free description | established in part |
| D-04: all data collapse | established in part |
| D-05: Π obeys Herschel-Bulkley | established in part |
| E-03: unifying paradigm (hedged) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | device imposes Π | 1 | Supported | none | Medium |
| A-02 | E ≈ 1.8 kPa | 1 | Supported | none | High |
| A-03 | ϵ = 0.73 | 1 | Contradicted | Minor | High |
| A-04 | ϕJ formula agreement | 2 | Contradicted | Minor | High |
| B-01 | µ(J) insensitive to Π | 1 | Supported | none | High |
| B-02 | power laws in J | 2 | Supported | none | High |
| B-03 | β between references | 1 | Supported | none | Medium |
| B-04 | µc approaches 0.1 | 1 | Supported | none | Medium |
| B-05 | constant µc | 1 | Supported | none | Medium |
| B-06 | pressure exceeds stress | 1 | Supported | none | High |
| C-01 | compressibility law | 2 | Partially Supported | Major | High |
| C-02 | three protocols agree | 2 | Partially Supported | Minor | High |
| C-03 | independent intercept | 2 | Unsupported | Minor | Medium |
| C-04 | static relation K ≃ 3.2 | 2 | Contradicted | Major | High |
| C-05 | polydispersity stiffening | 2 | Unsupported | Minor | Medium |
| D-01 | pressure-imposed collapse | 2 | Supported | none | High |
| D-02 | parameter-free prediction | 2 | Partially Supported | Major | High |
| D-03 | accurate to ϕ = 0.40 | 2 | Partially Supported | Major | High |
| D-04 | all data collapse | 2 | Partially Supported | Major | High |
| D-05 | HB law for Π | 2 | Partially Supported | Major | Medium |
| D-06 | HB exponent | 1 | Supported | none | High |
| D-07 | published exponents | 1 | Supported | none | Medium |
| D-08 | no scaling for τ | 1 | Supported | none | High |
| D-09 | elastoplastic explanation | 2 | Unsupported | Minor | Medium |
| E-01 | soybean pressure-imposed exponents | 2 | Partially Supported | Major | Medium |
| E-02 | soybean parameters close | 2 | Contradicted | Minor | High |
| E-03 | unifying paradigm | 2 | Supported | none | Medium |
| E-04 | data deposited | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2015 | full_text | confirmed |
| C-002 | Zenodo record 19250640 | full_text | corrected |
| C-003 | Tapia et al. 2024 | full_text | confirmed |
| C-004 | Kawasaki et al. 2015 | full_text | confirmed |
| C-005 | Olsson and Teitel 2012 | full_text | confirmed |
| C-006 | Etcheverry et al. 2023 | abstract | confirmed |
| C-007 | DeGiuli et al. 2015 | full_text | confirmed |
| C-008 | Peyneau and Roux 2008 | full_text | confirmed |
| C-009 | Maestro et al. 2013 | abstract | confirmed |

## Appendix C: Limits of this review

- The published PNAS version and its supplement were not opened (publisher returned 403).
- Preprint versions were read for C-001, C-003, C-004, C-005, C-007 and C-008.
- C-006 and C-009 were read as abstracts only.
- Numbers from figures were read from the vector graphics; the extraction scripts are not part of this folder. The ϕ of individual Fig. 4A curves is not published, so the ηf estimate uses inferred values.
- No raw data were available.
