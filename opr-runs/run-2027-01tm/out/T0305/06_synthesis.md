# Review of "NMR/NQR and AC-susceptibility Studies in the Weyl Semimetal Superconductor 1T-MoTe2 under Pressure"

| | |
|---|---|
| Paper | arXiv:2601.21354, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Mo NQR/NMR at ambient pressure, and 125Te NMR and tank-circuit susceptibility to 2.17 GPa, on MoTe2. The data establish a roughly threefold rise of the low-temperature 1/T1T up to about 0.4-0.7 GPa, a saturation above that while Tc keeps rising, clear field-dependent superconducting transitions with an upward-curving Hc2(T) that departs from WHH, and an observed 97Mo NQR pair. Several headline inferences go further than the data: the two-step decrease and multi-gap or unconventional superconductivity rest on features close to the scatter in one run; strong coupling does not follow from the Hc2 fit; and the BCS and beyond-BCS arguments rest on unstated constants and assumptions. Several tabulated or drawn quantities also do not match the paper's own figures (Table II at 1.35 GPa, the "WHH" curves, Kax); these need correcting but do not by themselves overturn a conclusion. The single most important reason for the verdicts is that the superconducting-state data cannot carry the pairing claims.

**In plain language.** The measurements are useful: they show how the electrons in this material change when it is squeezed. The larger conclusions about an unusual kind of superconductivity are not yet shown. Some numbers and curves in the paper disagree with its own graphs and should be corrected.

## 2. What the paper establishes

- Methods that work as shown: transitions detected with the NMR coil (B-01); agreement of FFT and field-sweep spectra (D-01); calculated EFGs that guided the NQR search (A-03), with experimental nuQ = 6.34 MHz, eta = 0.73 (C-01).
- Hc2(T) curves upward and departs from WHH (B-02); a power law follows it over the measured range (B-05); Hc2 rises (B-09) and alpha falls with pressure (B-10).
- 125Te: two crystal resonance branches with 180 degree periodicity (D-03); small change of Kax (D-05); Kiso falls with warming (D-06); no transition signature in the line shape (D-10).
- 1/T1T is constant at low T (E-02), rises with pressure to about 0.7 GPa (E-04), indicating a larger N(E_F) under a constant-coupling assumption (E-05), while Tc keeps rising (E-08).
- At 2.17 GPa, no drop at 0.46 T (F-02) and no coherence peak at 0.31 T (F-03).
- Background statements checked against sources hold (F-08, G-01, G-02, G-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Two-step decrease, multi-gap state and unconventional pairing are not established (F-05, F-06, F-07)

In Fig. 13 the step-like shape at 0.314 T comes from one point at 2.2 K (1.38 s^-1 K^-1) about 0.045 below its neighbours. The two runs where nothing happens scatter with standard deviations of 0.022 and 0.035, and no error bars are given (F-05). No gap model is fitted, data stop near T/Tc = 0.4, and at 3 K, the temperature named in the conclusion, there is no drop (F-06). A missing coherence peak in an applied field is common in conventional superconductors [C-011], so it does not point to unconventional pairing (F-07). The same run is the only one with any drop: at 0.464 T, where the paper's own Hc2 data put the onset near 2.35 K, both runs are flat to 1.4 K (I-7).

To resolve: repeat with error bars, denser points, lower temperatures and lower field, then fit gap models.

#### I-2: Strong coupling does not follow from the Hc2 fit (B-11)

The abstract infers a strong-coupling regime from Hc2(0) and alpha = 1.1. Neither measures coupling strength. The source of the power-law form ties positive curvature to clean-limit and two-band behaviour and notes that its prefactor is not the true Hc2(0) [C-008]. Point-contact work does suggest strong coupling in 1T′ MoTe2 [C-009, abstract only], so the statement may be true; this paper does not show it.

To resolve: a measured gap ratio or specific-heat jump.

### 3.2 Major

#### I-3: Fitted Hc2(0), Tc and alpha at 2.17 GPa (B-06)

The abstract's values come with no uncertainty. The solid curve drawn in Fig. 4(c) needs alpha near 1.2, not 1.1, and nothing is measured below 1.95 K (about half Tc). The zero-temperature field depends on the model: 0.75 T from the paper's own WHH-relation value, 1.50 T from the power law, whose source says its prefactor is not the true Hc2(0) [C-008].

To resolve: give uncertainties and the fit range, and measure below 0.5 K.

#### I-4: Agreement with DFT is shown at only two low pressures (E-03)

DFT covers ambient and 0.24 GPa, scaled to the low-temperature data, and rises more slowly than the ambient data. The sense of the change, and a DOS ratio near 1.3, do agree.

To resolve: calculations for all pressures and both structures with one scale factor.

#### I-5: The BCS comparison curve has unstated fitted constants (E-06, E-12)

The Fig. 12 curve is reproduced by a = 11 and Tc(0) = 0.02 K in the paper's formula, not by the 0.1 K ambient Tc the caption says it is matched to. With Tc(0) = 0.1 K it would miss the low-pressure points by up to a factor of about three. That N(E_F) and Tc both rise at low pressure stands; quantitative support for BCS does not follow.

To resolve: state the constants and test them against independent values.

#### I-6: DOS decrease, pairing beyond BCS and magnetic origin (E-07, E-09, E-10)

The decrease of N(E_F) above 0.7 GPa is from 1.73 to 1.65 with error bars of 0.22. The Fig. 11(a) values also differ from the Fig. 10 points: 1.73 at 0.68 GPa lies above every point of that series, whose mean is 1.56; the means at 1.35, 2.03 and 2.17 GPa are 1.64, 1.61, 1.50. What holds is that 1/T1T stops rising while Tc keeps rising. That shows N(E_F) seen at Te does not by itself explain Tc; it does not show pairing outside BCS, because the phonons and coupling may change across the structural transition (DFT finds similar coupling in the two phases [C-006], which is a point in the paper's favour but also does not explain the rise). No magnetic fluctuations are seen: 1/T1T is flat in temperature above 0.4 GPa.

To resolve: tabulated 1/T1T with errors; phonon, coupling or specific-heat data under pressure.

#### I-7: The 0.31 T drop is not reconciled with the 0.46 T runs (F-01)

At 1.4 K the 0.46 T runs sit at about half the reported Hc2, yet show nothing, while the 0.31 T run drops by about 17%.

To resolve: repeat both fields with recovery curves and Tc detected during the T1 measurement.

## 4. Minor and cosmetic points

- B-03, B-04: the curves called WHH are parabolas, and the stated formula is inconsistent (the parabola has Hc2(0) = -0.5 Tc dHc2/dT, not -0.693). The quoted 0.75, 0.42 and 0.096 T do match the 0.693 relation with the slope next to Tc, which should be stated. A correct WHH curve lies further below the data, so the deviation stands.
- B-07: Table II at 1.35 GPa (1.21 T, alpha 1.4) gives 0.46 T at 1.48 K, where point and curve are at 0.35 T; the drawn curve corresponds to about 0.9 T.
- B-08: the 0.68 GPa value, 1.14 T, extrapolates 19-fold beyond the largest measured field; it should not be quoted as Hc2(0).
- D-02: Kax = -0.05% allows a powder width of 0.021 MHz, but the simulation in Fig. 6 is 0.046 MHz wide (|Kax| about 0.12%). Refit and state the definition and shift reference.
- D-09: the shift and 1/T1T both rise at low pressure, but above 0.68 GPa Kiso falls by a factor of 2.4 and 1/T1T by under 10%. A K-chi analysis would show whether the hyperfine coupling changes.
- A-01: XRD is stated but not shown. A-02: heating was tested only at 4.2 K.
- C-02: the text gives 97nuQ = 0.54; the figure gives 6.34 MHz. C-05: 0.086 x 6.34 is 0.545, not 0.57 MHz.
- C-03: "highly accurate" DFT misses the line splitting by more than a factor of two.
- C-04: calculated site splittings would be resolvable; the second pair may lie outside the swept windows.
- D-04: the crystal shifts do not add up to the powder width. The line A values print Kiso twice.
- D-07: "Kax" should read Kiso. D-08: 0.32 and 0.40 GPa spectra and shifts look exchanged.
- D-11: a broad powder line limits what can be said about sensitivity to symmetry.
- E-01: the "clear evidence" for contact coupling is not named.
- E-11: the Fig. 10 caption says Td up to 2.17 GPa.
- F-04: the coherence peak is just below Tc, not above it.
- G-04: points labelled Ref. 8 in Fig. 12 do not match the preprint of that work.
- Fig. 7 caption: "90 degree" symmetry and panel assignments disagree with the panels. The frequency shift in Fig. 4(b) has an unexplained sign and size (B-01).
- Sec. 2 cites Ref. 14, a paper on an exchange potential [C-010, abstract], for the WIEN2k package.

## 5. Concerns raised at intake

Not a focused review.

## 6. References

Refs. 9, 12 and 16 support the use made of them; 6, 7 and 11 likewise (11 from its abstract). Ref. 8 supports the structural statement, but its preprint does not match the Fig. 12 points. Ref. 19 supports the functional form only: its exponent is 1+alpha, and it warns that the prefactor is not Hc2(0). Ref. 10 reports wide phase coexistence. Ref. 14 could not be judged from its abstract.

## 7. Methods

Sound: dense field series, two spectral methods, a second field as comparison for the superconducting-state T1, and an explicit statement that those data are not conclusive. Gaps: the drawn WHH curves; fit uncertainties and ranges; lineshape-fit definition; how Fig. 11(a) and the BCS curve were obtained; recoveries and error bars below Tc; characterisation and phase fractions; no data statement.

## 8. What would settle the open questions

1. Repeat 125Te T1 at 2.17 GPa with error bars, recoveries, lower temperature and field, with Tc detected in situ. (Resolves the Critical issue I-1.)
2. A gap ratio or specific-heat jump on these samples. (Resolves I-2.)
3. Redraw WHH, refit the power law with uncertainties, and correct Table II.
4. Tabulate 1/T1T and reconcile Figs. 10 and 11.
5. Refit the Knight-shift spectra and state the reference.
6. Phonon, electron-phonon or specific-heat data under pressure.

The first two are the smallest set that resolves the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Deviation from WHH | established |
| B-05: Power law describes Hc2(T) | established |
| B-06: Hc2(0) = 1.50 T, alpha = 1.1 at 2.17 GPa | established in part |
| B-09: Hc2(0) rises with pressure | established |
| B-10: alpha falls with pressure | established |
| B-11: Strong coupling | not established |
| D-10: Transition not seen in Te NMR | established |
| E-02: Korringa at ambient | established |
| E-03: 1/T1T agrees with DFT | established in part |
| E-04: 1/T1T rises to 0.7 GPa | established |
| E-05: Rise means larger DOS | established |
| E-06: DOS mirrors Tc, BCS | established in part |
| E-07: DOS decreases above 0.7 GPa | established in part |
| E-08: Tc keeps rising | established |
| E-09: Pairing beyond BCS | established in part |
| F-03: No coherence peak | established |
| F-05: Two-step decrease | not established |
| F-06: Multi-gap state | not established |
| F-07: Possibly unconventional | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase of the samples | 1 | Cannot Evaluate | Minor | High |
| A-02 | RF heating test | 1 | Partially Supported | Minor | High |
| A-03 | Calculated EFG at the two sites | 1 | Supported |  | High |
| B-01 | Tank-circuit detection | 1 | Supported |  | High |
| B-02 | Deviation from WHH | 2 | Supported |  | High |
| B-03 | The WHH expression used | 1 | Contradicted | Minor | High |
| B-04 | Quoted WHH zero-temperature fields | 2 | Partially Supported | Minor | Medium |
| B-05 | Power-law description | 1 | Supported |  | High |
| B-06 | Hc2(0), Tc and alpha at 2.17 GPa | 2 | Partially Supported | Major | High |
| B-07 | Table II at 1.35 GPa | 2 | Contradicted | Minor | High |
| B-08 | Table II at 0.68 GPa | 2 | Unsupported | Minor | High |
| B-09 | Pressure dependence of Hc2(0) | 2 | Supported |  | Medium |
| B-10 | Pressure dependence of alpha | 1 | Supported |  | Medium |
| B-11 | Strong coupling from Hc2 | 2 | Unsupported | Critical | Medium |
| C-01 | Experimental quadrupole parameters | 1 | Supported |  | High |
| C-02 | Printed 97Mo frequency | 1 | Contradicted | Cosmetic | High |
| C-03 | Accuracy of the DFT EFG | 1 | Partially Supported | Minor | High |
| C-04 | Why one Mo site is seen | 1 | Contradicted | Minor | High |
| C-05 | 95Mo quadrupole frequency | 1 | Contradicted | Cosmetic | High |
| D-01 | FFT against field sweep | 1 | Supported |  | High |
| D-02 | Kiso and Kax from the powder fit | 1 | Contradicted | Minor | High |
| D-03 | Single-crystal angular dependence | 1 | Supported |  | High |
| D-04 | Crystal data against powder model | 1 | Unsupported | Minor | High |
| D-05 | Axial shift against T and P | 1 | Supported |  | Medium |
| D-06 | Isotropic shift against T | 1 | Supported |  | Medium |
| D-07 | Kax written for Kiso | 1 | Contradicted | Cosmetic | High |
| D-08 | Isotropic shift against pressure | 1 | Partially Supported | Minor | High |
| D-09 | Shift against relaxation | 2 | Partially Supported | Minor | High |
| D-10 | Transition not seen in the line shape | 1 | Supported |  | Medium |
| D-11 | Sensitivity of the hyperfine coupling | 1 | Partially Supported | Minor | Medium |
| E-01 | Fermi contact dominance | 2 | Unsupported | Minor | High |
| E-02 | Korringa behaviour | 1 | Supported |  | High |
| E-03 | Agreement with DFT | 2 | Partially Supported | Major | High |
| E-04 | Rise of 1/T1T with pressure | 1 | Supported |  | High |
| E-05 | DOS increase from relaxation | 2 | Supported |  | Medium |
| E-06 | Tc against N(EF) at low pressure | 2 | Partially Supported | Major | High |
| E-07 | Decrease of N(EF) | 2 | Partially Supported | Major | High |
| E-08 | Tc above 0.7 GPa | 1 | Supported |  | High |
| E-09 | Pairing beyond BCS | 2 | Partially Supported | Major | Medium |
| E-10 | Magnetic origin | 2 | Unsupported | Major | High |
| E-11 | Phase named in Fig. 10 | 1 | Contradicted | Cosmetic | High |
| E-12 | Normalisation of the BCS curve | 1 | Contradicted | Major | High |
| F-01 | Relaxation drop at 0.31 T | 2 | Partially Supported | Major | High |
| F-02 | No drop at 0.46 T | 1 | Supported |  | High |
| F-03 | No coherence peak seen | 2 | Supported |  | Medium |
| F-04 | Where the coherence peak is | 1 | Contradicted | Minor | High |
| F-05 | Two-step decrease | 2 | Unsupported | Critical | Medium |
| F-06 | Multi-gap state | 2 | Unsupported | Critical | High |
| F-07 | Unconventional superconductivity | 2 | Unsupported | Critical | High |
| F-08 | 1T′ phase at 2.17 GPa | 1 | Supported |  | Medium |
| G-01 | Structural transition under pressure | 1 | Supported |  | High |
| G-02 | Tc enhancement | 1 | Supported |  | High |
| G-03 | Pairing symmetry in the literature | 1 | Supported |  | Medium |
| G-04 | Literature points in Fig. 12 | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Piva et al. 2023 | full_text (preprint) | confirmed |
| C-002 | Takahashi et al. 2017 | full_text (preprint) | confirmed |
| C-003 | Guguchia et al. 2017 | full_text (preprint) | confirmed |
| C-004 | Hu et al. 2019 | full_text (preprint) | confirmed |
| C-005 | Qi et al. 2016 | full_text (preprint) | confirmed |
| C-006 | Heikes et al. 2018 | full_text (preprint) | confirmed |
| C-007 | Wang et al. 2016 | full_text (preprint) | confirmed |
| C-008 | Mueller et al. 2001 | full_text (preprint) | confirmed |
| C-009 | Zhang et al. 2024 | abstract | confirmed |
| C-010 | Tran and Blaha 2009 | abstract | confirmed |
| C-011 | Curro, review of NMR in heavy-fermion superconductors (arXiv:0812.1031) | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; refs. 11 and 14 were read as abstracts only.
- Values were read or traced from the paper's figures; no raw data are available.
- Phase 7 was run in a separate context; its log is 07_verification.md.
- C-010 is confirmed only as a paper on an exchange potential; its full text was not opened.
- The WHH solution was computed by this review (orbital, dirty limit, no paramagnetic or spin-orbit terms); a paramagnetic term would lower the curves somewhat.
- The checklist cards' own benchmark sources were not opened and are not relied on.
- The reference list entry 22 (a book without title) was not checked. Band-structure calculations were not reproduced.
