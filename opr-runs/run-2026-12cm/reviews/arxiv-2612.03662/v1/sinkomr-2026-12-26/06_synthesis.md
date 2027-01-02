# Review of "Stacking disorder and photoluminescence quenching in the two-dimensional hybrid perovskite (PEA)2PbI4 under pressure"

| | |
|---|---|
| Paper | arXiv:2612.03662v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports X-ray diffraction, photoluminescence (PL) and far-infrared (FIR) reflectivity on (PEA)2PbI4 to about 10 GPa, and concludes that a collapse of stacking order at 6–7 GPa most likely quenches the free-exciton emission. The softer c axis, the step in a and b, the hardening infrared mode and the absence of a metallic response largely stand. The central conclusion does not yet: no diffraction data show the broadening along c∗, no calibrated intensity data establish a quenching at 6–7 GPa, and the spectrum offered as irreversible was taken at about 1 GPa residual pressure, which alone accounts for most or possibly all of its peak shift. The silicone-oil medium is also unlikely to be hydrostatic in this range, which leaves stress as an untested cause of the anomalies.

**In plain language.** The authors squeezed a layered crystal and saw its glow and structure change. They propose that the stacked layers lose their order and that this dims the glow. The paper does not show the measurements needed to see that disorder, and shows the dimming only as an uncalibrated colour map. Its evidence for permanent damage was collected while the crystal was still partly squeezed.

## 2. What the paper establishes

- The c axis compresses about twice as much as a and b (B-01, B-04), and a and b drop by a further 2–3% between 6 and 7 GPa in these loadings (B-05).
- The apparent bulk modulus is about 2.5 times below the value of Liu et al. (B-03); the fit reproduces from the plotted points (B-02).
- The free exciton red-shifts by about 0.39 eV to 6.5 GPa (C-01); no trend is resolved in the self-trapped-exciton position (C-02); the free-exciton peak recovers after cycles to 6 GPa (C-06).
- A polar mode hardens from about 87 to 119 cm−1 between 1 and 4 GPa (D-01, D-03, D-04). The processing of the infrared data is described and its effect on the fit is quantified.
- There is no sign of bulk in-plane metallization to 9 GPa; a conductivity bound of order 10 Ω−1 cm−1 reproduces in an independent Fresnel estimate (D-08, D-09, D-11).

## 3. Main problems

### 3.1 Critical

#### I-1: Stacking disorder is neither shown nor separated from stress (B-06, B-07, E-03, E-04)

The broadening of reflections along c∗ is the paper's "direct structural evidence", but no frame, pattern, line cut or width appears at any pressure; Fig. 1 plots positions only, and its error bars exclude the width (B-06). The contrasting sharpness of the a and b reflections is also not shown (B-07). The attribution of the anomalies to a stacking collapse, and of the PL quenching to that collapse, therefore rests on a coincidence in pressure between features of which two (broadening, a quenching step) are not demonstrated and one (irreversibility, I-2) is confounded (E-03, E-04). Non-hydrostatic stress (I-3) would produce similar signatures. Resolving it needs widths of 00l and hk0 reflections against pressure in a gas medium, on compression and decompression. The idea may well be right; it has not been tested.

#### I-2: The irreversible spectrum was not taken at ambient pressure (C-07)

Sec. III.B puts the spectrum recovered after 7.3 GPa at a residual pressure of about 1 GPa, although Fig. 3 labels it "0 GPa". Its free-exciton peak is near 558 nm against 526 nm initially (135 meV). The paper's own Fig. 2b gives about 546 nm (86 meV) at 1 GPa and 558 nm near 1.4 GPa. Most of the shift, and within the looseness of "∼1 GPa" possibly all of it, is elastic. The weaker self-trapped band does not decide the matter (I-6). It is one run. Opening the cell and measuring the same crystal at ambient pressure, with a repeat, would settle it.

### 3.2 Major

#### I-3: The pressure medium is not shown to be hydrostatic (A-02)

The PL and XRD loads use silicone oil, described as transmitting pressure hydrostatically. Angel et al. (J. Appl. Cryst. 40, 26, 2007; abstract read) report diffraction-peak broadening in silicone oils from about 0.9 GPa and give that as the practical limit. Crystals "below one millimeter thick" were loaded against an 80 µm gasket with no loaded thickness stated. Shear or uniaxial stress can broaden reflections, quench PL and leave damage. The paper also sets the oil aside as a cause of its disagreement with Liu et al. because both used it, although sample size and cell geometry differ greatly (B-10).

#### I-4: The red-shift is not linear (C-01)

Points digitized from Fig. 2b give about −93 meV/GPa below 1.3 GPa and about −45 meV/GPa above 3.5 GPa. A straight line leaves residuals of +20, −32 and +29 meV at low, middle and high pressure; a quadratic (−92 meV/GPa initial slope, curvature term +5.0 meV/GPa²) halves the rms residual. The figure of −63 meV/GPa is an average. It also feeds the comparison with Liu et al. (B-11, listed under minor points).

#### I-5: The quenching at 6–7 GPa is not measured (C-05)

No intensity is plotted against pressure, and the paper says it did not put it on an absolute scale. The colour map of Fig. 2a does show the free-exciton ridge fading sharply above about 6.8 GPa, and Sec. III.B reports very low intensity at 7.3 GPa, but the map has no numbered scale or stated normalization and the collection efficiency changed with repositioning. Sec. IV says the intensity already falls below 6 GPa. Integrated intensity or lifetime under fixed collection conditions is needed to size the step and place it.

#### I-6: The self-trapped band does not mark a reversibility threshold (C-08, C-09)

In Fig. 3 the ratio of self-trapped to free-exciton height is about 0.51 initially, 0.13–0.31 after every cycle to 6.0 GPa or less, and about 0.08 after 7.3 GPa. The paper is right that the self-trapped band fails to recover, but it does so after every cycle, including the 1.0 GPa one; the value after 7.3 GPa is the lowest, by less than the spread among the others. Only the free-exciton lower bound of the 6–7.3 GPa bracket is established.

## 4. Minor and cosmetic points

- B-02: the bulk modulus is an apparent value given the medium.
- B-09: Liu et al. grew crystals by evaporation from γ-butyrolactone at 70 °C, not by inverse-temperature crystallization.
- B-10: that both studies used silicone oil does not show that the stress on the two samples was the same. The paper leaves the discrepancy in bulk modulus open.
- B-11: Fig. 2b gives a shift of about 0.25 eV at 3.5 GPa, not 0.22 eV; the ratio to Liu et al. is about 1.3, not 1.5. The 0.22 eV is the value of the straight line. The unexplained error bars of Fig. 2b would cover it.
- C-04: the absence of an intensity step where the peaks disappear is asserted without data; the paper says it did not quantify the intensity.
- D-06: the reflectivity model, which omits the diamond interface, is a third explanation of the lost spectral weight.
- D-07: "the reflectivity never increases" above 60 cm−1 holds for the 150–300 cm−1 average, not at fixed frequency: in Fig. 4a the mode raises R at 110 cm−1 from about 0.10 to 0.22.
- D-12: the paper's 150–300 cm−1 averages give about 4% between 6.0 and 7.1 GPa, not ≃10%; about 9% is the change to 9 GPa.
- D-13: roughness scattering would be more strongly frequency-dependent than the change described.
- D-14: a decrease of about 4% per pressure point in one loading, for which the paper allows misalignment, does not show that the window is intrinsic. No conclusion of Sec. V rests on it.
- E-06: Thouin et al. probe Raman-active coupling; the sentence concerns polar coupling.
- E-07: priority for following the self-trapped exciton could not be established either way.

## 6. References

Liu et al. support the numbers and mechanism quoted from them, except the growth method. Dragomir et al. support both mode assignments. Celeste et al. (abstract) support the 0.3 GPa spread for the infrared medium. Thouin et al. (preprint; the published record carries a correction, not opened) support the low-frequency coupling for Raman-active modes. Kahmann et al. (abstracts) support a possible defect origin of broad emission. Gunnarsson et al. (preprint) state the Ioffe–Regel condition used. No reference was found to be nonexistent.

## 7. Methods

Sound: description of the infrared processing and its uncertainty; the equation-of-state fit to about 6 GPa; separate media and loadings stated openly. Gaps: stress state not tested; diffraction widths and PL intensities not shown; reversibility compared at unequal pressure; numbers or wording in the text that differ from the figures (B-11, C-01, D-07, D-12); number of loadings and data availability not stated.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Diffraction frames and widths along c∗ and in the plane against pressure, compression and decompression.
2. The same in helium or neon, with the loaded thickness, gold linewidths and several rubies.
3. Spectra of the same crystal at true ambient pressure before and after cycles to 6 and above 7 GPa, repeated.
4. Integrated PL intensity or lifetime against pressure.
5. Tabulated peak energies with fit uncertainties.
6. A repeat infrared loading with the diamond interface in the model.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: c much softer than a and b | established |
| B-05: abrupt contraction of a and b at 6–7 GPa | established |
| B-06: broadening along c∗, loss of stacking order | not established |
| C-01: linear red-shift of −63 meV/GPa | established in part |
| C-02: self-trapped emission nearly pressure-independent | established |
| C-05: strong free-exciton quenching at 6–7 GPa | established in part |
| C-07: irreversible change on decompression | not established |
| D-03: mode hardens from 87 to 119 cm−1 | established |
| D-08: σ1 ≲ 10 Ω−1 cm−1 | established |
| D-11: metallization ruled out | established |
| E-03: anomalies are a stacking-order collapse | not established |
| E-04: collapse most likely quenches the PL | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scope of the measurements | 1 | Supported | none | High |
| A-02 | Hydrostatic transmission by silicone oil | 2 | Contradicted | Major | Medium |
| A-03 | Pressure spread in the FIR medium | 1 | Supported | none | Medium |
| B-01 | c is the softest axis | 1 | Supported | none | High |
| B-02 | Birch–Murnaghan parameters | 2 | Partially Supported | Minor | Medium |
| B-03 | Bulk modulus 2.5 times below Liu et al. | 2 | Supported | none | High |
| B-04 | Contractions at 6 GPa | 1 | Supported | none | High |
| B-05 | Step in a and b between 6 and 7 GPa | 2 | Supported | none | Medium |
| B-06 | Broadening of reflections along c* | 2 | Unsupported | Critical | High |
| B-07 | a and b reflections stay sharp | 2 | Unsupported | Major | High |
| B-08 | Plateau in Liu et al. | 1 | Supported | none | High |
| B-09 | Growth method of Liu et al. | 1 | Contradicted | Minor | High |
| B-10 | Pressure environment excluded as the cause of the discrepancy | 2 | Unsupported | Minor | Medium |
| B-11 | PL red-shift 1.5 times smaller than Liu et al. | 2 | Partially Supported | Minor | Medium |
| C-01 | Linear red-shift at −63 meV/GPa | 1 | Partially Supported | Major | Medium |
| C-02 | STE nearly pressure-independent | 1 | Supported | none | Medium |
| C-03 | Two emission bands | 1 | Supported | none | High |
| C-04 | No abrupt drop in intensity | 2 | Unsupported | Minor | Medium |
| C-05 | Strong FE quenching between 6 and 7 GPa | 2 | Partially Supported | Major | Medium |
| C-06 | FE recovers after cycles to 6 GPa | 1 | Supported | none | High |
| C-07 | Irreversible change on decompression | 2 | Unsupported | Critical | High |
| C-08 | The STE is what fails to recover | 2 | Partially Supported | Major | Medium |
| C-09 | Irreversibility threshold between 6 and 7.3 GPa | 2 | Partially Supported | Major | High |
| C-10 | Possible FE–STE crossing | 2 | Supported | none | Medium |
| D-01 | Single polar mode at 87 cm−1 | 2 | Supported | none | Medium |
| D-02 | Proximity to the Raman mode | 1 | Supported | none | High |
| D-03 | Hardening from 87 to 119 cm−1 | 2 | Supported | none | High |
| D-04 | Mode Grüneisen parameter | 2 | Supported | none | Medium |
| D-05 | Loss of oscillator strength | 2 | Supported | none | Medium |
| D-06 | Reduced effective charge or weight transfer | 2 | Partially Supported | Minor | Medium |
| D-07 | Reflectivity never rises with pressure above 60 cm−1 | 2 | Partially Supported | Minor | High |
| D-08 | Conductivity bound σ1 ≲ 10 Ω−1 cm−1 | 2 | Supported | none | Medium |
| D-09 | More than tenfold below Ioffe–Regel | 1 | Supported | none | Medium |
| D-10 | Plasma-frequency and carrier bound | 2 | Supported | none | Medium |
| D-11 | Metallization ruled out | 1 | Supported | none | High |
| D-12 | A ≃10% step between 6.0 and 7.1 GPa | 1 | Contradicted | Minor | Medium |
| D-13 | Roughness as the likely origin | 2 | Unsupported | Minor | Medium |
| D-14 | The window is a property of the sample | 2 | Unsupported | Minor | Medium |
| E-01 | Red-shift from reduced confinement | 1 | Supported | none | Medium |
| E-02 | STE likely defect-related | 2 | Supported | none | Medium |
| E-03 | Anomalies are a collapse of stacking order | 2 | Unsupported | Critical | Medium |
| E-04 | Collapse as the origin of PL quenching | 2 | Unsupported | Critical | Medium |
| E-05 | Weaker polar coupling | 2 | Supported | none | Medium |
| E-06 | Low-frequency modes dominate coupling | 1 | Partially Supported | Minor | Medium |
| E-07 | First study following the STE under pressure | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al. 2019 | full_text | confirmed |
| C-002 | Angel et al. 2007 | abstract | confirmed |
| C-004 | Celeste et al. 2019 | abstract | confirmed |
| C-005 | Dragomir et al. 2018 | full_text | confirmed |
| C-006 | Kahmann et al. 2020 | abstract | confirmed |
| C-007 | Kahmann et al. 2022 | abstract | confirmed |
| C-008 | Thouin et al. 2019 | full_text | confirmed |
| C-012 | Gunnarsson et al. 2003 | full_text | confirmed |

## Appendix C: Limits of this review

- Values were read and digitized from the figures; no data files are available.
- Angel, Celeste and Kahmann were read as abstracts. Thouin and Gunnarsson were read as preprints.
- Liu's supplementary material was not opened.
- The paper's background references were checked at record level only; no finding rests on them.
- The reflectivity estimate is a normal-incidence Fresnel calculation with an assumed ε∞ of 3.6.
- The paper's error-bar definitions for Fig. 2b are unstated; if they are 1σ position errors, the curvature in I-4 is less significant than the smooth residuals suggest.
