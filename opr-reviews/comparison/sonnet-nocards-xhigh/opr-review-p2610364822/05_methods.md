# Phase 5: Methods deep-dive

Nine topics. No technique cards were installed in this run (ablation), so the standards below come from the core checklist items (P-1 to P-22), the ad hoc items of Phase 1 (P-23 to P-31) and the sources opened in this run. Where a standard is the reviewer's judgement and not a source, the text says so.

## Topic 1: Sample preparation and microstructure

**What the paper does.** Cu (99.999%) and Nb are arc-melted, melted again by RF in a levitation configuration, and annealed in a resistive furnace; compositions x = 3, 5, 10, 15, 20 wt%Nb; "exceeded 50 prepared samples", of which two are described (Table 1). A cooling rate of about 2800 K/s is given for the first melt (Eq. 3). SEM statistics (spacing about 1.2 µm, mean diameter above 2.2 µm, density 1.785 grain/µm²) are quoted, with the images and EDS/EDX in other references or "elsewhere" (pp. 3-6, 33).

**What standard practice requires.** Microstructure that carries an array interpretation is shown by images with counted statistics and composition data. Cu-Nb microstructure depends on the cooling rate, and superconductivity of as-cast Cu-Nb has been attributed to a connected Nb network above a critical Nb concentration of 10-12 wt% [C-001]. A route called reproducible is repeated on independent batches, with the outcomes reported (P-19, P-31, P-24, P-25).

**Assessment.** Gap. The annealing time is one to two hours at 1100 °C in one place and 48 hours in another, and 1100 °C is above the copper melting point the paper itself gives (A-08). Eq. 3 has the units of a gradient written as K/s, with the algebra omitted (A-02). The three SEM numbers cannot all hold (A-05), Table 1 masses and dimensions imply 22-26 g/cm³ against about 8.9 g/cm³ for Cu-Nb (D-06), and the Nb content of the measured strips after the "cocoon effect" is not known (A-09). Sound: the process steps are described, and the authors name the cocoon effect themselves, which is the effect that makes the strip composition uncertain.

**Claims affected.** A-01, A-02, A-04, A-05, A-06, A-07, A-08, A-09, E-11.

**What would close it.** Images with counted statistics, a composition map across a strip section, the actual anneal record, and magnetic data on strips with and without the Nb-rich surface layer.

## Topic 2: dc and ac magnetic measurements

**What the paper does.** dc magnetization in a SQUID magnetometer: ZFC and FC M(T) at 15, 35, 65 and 150 Oe (Cu10wt%Nb), M(H) loops at 2 K and 3 K; ac susceptibility in a PPMS (75 Hz, h_exc = 5 Oe, dc field 1-5 Oe, Cu20wt%Nb) (pp. 8-17, 33).

**What standard practice requires.** The ac drive is small against the dc field and against the field scale of interest, and several amplitudes are used; susceptibility is normalized and plateaus are shown; field history, magnet remanence and sample orientation are stated, because a thin strip has a large demagnetization factor; transitions are read with a stated criterion (P-3, P-5, P-8, P-28). The ac susceptibility transition of wire networks is substantially broader than the resistive one and depresses faster in field [C-008], so a field shift of an ac step is not on its own evidence that the step is a grain transition. Two-step diamagnetic responses in which the upper step moves slowly and the lower step quickly with field are reported for cuprate crystals [C-006, C-007].

**Assessment.** Mixed. Sound: ZFC and FC curves for two specimens, a two-step feature in each, and field dependence of the lower step in both samples (B-01, B-02). Gap: no normalization and no plateau down to 2 K (B-06); the ac drive of 5 Oe equals the largest dc field, so the nominal field is not the field the sample sees; the upper ac step shifts 0.33 K for 4 Oe, which the paper's own grain Hc2 does not allow, while the dc onset of the other sample stays put (B-04); orientation, demagnetization correction and SQUID-magnet remanence are not stated (C-01, C-02, C-05); the criteria for TcJ and Tc(H) are not stated (B-03). The Cu20wt%Nb 2 K loop is plotted on three different scales in Figs. 9, 12 and 13, and the Fig. 12 caption and legend name different samples (C-01, C-02).

**Claims affected.** B-01 to B-10, C-01 to C-05.

**What would close it.** ac data at several drive amplitudes on normalized axes, with stated orientation and demagnetization factor, a documented field history and remanence, and one labelled set of loops per sample.

## Topic 3: Transport and the Ic criterion

**What the paper does.** Four-probe R(T) in ac mode at θ = 0, 45 and 90 degrees with fields up to 1 T, "without strict control" of the excitation amplitude and frequency (Fig. 14 caption); I-V curves at 2 K and 4 K with a 1e-7 V criterion for Ic (Figs. 16-18); strip 0.40 x 0.20 x 0.01 cm (pp. 19-25, 30-32).

**What standard practice requires.** A stated voltage criterion and lead spacing, an excitation stated for R(T), a treatment of baseline offsets, Ic(H) shown as data points with uncertainty, and a current density that follows from the stated cross-section (P-8, P-9, P-26, P-16). A criterion a few times above the baseline wander is fragile in the tails.

**Assessment.** Mixed. Sound: the criterion is stated and drawn on the curves, raw I-V curves are shown, and the geometry is given (D-02). Gap: in Fig. 18 the baseline wanders by about a quarter of the criterion; Figs. 17 and 18 show incompatible Ic for the same sample, temperature and fields (D-07); the left and right panels of Fig. 18 appear to be the same data on different scales; Jc values do not follow from the stated geometry (D-06); the excitation of R(T) is not controlled (D-01); the Ic(H) figure itself is absent (E-01, E-02); and only a single-step transition is shown in R(T) (B-09).

**Claims affected.** B-09, D-01, D-02, D-06, D-07, E-01, E-02, E-04, E-05.

**What would close it.** Ic(H) as data points from one stated data set, with baseline handling, a second criterion for robustness, both field polarities, and the R(T) excitation settings.

## Topic 4: Field calibration

**What the paper does.** A micro-Hall sensor with ten transverse bridges was used twice to measure the residual field of the PPMS magnet (0.19 and 0.23 Oe, mean 0.21 Oe), which is subtracted; the calibration data are "elsewhere or at the supplementary material" (p. 20; abstract; Conclusion).

**What standard practice requires.** The residual field of every magnet used is measured, with its uncertainty, in the geometry of the sample, and the field history is stated (P-5, P-28).

**Assessment.** Partial. Sound: the PPMS offset was measured twice and subtracted, which is appropriate for a 24 Oe feature. Gap: the SQUID magnet behind the low-field loops (Hc1J = 3.61 Oe, 99.93 Oe) and M(T) is not mentioned; no calibration over the field range, no uncertainty and no sensor position is given; no supplementary material was supplied (D-08, C-05). A 0.2 Oe error is small against 24 Oe and large against 3.6 Oe.

**Claims affected.** B-02, C-02, C-05, D-08.

**What would close it.** Hall readings against set field for both magnets, with an uncertainty and the sensor-sample distance.

## Topic 5: Derived estimates (cooling rate, ξ, λ, κ, resistivity, E_J)

**What the paper does.** Analytical estimates in Eqs. 3-26 and 30-37: the cooling rate, an energy to break pairs in a coherence volume, BCS-type ξ from Tc, ξ from Hc2 and Hc2J, a London depth taken as the mean of a free-electron estimate and a table value, κ, a Maxwell effective resistivity, and E_J = k_B T_cJ.

**What standard practice requires.** Estimates state their inputs and carry units; they are compared with what was measured; values for the element are quoted with a source and the sample is compared with them (P-16, P-29, P-30, P-14). Nb samples have Tc of 9.12-9.34 K (uncertainties 0.01-0.04 K), Hc2(0) about 0.42-0.44 T and a first-penetration field about 0.19 T in an opened source [C-003]. Low-temperature phonon-limited resistivity of a three-dimensional metal follows the Bloch-Grüneisen T⁵ law [C-005].

**Assessment.** Gap, with sound parts. The arithmetic of λ and of the k_B T values reproduces (C-09, E-07). Several others do not: ξ of 122 nm against 169 nm from the stated inputs (C-06), a 21 nm difference called 21 Å (C-07), Eqs. 13-14 blank and a recomputed ξ(2 K) of 13-17 nm against 18.75 nm (C-08), 2.0 eV against 1.0 eV for the pair-breaking energy (C-11), a resistivity of 1e-24 Ω cm that is an assumed input shown as a finding (D-03), a linearised Maxwell formula at 20% filling (D-04), a "cubic" low-temperature law where T⁵ is expected (D-05), and the use of the ac Tc(H) values for the TcJ in E_J (E-07). The measured normal-state R gives about 7.8e-7 Ω cm, some 900 times the Maxwell estimate, and is not compared.

**Claims affected.** A-02, C-06 to C-11, D-03 to D-05, E-07, F-01.

**What would close it.** One table of inputs, formulas and outputs with units, the pure-Nb values with sources, and a comparison of the Maxwell estimate with the measured normal-state resistivity.

## Topic 6: Model comparison and the oscillation claim

**What the paper does.** Eqs. 38-56 take the effective-medium model of Ref. [23], valid for H < H1 with exponent 1/2 (Eq. 45); Eq. 55 uses exponent 2 for the curve compared with the data; ζ = 0.065 per Oe, H1 = 15 Oe from an inset not shown, and R/λ_c = 1.5 derived from the fit; the 24 Oe period is read from the curve, and Φ0/24 Oe = 0.86 µm² gives a "spacing" of 1.0475 µm (pp. 26-33). The oscillation, phase-diagram and fit figures are cited as "Ref. [XX]" or "figure 26" and are absent from the PDF.

**What standard practice requires.** A model test uses parameters fixed independently, a stated validity range and a fit quality, and shows data with the model curve; an interference claim shows the period scaling with temperature and with an independent area, and tests competing mechanisms; coupling through a normal metal must survive across the gap on the scale of the thermal length, which for Cu near 7 K is of order 0.04 µm (diffusive, D = 100 cm²/s assumed) to 0.3 µm (clean), by the reviewer's estimate from the formula of the Nb-Cu-Nb result [C-002] (P-27, P-6, P-7, P-11, P-12, P-26).

**Assessment.** Gap. The key figure was not supplied, so the central claim cannot be evaluated (E-02). What is visible conflicts: the stated ζ = 0.065 per Oe gives a period near 97 Oe, while 24 Oe needs ζ near 0.26, which the stated H1 = 15 Oe and R/λ_c = 1.5 do give but only because both are themselves fitted; H1 = 15 Oe conflicts with Hc1J = 99.93 Oe; the curve fitted is not the model equation, so the result is not "without adjustment" (E-10); R/λ_c = 1.5 is circular (E-08); the model is used above H1 (E-03); and the reading as interference is not separated from vortex matching in the grain array, which gives a period of similar size (E-03, E-11). The paper says charging (Coulomb) effects are not relevant for grains much larger than λ, and the Hamiltonian of Eqs. 27-29 is a classical one with fixed amplitude and phase variables, so the "quantum fluctuation properties" of the title have no analysis behind them (E-13).

**Claims affected.** E-01 to E-13.

**What would close it.** The Ic(H) figure with data, parameters taken from independent measurements, and a second sample or temperature showing the predicted scaling of the period.

## Topic 7: Consistency between techniques and between figures

**What the paper does.** Combines M(T), M(H), ac χ, R(T), I-V and SEM on two specimens, one per composition, using different samples and techniques for different claims.

**What standard practice requires.** Quantities obtained by different routes agree in scale and units, or the difference is explained; separate panels show different data (P-15, P-17, P-18).

**Assessment.** Gap, and the largest single group of findings. The weak-link line of Figs. 7-8 disagrees with TcJ(H) of Figs. 1-2 for the same sample (C-04); Figs. 17 and 18 disagree for the same sample, temperature and field (D-07); one loop appears on three scales (C-01, C-02); 8.2 K is a grain Tc in the abstract and T_c-inter in the Conclusion (B-05); Hc1J and Hc2J of the two samples differ by factors of 5-30 without comment (C-02); the SEM statistics contradict each other (A-05). Sound: the normal-state resistance is the same at three field orientations (D-02), and the dc onset of Cu10wt%Nb stays near 7.5-7.8 K from 15 to 150 Oe (B-04).

**Claims affected.** A-05, B-04, B-05, C-01, C-02, C-04, D-07, E-06.

**What would close it.** A single table of every quantity with its value, unit, sample, temperature and figure of origin.

## Topic 8: Statistics, replication and uncertainty

**What the paper does.** One specimen per composition; no repeated runs; no uncertainty on Tc, TcJ, the Hc values, Ic, ξ, λ, κ or the period; values quoted to 0.01 Oe from points tens of Oe apart; only the literature Tc carries a ±, and that one is not supported (F-01); only two of the five compositions are described, and the choice is not explained.

**What standard practice requires.** Replicates or a second specimen for a headline effect, an uncertainty on each extracted quantity and its propagation, and disclosure of selection (P-3, P-4, P-19, P-20, P-21).

**Assessment.** Gap. Every result rests on one or two specimens and none carries an uncertainty, so words such as "exactly Hc2J", "excellent agreement" and "unprecedented" cannot be judged as effect sizes.

**Claims affected.** A-01, B-09, C-01, C-02, E-04, E-11, E-12, F-01.

**What would close it.** Uncertainties from the reading procedure or from repeats, and a second specimen per composition for the double transition and the Ic(H) oscillation.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement and no repository. The "Supplementary material" section holds a note in Portuguese from one author to a co-author about whether to place EDS and EDX curves in supplementary information; no supplementary material was supplied. "Ref. [XX]" appears eleven times for figures with no entry; six captions say the SEM images are in Ref. [18], a fuel-cell paper by its record, while the text says Ref. [16]; figures 19, 20, 21, 25 and 26 are cited and are not in the PDF; Eqs. 13, 14 and 44 are blank; [22] is listed and never cited; the DOI of [16] is incomplete.

**What standard practice requires.** The data behind each headline figure, the analysis code or a description sufficient to repeat the fit, and complete figure and reference lists (P-1, P-2, P-13).

**Assessment.** Gap. The headline evidence for the oscillation claim is not in the PDF, which is the main limit on this review (see the synthesis). The review treats the paper as submitted and does not speculate about why the material is absent.

**Claims affected.** A-04, A-05, E-01 to E-06, E-09, E-11.

**What would close it.** A complete version with all figures, the raw I-V and M files, the EDS/EDX data, and the fit parameters or script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and form | departs | Topic 9; claims A-04, E-01 |
| P-2 | Analysis code or repeatable description | departs | Topics 2, 6; claims B-03, E-09, E-10 |
| P-3 | Uncertainty on each quantity | departs | Topic 8; claims C-01, C-02, F-01 |
| P-4 | Uncertainty carried to derived values | departs | Topics 5, 8; claims C-06, E-11 |
| P-5 | Instrument calibration described | departs | Topic 4; claims D-08, C-05 |
| P-6 | Comparison where effect should vanish | departs | Topic 6; claims E-03, C-03 |
| P-7 | Alternatives tested, not argued | departs | Topics 1, 6; claims B-10, E-03, A-09 |
| P-8 | Processing steps described | departs | Topics 2, 3; claims B-03, C-01, D-07 |
| P-9 | Raw data beside processed | not enough detail to tell | Topic 3; claims E-02, D-07 |
| P-10 | Features survive processing choices | departs | Topic 6; claims E-09, E-10 |
| P-11 | Novelty claims need strong evidence | departs | Topic 6; claims E-02, E-12 |
| P-12 | Independent measurement types per claim | departs | Topic 3; claims B-09, E-06 |
| P-13 | Conclusions match body results | departs | Topic 9; claims E-13, A-06, B-09 |
| P-14 | Values against established limits | departs | Topic 5; claims C-01, F-01 |
| P-15 | Same value and units everywhere | departs | Topic 7; claims A-05, A-08, B-05 |
| P-16 | Derived numbers reproducible | departs | Topic 5; claims A-02, C-06, C-08, D-03, D-06 |
| P-17 | Figures match text, labelled | departs | Topic 7; claims C-01, C-04, D-07 |
| P-18 | Separate panels show different data | departs | Topic 7; claims C-01, D-07 |
| P-19 | Number of independent samples | departs | Topic 8; claims A-01, B-09 |
| P-20 | Effect sizes with uncertainties | departs | Topic 8; claims E-02, E-04, C-01 |
| P-21 | Analysis choices fixed or disclosed | departs | Topic 8; claims A-01, E-04 |
| P-22 | Spread as expected, curves marked | not enough detail to tell | Topic 3; claims D-07, E-09 |
| P-23 | Two steps behave as grain and link | departs | Topic 2; claims B-04, B-10 |
| P-24 | Tc depression attributed with data | departs | Topic 1; claims A-07, F-01 |
| P-25 | Microstructure supports coupling through Cu | departs | Topics 1, 6; claims A-06, A-09, B-10 |
| P-26 | Ic(H) as data with criterion | departs | Topic 3; claims E-01, E-02, D-07 |
| P-27 | Fit parameters set independently | departs | Topic 6; claims E-06, E-08, E-10 |
| P-28 | Field at sample known, drive small | departs | Topics 2, 4; claims B-04, C-05, D-08 |
| P-29 | ξ, λ, κ mutually consistent | departs | Topic 5; claims C-06 to C-10 |
| P-30 | Resistivity from measured R, geometry | departs | Topic 5; claims D-03, D-04, D-05 |
| P-31 | Grain statistics consistent and documented | departs | Topic 1; claims A-05, E-11 |

## Effect on verdicts

No verdict changed.
