# Review of "Valley-balanced reentrant integer quantum Hall effect in bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2612.36667v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the ν = −2 quantum Hall plateau reappears in a closed pocket where two valley-opposite sub-levels of bilayer graphene cross, and follows the pocket in displacement field, filling, temperature and magnetic field. The observation, the elliptic description of its boundary and the model's balance-point prediction hold up. The one Major point is an interpretation: the absence of a resistive line inside an insulating pocket does not argue against a valley switch there (I-1). Some axis calibrations and units disagree with the stated formulas, without changing the main ratios.

**In plain language.** In two stacked sheets of carbon in a strong magnetic field, the experiment finds a small island of settings where the electrons stop taking part in conduction, probably because they freeze into an ordered pattern. The island is real and clearly shown. One argument about what the frozen state is like goes further than electrical resistance measurements can show.

## 2. What the paper establishes

- A reentrant ν = −2 state with vanishing Rxx and Rxy = h/2e², in three wiring configurations (B-01, B-06, B-07).
- It sits at one crossing of sub-levels, in a D window several times narrower than the orbital transitions and about ten times wider than the valley line (B-02, B-03, B-04); no partner appears above half filling (B-09, B-10).
- It melts between about 210 and 415 mK at 12 T (C-01).
- With field it moves toward half filling, narrows in ν and widens in D, while T0 stays between about 0.25 and 0.31 K (D-01, D-02, D-06, D-08).
- Reading it as an electron solid is reasonable and is worded with care (B-11, E-11), and valley balance controls it (F-03).
- At 12 T the 100 Ω boundary follows an ellipsoid in (ν, D, T): maps and temperature sections agree with fits made at two temperatures, within about one temperature step (C-02, C-03, C-04).
- A phenomenological free energy accommodates this shape and predicts a lower valley polarizability of the solid at balance (E-01, E-02, E-04).

The measurement is done well where it counts: Rxx and Rxy are both shown, the current direction is varied, the filtering artefact in Rxy is stated, and the appendix gives maps at many fields and temperatures.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No resistive line does not mean no valley switch (E-05)

The paper argues that a single-valley solid would likely show a line of finite Rxx between two reentrant regions of opposite polarization, and that none is seen. Both such solids would immobilize the partial level and have σxy = 2e²/h, so no change of Hall conductance has to occur between them and no conducting states need appear. A switch could show as hysteresis in D or a step in layer capacitance instead. The data show no conducting channel inside the pocket; they do not disfavour any of the three or four structures listed. The paper words this cautiously, and its abstract and summary do not rest on it.

## 4. Minor and cosmetic points

- Calibration and axes: Fig. 6's D axis equals the Appendix A formula without ε, a factor 3.4, with the opposite sign (A-04); Fig. 12's density axis is 1.115 times ν eB/h, curves and ν = −2 markers alike (D-07); the CνD axis of Fig. 16 reads V⁻¹ where mV⁻¹ is needed (D-09); the Fig. 7e caption should refer to c (B-08).
- The zero-σxx region of Fig. 2a spans about −1.5 to +3.2 mV/nm, not |D| ≤ 2.5 around zero, and is offset from the pocket of Fig. 3a (B-05).
- The valley-splitting scale is about 2 to 3 K with the cited conversion, not about 1 K; it still exceeds T0 (E-06). It does not by itself separate melting from energy gain (E-07).
- Polarizability: "less polarizable than the liquid" needs "at valley balance" (E-03). In the paper's own Eq. (2), dP/dh exceeds the liquid value once |P| > Pc/√3; with illustrative coefficients it is 0.83 of it at balance and 1.6 near the D edge. A capacitance sweep should expect that shape. This is a calculation by this review.
- Trends: T0 is not monotonic and has no uncertainty (D-03); the comparison with √B or B holds only between end points (D-04); saturation at half filling is built into the guide curve (D-05).
- Fitting: no residuals, uncertainties or second functional form; threshold independence is asserted (C-09); the low-field ellipses are drawn by hand (D-10).
- Interpretations without a test: polarization inside the pocket (C-08), the cause of the asymmetry (E-09), which valley added electrons enter (E-10).
- Daughter-state dips are at the noise level (A-03).
- Citations: the shape statement attributed to [18] could not be checked (C-06); [38] and [31] support narrower statements (E-08, F-04).
- Not given: excitation current, parameter uncertainties, data availability.

## 6. References

All 45 records match, with no correction or retraction found. [10], [23], [24], [29], [36], [37] support their use. [13], [31], [38] support in part. [18] could not be judged for the boundary-shape statement. All ten were read as preprints, in the passages that bear on the cited point. The other references were checked as records only.

## 7. Methods

Transport identification of the state is sound. Gate conversions are not reproducible across figures. The boundary fit agrees with the temperature sections but lacks uncertainties, threshold and functional-form tests. One device is used; no data or code statement is given.

## 8. What would settle the open questions

Most decisive first; the first addresses the Major finding.

1. Layer-resolved capacitance and D-sweep hysteresis through the pocket, compared with dP/dh computed over the whole pocket (I-1, E-03).
2. The capacitances, ν calibration and D offsets used for each figure.
3. Residuals and alternative forms for the boundary, and two other thresholds.
4. Current-bias and microwave measurements inside the pocket.
5. Uncertainties on T0 and ν0, and a second device or cooldown.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: reentrant ν = −2 plateau | established |
| B-02: only at one valley crossing | established |
| B-03: window several times below orbital fields | established |
| B-04: ten times wider than the valley line | established |
| B-11: suggests an electron solid | established |
| C-02: elliptic boundary in ν, D, T | established |
| D-01: shifts toward half filling | established |
| D-02: onset temperature barely changes | established |
| E-01: captured by a phenomenological G-L model | established |
| E-02: predicts reduced polarizability | established |
| F-03: valley balance as control parameter | established |

"Established" for B-11 means that the data support the suggestion as worded.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heterostructure | 1 | Supported | none | High |
| A-02 | Quality features | 1 | Supported | none | Medium |
| A-03 | Daughter states | 2 | Partially Supported | Minor | Medium |
| A-04 | Gate conversion | 1 | Contradicted | Minor | High |
| A-05 | Unquantized ν = −1 plateau | 1 | Supported | none | Medium |
| B-01 | Reentrant ν = −2 plateau | 2 | Supported | none | High |
| B-02 | Only at one crossing | 2 | Supported | none | Medium |
| B-03 | Window against orbital transitions | 1 | Supported | none | High |
| B-04 | Window against valley line | 1 | Supported | none | Medium |
| B-05 | Pocket position and extent | 1 | Partially Supported | Minor | Medium |
| B-06 | Linecut reentrance | 1 | Supported | none | High |
| B-07 | Stripe phase disfavoured | 2 | Supported | none | Medium |
| B-08 | Fig. 7e caption | 1 | Contradicted | Cosmetic | High |
| B-09 | No other reentrant state | 1 | Supported | none | Medium |
| B-10 | Asymmetry about half filling | 1 | Supported | none | High |
| B-11 | Electron-solid reading | 2 | Supported | none | Medium |
| C-01 | Melting sequence | 1 | Supported | none | High |
| C-02 | Elliptic boundary | 2 | Supported | none | Medium |
| C-03 | Prediction at other temperatures | 2 | Supported | none | Medium |
| C-04 | Low-temperature saturation | 2 | Supported | none | Medium |
| C-05 | Earlier saturation and parabolas | 1 | Supported | none | Medium |
| C-06 | Boundary in wide quantum wells | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Valley line on warming | 1 | Supported | none | Medium |
| C-08 | Polarization inside the pocket | 2 | Unsupported | Minor | Medium |
| C-09 | Threshold independence | 1 | Unsupported | Minor | High |
| D-01 | Shift toward half filling | 1 | Supported | none | High |
| D-02 | Onset barely changes | 1 | Supported | none | Medium |
| D-03 | Weak increase of onset | 1 | Partially Supported | Minor | High |
| D-04 | Slower than Coulomb scaling | 2 | Partially Supported | Minor | Medium |
| D-05 | Saturation toward half filling | 2 | Partially Supported | Minor | Medium |
| D-06 | Not fixed density | 1 | Supported | none | High |
| D-07 | Density markers | 1 | Partially Supported | Minor | High |
| D-08 | Narrower in ν, wider in D | 1 | Supported | none | Medium |
| D-09 | Tilt parameter | 1 | Partially Supported | Minor | High |
| D-10 | Low-field manual ellipses | 2 | Partially Supported | Minor | Medium |
| E-01 | Phenomenological G-L description | 2 | Supported | none | Medium |
| E-02 | Predicted polarizability (abstract) | 2 | Supported | none | High |
| E-03 | Solid less polarizable than liquid | 2 | Partially Supported | Minor | High |
| E-04 | Balance response formula | 1 | Supported | none | High |
| E-05 | No abrupt valley switch | 2 | Unsupported | Major | Medium |
| E-06 | Valley-splitting scale | 2 | Partially Supported | Minor | Medium |
| E-07 | Meaning of T0 | 2 | Unsupported | Minor | Medium |
| E-08 | Hartree-Fock comparison | 2 | Partially Supported | Minor | Medium |
| E-09 | Missing partner | 2 | Unsupported | Minor | Medium |
| E-10 | Meaning of the tilt | 2 | Unsupported | Minor | High |
| E-11 | Limits of transport | 1 | Supported | none | High |
| F-01 | Orbital-crossing precedent | 1 | Supported | none | High |
| F-02 | Novelty at valley crossings | 2 | Supported | none | Medium |
| F-03 | Valley balance as control | 2 | Supported | none | Medium |
| F-04 | Gap maximum near 25 T | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., doi:10.1103/PhysRevLett.122.026802 | full_text | confirmed |
| C-002 | Haug et al., doi:10.1103/sh8l-v7yf | full_text | confirmed |
| C-003 | Manoharan et al., doi:10.1103/PhysRevLett.77.1813 | full_text | confirmed |
| C-004 | Huang et al., doi:10.1103/PhysRevX.12.031019 | full_text | confirmed |
| C-005 | Kumar et al., doi:10.1038/s41467-025-62650-9 | full_text | confirmed |
| C-006 | Hunt et al., doi:10.1038/s41467-017-00824-w | full_text | confirmed |
| C-007 | Li et al., doi:10.1126/science.aao2521 | full_text | confirmed |
| C-008 | Domaretskiy et al., arXiv:2603.29891 | full_text | confirmed |
| C-009 | Deng et al., doi:10.1103/PhysRevLett.108.086803 | full_text | confirmed |
| C-010 | Dora et al., doi:10.1103/PhysRevB.108.235153 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the ten deep-dived sources were not opened; they were read as preprints, by the passages bearing on the cited point.
- References outside that list were checked for their records only, so the sentences they support are unverified in content.
- No raw data were available. Values read from figures carry the stated reading uncertainties.
- The dP/dh calculation (E-02, E-03) uses the paper's Eq. (2) with λ1 = 0 and a continuous transition; a first-order transition or λ1 ≠ 0 would change the numbers.
- The half-widths compared under C-02 were read from colour-coded figure panels and are approximate.
- The search for earlier work was a single web search plus the paper's own references.
