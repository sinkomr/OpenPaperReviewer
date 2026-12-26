# Review of "Emergence of Subdominant Quadrupolar Order in the 5d2 Multipolar Mott Insulator Ba2CaOsO6"

| | |
|---|---|
| Paper | arXiv:2609.14223v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 43Ca NMR, magnetization and relaxation data on enriched Ba2CaOsO6 and concludes that local cubic symmetry breaks spontaneously at about 50 K, revealing a quadrupolar component beside octupolar order. The line, shift and relaxation anomalies near 50 K are shown and are useful new data. The symmetry-breaking conclusion is not established: it rests on an uncalibrated nutation shift with untested non-quadrupolar causes, and even a real electric field gradient measured in 7.95 T could be induced by the field in a purely octupolar state.

**In plain language.** The material changes its behaviour near 50 K, and the measurements show this clearly. The paper's further step, that the atoms' surroundings become lopsided by themselves, depends on one indirect test. That test has not been checked against ordinary instrumental and magnetic causes.

## 2. What the paper establishes

- A cubic double perovskite was made, with Curie-Weiss constants matching literature (A-05), and no ferromagnetic hysteresis (A-06).
- One narrow 43Ca line above the transition (B-01), Curie-Weiss behaviour and anomalies near 50 K (B-04), growth of the width from about 6 to 20 kHz (B-07) and a mode-mean separation below T* (B-05).
- Large ordered dipoles are excluded, consistent with earlier work (B-10).
- T1^-1 is flat above 50 K and falls by a factor of roughly 30 to 60 below (D-01, D-03); the stretching exponent falls, indicating a spread of rates at low temperature (D-05).
- The plotted nutation maxima move to smaller nominal RF drive on cooling (C-02), and the selective-excitation factor of 4 is correct (C-06).
- The doped-compound precedent is correctly cited (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The nutation shift does not yet demonstrate an electric field gradient (C-04, E-01, E-02, E-05, C-01, C-03, E-12)

The echo maximum moves from about 4.5 (75 K) to 1.5 (5 K) in arbitrary units of H1 tp (Fig. 3). No pulse length, RF field, calibration against temperature, reference nucleus or derived nu_Q is given. The 75 K reference is a free-induction decay, not the echo sequence, and the sine fits have free offsets. The paper excludes magnetic causes by stating that static fields cannot change nutation (C-03); a detuned spin does nutate faster [C-011], and the line broadens over the same range. A colder probe coil also raises H1 at fixed input (speculative size, up to about a factor of 2 under the stated assumptions of C-04). If all quadrupole satellites lie inside the measured spectrum, the line width limits the quadrupole frequency to about 26 kHz (my calculation), and selective excitation would need weak, long pulses; if it is far larger, the satellites are all unobserved. The paper does not say which. Consequently the onset temperature, spontaneity and intrinsic character of the symmetry breaking (E-01, E-02, E-05, E-12, C-01) are not established. **Resolution:** nutation with calibrated H1 at every temperature on a cubic reference, same sequence throughout, and a simulated nu_Q consistent with the spectra. A gradient may well exist; the data shown do not decide it.

#### I-2: A quadrupole seen in 7.95 T need not be a second order parameter (E-04, E-07)

All NMR is in a field. Symmetry allows a field to induce a T2g quadrupole linearly in an octupolar state (T1g x A2g = T2g), through admixture of the excited triplet; my estimate of the size is about 2%. Since no gradient value is derived, the data cannot say whether an effect of that size would produce the nutation shift. Field-linear octupole-strain coupling is established theory [C-007], and field-induced mixed order in 5d2 models is in the paper's own reference 33 [C-005]. The statement that a Gamma2 octupole cannot generate quadrupolar distortions holds only at zero field. **Resolution:** field dependence of the gradient, extrapolated to zero field.

### 3.2 Major

#### I-3: Line width and skew do not identify quadrupoles or octupoles (B-06, B-08, E-03, E-09)

Static or field-induced magnetic shifts broaden and skew a powder line without any gradient; the paper notes that first-order quadrupole coupling alone gives symmetric spectra. No K and EFG tensor fit is made. The theoretical broadening and skew invoked for octupolar order were calculated for Na-impurity samples [C-004]. The data fit a weak-moment hidden order but do not single out which.

#### I-4: Relaxation heterogeneity is not a measurement of octahedral distortions (D-06, E-14)

A stretched exponent shows a spread of rates. It does not identify broken cubic symmetry, quadrupole mixing or T2g admixture. One sample with about 14% BaCO3 and a suspected antisite line leaves disorder open.

#### I-5: The theory framing and the new constraint outrun the data (E-06, E-15)

Theory cited by the paper already treats coexisting quadrupolar and octupolar states [C-004, C-005] and places these compounds near a quadrupole-octupole boundary [C-012]. The new data constrain theory through widths and relaxation; the quadrupolar constraint awaits I-1.

## 4. Minor and cosmetic points

- A-01: no refined site occupancies or uncertainties.
- A-02: about 14% BaCO3 (Fig. 5) is called trace (p.6).
- A-03: no statement of a mass correction for the BaCO3; if 14% by weight and uncorrected, mu_eff would be about 7% low.
- A-04: no data for the naturally abundant sample.
- A-07: secondary phases are not excluded by M(H).
- A-08: the ZFC-FC split persists far above T*.
- B-02, B-03: satellite absence above T* and its antisite origin are not shown.
- B-09: the 500 kHz 23Na value is not recoverable from the cited figures (preprint version).
- C-05: the I = 5/2 nutation calculation could not be checked.
- D-02: rescaling a quadrupolar relaxation peak by gamma^2 is not like for like.
- D-04: the gap fit has an unstated constant, range and uncertainty.
- E-08: the trigonal-compression inequality is reversed relative to its source [C-003].
- E-10, E-11: asymmetry points to magnetic anisotropy; the onset below T* is gradual.
- E-13: the proposal attributed to reference 21 was not found in its arXiv version.
- F-02: octupolar order in the pristine compound is a proposal.
- Fig. 1c's K^-1 unit and Eq. (4) are wrong as printed (methods Topic 4).

## 6. References

References 24 and 33 support their use; 26 supports in part (inequality reversed); 21 supports the doped-sample result but not the strain proposal; 28 does not support its use as a clean-compound prediction; 46 and 47, the basis of the nutation method, were not opened.

## 7. Methods

Sound: cubic structure and Curie-Weiss analysis, monotonic data trends, saturation-recovery trends. Gaps: nutation calibration and controls, no tensor line-shape model, field dependence, sample mass balance, one sample, data on request only.

## 8. What would settle the open questions

1. Calibrated nutation at all temperatures with one sequence, with tp, H1 and nu_Q (smallest set, with 2).
2. Field dependence of the gradient down to low field, or a zero-field probe.
3. Powder-pattern fits with K and EFG tensors at two fields.
4. A second, phase-pure sample with a full Rietveld table.
5. Fits of T1 with the I = 7/2 recovery law.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: nutation confirms a finite EFG | not established |
| E-01: BLPS discovered at T* | not established |
| E-02: spontaneous symmetry breaking | not established |
| E-03: NMR supports octupolar order | established in part |
| E-04: multicomponent order | not established |
| E-05: intrinsic to the clean limit | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cubic structure and ordering | 1 | Partially Supported | Minor | Medium |
| A-02 | Amount of secondary phase | 1 | Contradicted | Minor | High |
| A-03 | No effect of BaCO3 on magnetic properties | 1 | Partially Supported | Minor | Medium |
| A-04 | Enriched and natural samples identical | 1 | Unsupported | Minor | High |
| A-05 | Curie-Weiss constants | 1 | Supported | none | High |
| A-06 | Small nonlinear M(H), no hysteresis | 1 | Supported | none | High |
| A-07 | No secondary-phase contribution | 1 | Partially Supported | Minor | High |
| A-08 | ZFC-FC bifurcation and TRS breaking | 2 | Partially Supported | Minor | High |
| B-01 | Single line at 80 K | 1 | Supported | none | High |
| B-02 | Satellite absent above T* | 1 | Partially Supported | Minor | Medium |
| B-03 | Satellite from anti-site disorder | 1 | Partially Supported | Minor | Medium |
| B-04 | Curie-Weiss above T*, anomalies at T* | 1 | Supported | none | High |
| B-05 | Mode-mean bifurcation | 2 | Supported | none | Medium |
| B-06 | Skewness marks BLPS onset | 3 | Unsupported | Major | Medium |
| B-07 | Width increase | 1 | Supported | none | High |
| B-08 | Width from fields and EFG | 2 | Partially Supported | Major | Medium |
| B-09 | Comparison with doped compound width | 1 | Partially Supported | Minor | Medium |
| B-10 | No large ordered dipole | 1 | Supported | none | Medium |
| C-01 | 50 K weakest response | 2 | Unsupported | Major | Medium |
| C-02 | Nutation maximum moves down on cooling | 2 | Supported | none | Medium |
| C-03 | Magnetic fields cannot shift nutation | 2 | Contradicted | Major | High |
| C-04 | Nutation confirms finite EFG | 3 | Unsupported | Critical | Medium |
| C-05 | I = 5/2 calculations consistent | 1 | Cannot Evaluate | Minor | Low |
| C-06 | Factor of four for selective excitation | 1 | Supported | none | High |
| D-01 | T1 flat above T*, no peak | 1 | Supported | none | High |
| D-02 | Excludes polaron relaxation channel | 2 | Partially Supported | Minor | Medium |
| D-03 | Large drop below T* | 1 | Supported | none | Medium |
| D-04 | Activation gap | 2 | Partially Supported | Minor | Medium |
| D-05 | Beta falls below T* | 2 | Supported | none | Medium |
| D-06 | Inhomogeneity from broken cubic symmetry | 3 | Unsupported | Major | Medium |
| E-01 | BLPS discovered at T* | 3 | Unsupported | Critical | Medium |
| E-02 | Finite EFG shows spontaneous symmetry breaking | 3 | Unsupported | Critical | Medium |
| E-03 | NMR supports octupolar order | 2 | Partially Supported | Major | Medium |
| E-04 | Subdominant quadrupole, multicomponent order | 3 | Unsupported | Critical | Medium |
| E-05 | Intrinsic to the clean 5d2 limit | 3 | Unsupported | Critical | Medium |
| E-06 | Beyond conventional theory | 2 | Unsupported | Major | Medium |
| E-07 | Gamma2 octupole cannot generate quadrupoles | 2 | Partially Supported | Major | High |
| E-08 | Condition on trigonal compression | 1 | Contradicted | Minor | High |
| E-09 | Predicted broadening and skew observed | 2 | Unsupported | Major | High |
| E-10 | Asymmetry is significant | 1 | Partially Supported | Minor | Medium |
| E-11 | Abrupt change only at T* | 2 | Partially Supported | Minor | Medium |
| E-12 | Intrinsic lattice symmetry breaking, not disorder | 3 | Unsupported | Major | Medium |
| E-13 | Strain proposed to enhance BLPS temperature | 1 | Unsupported | Minor | Medium |
| E-14 | Heterogeneous locally distorted octahedra | 3 | Unsupported | Major | Medium |
| E-15 | New constraint on theory | 2 | Partially Supported | Major | Medium |
| F-01 | BLPS seen in doped compound | 1 | Supported | none | High |
| F-02 | Pristine compound: single octupolar transition | 1 | Partially Supported | Minor | High |
| F-03 | Hidden order debated | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cong et al. | full_text | confirmed |
| C-002 | Okamoto et al. | full_text | confirmed |
| C-003 | Rayyan | full_text | confirmed |
| C-004 | Voleti et al. | full_text | confirmed |
| C-005 | Kozlowski | full_text | confirmed |
| C-006 | Thompson et al. | full_text | confirmed |
| C-007 | Patri et al. | full_text | confirmed |
| C-008 | Maharaj et al. | full_text | confirmed |
| C-009 | Freude and Haase | metadata | unverified |
| C-010 | Fukushima and Roeder | metadata | unverified |
| C-011 | Wilson et al. | full_text | confirmed |
| C-012 | Churchill and Kee | abstract | confirmed |
| C-014 | Celiberti et al. | abstract | confirmed |

## Appendix C: Limits of this review

- References [46] and [47] were not opened. Reference [21] was read as arXiv v2; the published version was not reachable. Cited sources were read in relevant sections, not cover to cover.
- No raw data; values from figures carry reading uncertainties.
- The hyperfine coupling, quadrupole bounds (first- and second-order), coil-Q estimate, field-induced amplitude and recovery simulation are this review's estimates with the stated assumptions.
- RF enhancement in magnetic solids is stated from general knowledge and not verified.
