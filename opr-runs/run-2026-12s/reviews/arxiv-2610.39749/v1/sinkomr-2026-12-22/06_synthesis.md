# Review of "Sign reversal of ST-FMR signals in CoFeB/Pt explained by contributions beyond spin-orbit torque"

| | |
|---|---|
| Paper | arXiv:2610.39749v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that conventional S/A analysis of ST-FMR gives a negative damping-like efficiency in CoFeB/Pt above about 10 nm of Pt, and attributes this to voltages not produced by torque. The central qualitative result holds: the sign flip is seen, and both a Hall-assisted correction and an independent DC linewidth measurement give positive values. The quantitative side is weak. The two Hall-assisted routes, offered as a mutual check, differ by 1.5 to 1.9 times, three points of one route are absent, and solving the paper's Eq. 7 with its own Fig. 2 data gives no real solution for that route at 5 nm. The DC values differ from the corrected values by up to a factor of about four.

**In plain language.** A common lab method seemed to show that a platinum layer pushes on a magnet in the opposite direction when the platinum gets thick. The paper shows this is very likely a measurement artefact. It does not yet show how strong the push really is, because its different methods give different numbers.

## 2. What the paper establishes

- The conventional analysis changes sign with Pt thickness in CoFeB/Pt and not in Py/Pt (B-01, B-02, B-03).
- The damping-like torque sign stays positive: DC linewidth modulation (E-01, E-02, E-04) and the AHE-AMR correction (D-01).
- Non-torque voltages can therefore mimic a sign reversal (F-01).
- Method strengths: longitudinal and Hall angular data with good fits; a DC method with a different failure mode; equal and opposite slopes for the two field directions. The review reproduced the AHE-AMR values at 5 and 15 nm from the plotted data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The correction equation does not reproduce from the paper's data as printed (C-04, C-05)

Refitting Fig. 2 and solving Eq. 7 (05_methods, Topic 2): with the signs as plotted the AMR line has no real solution; reversing the overall sign of the Hall channel reproduces Fig. 3a and 3b. The PHE line, whose efficiency that sign does not change, has no real solution at 5 nm and gives 0.29 or 0.48 at 15 nm. Reversing the artifact sign in the PHE line alone would give 0.11 and 0.13, but that is neither the printed equation nor the source's. The source method also carries a length factor in the longitudinal term and a width factor in the Hall terms [C-001], so one common Vnt needs a square device; no dimensions are given. The separation therefore rests on one route with unstated conventions. Stating the signs, geometry and roots, and releasing the coefficients, would resolve it.

#### I-2: The two correction routes do not agree (D-02)

Fig. 3a: AHE-PHE is 0.142, 0.098, 0.103, 0.130 against AHE-AMR 0.084, 0.064, 0.067, 0.070 (7, 9, 13, 18 nm), 3.6 to 5.7 combined error bars apart. PHE points at 3, 5 and 15 nm are missing without explanation, though 5 and 15 nm Hall data are shown. The text calls the results similar and supporting consistency. The method source treats agreement as the test of its assumptions [C-001], and a related study of another system reports that the two routes agreed [C-002]. A weak planar Hall signal in CoFeB is a plausible reason, untested here.

#### I-3: A reliable value of the efficiency is not shown (F-02)

At 18 nm the three methods give 0.070 (AHE-AMR), 0.130 (AHE-PHE) and 0.034 (DC); at 15 nm 0.090 and 0.036. The positive sign comes out of all of them. Inputs needed to judge the magnitudes (Ms, Meff, current density model, device size) are not stated. Linewidth analysis has known biases that the paper does not check [C-003].

## 4. Minor and cosmetic points

- The "conventional" values in Figs. 1b and 3a differ at 13 nm (−0.039 vs −0.071) and 18 nm (−0.149 vs −0.172) (B-05).
- DC values fall from 0.080 to 0.034, not "slightly" (E-03).
- Fig. 3b is an algebraic restatement of the gap between corrected and conventional values, not separate support (D-04).
- Ref. [45] (preprint) reports λ_Pt of 3.4 nm at 10 K and 2.0 nm at 300 K, not 1.5 nm [C-007] (A-05).
- The Py/Pt contrast alone does not exclude an intrinsic reversal; the DC data do that work (B-04).
- Shunting as the cause of the smaller signal is not measured (F-03).
- The need for corrections is shown for thick CoFeB/Pt, not in general (F-05).
- Claims resting on SI1, SI3, SI4 cannot be evaluated (A-04, C-02, F-04).
- Positivity from the correction alone depends on discarding the other quadratic root (D-01).
- Fig. 4c has no 7 nm point; error bars are not defined.

## 6. References

[41], [42] and [37] were read in full text (arXiv versions). [41] is the source of the correction and is applied without its geometry factors. [42] supports the method and reports that the two routes agreed in its system. [37] supports the linewidth formula and warns of biases the paper does not test. [22] and [39] support their uses. [40] supports thermal artifacts in harmonic Hall measurements, not ST-FMR. [45] does not support the value 1.5 nm. [34] supports the spread of Pt values. [23], [30], [31], [32], [33], [35], [36], [38] were not opened.

## 7. Methods

Angular ST-FMR: sound design, missing parameters. Artifact correction: sign convention and geometry unstated, PHE route inconsistent. DC linewidth: sound for sign, magnitude unchecked. Controls: Py/Pt analysed only conventionally. Statistics and availability: error bars undefined, no data statement, supplement missing.

## 8. What would settle the open questions

1. Publish the eight fitted coefficients per thickness, device L and W, Hall sign convention, both roots, and AHE-PHE values at all seven thicknesses.
2. Explain or reconcile AHE-AMR, AHE-PHE and DC magnitudes with a full error budget.
3. Post SI1 to SI4.
4. Run the Hall and DC analysis on Py/Pt.
5. Measure frequency and power dependence of Vnt to identify its origin.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: conventional analysis reverses sign near 10 nm | established |
| C-05: torque signal separated from other voltages | established in part |
| D-01: corrected values positive at all thicknesses | established |
| E-02: DC values positive at all thicknesses | established |
| E-04: sign agreement supports artifact origin | established |
| F-01: non-torque voltages can produce the reversal | established |
| F-02: how to reliably determine efficiencies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-SOT voltages | 1 | Supported | none | Medium |
| A-02 | Spread of Pt values | 1 | Supported | none | Medium |
| A-03 | Possible cause of spread | 1 | Supported | none | Medium |
| A-04 | Meff and damping constant | 1 | Cannot Evaluate | Minor | High |
| A-05 | Pt spin diffusion length | 1 | Partially Supported | Minor | Medium |
| B-01 | Apparent sign reversal | 1 | Supported | none | High |
| B-02 | Py/Pt stays positive | 1 | Supported | none | High |
| B-03 | Symmetric component flips | 1 | Supported | none | High |
| B-04 | Py contrast as proof | 2 | Partially Supported | Minor | Medium |
| B-05 | Conventional values replotted | 1 | Partially Supported | Minor | High |
| C-01 | Same angular dependence | 1 | Supported | none | High |
| C-02 | Self-torque excluded | 2 | Cannot Evaluate | Minor | High |
| C-03 | A_AHE is artifact free | 1 | Supported | none | Medium |
| C-04 | Equation 7 | 2 | Contradicted | Major | Medium |
| C-05 | Separation achieved | 2 | Partially Supported | Major | Medium |
| D-01 | Corrected values positive | 2 | Supported | none | Medium |
| D-02 | AMR and PHE agree | 2 | Contradicted | Major | High |
| D-03 | Artifact ratio grows | 1 | Supported | none | High |
| D-04 | Ratio supports interpretation | 2 | Partially Supported | Minor | High |
| D-05 | Pumping or thermal origin | 1 | Supported | none | Medium |
| E-01 | Linear opposite slopes | 1 | Supported | none | High |
| E-02 | DC values positive | 2 | Supported | none | Medium |
| E-03 | Size of DC decrease | 1 | Partially Supported | Minor | High |
| E-04 | Sign agreement | 2 | Supported | none | Medium |
| F-01 | Artifacts can reverse sign | 2 | Supported | none | Medium |
| F-02 | Reliable determination shown | 2 | Partially Supported | Major | Medium |
| F-03 | Shunting mechanism | 2 | Partially Supported | Minor | Medium |
| F-04 | AMR explains Py | 2 | Cannot Evaluate | Minor | Medium |
| F-05 | Corrections are essential | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Karimeddiny et al. (2020) | full_text | confirmed |
| C-002 | T. M. Cham et al. (2021) | full_text | corrected |
| C-003 | S. Karimeddiny et al. (2021) | full_text | confirmed |
| C-004 | L. Liu et al. (2011) | full_text | confirmed |
| C-005 | O. Mosendz et al. (2010) | full_text | confirmed |
| C-006 | C. O. Avci et al. (2014) | full_text | confirmed |
| C-007 | M. Isasa et al. (2015) | full_text | confirmed |
| C-008 | L. Liu et al. (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- SI1 to SI4 were not available.
- No raw data or code; the refit uses points read from the published figure files and covers only 5 and 15 nm.
- Absolute efficiencies could not be recomputed (Ms, Meff, field not given); the prefactor was inferred from the conventional values.
- arXiv versions of sources were read, not the journal versions.
- References not opened are listed in section 6.
