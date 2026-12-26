# Phase 5: Methods deep-dive

Eight topics, chosen from the techniques the paper uses and from the cross-cutting issues that touch every claim. Standards are cited by citation id; the sources behind them were read at abstract level (see the citations table).

## Topic 1: Sample synthesis and microstructural characterization

**What the paper does.** Cu-x wt% Nb alloys (x = 3, 5, 10, 15, 20) are made by arc melting, RF levitation melting, a drop into a cooled Cu crucible and an anneal near the Cu melting point (Sec. II.I, Sec. IV). The text says that more than 50 samples were prepared and that only two (Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02, Table 1) are discussed. SEM images, grain size, spacing and density are all taken from Ref. [16] and are not in the PDF; composition mapping by EDS and EDX is promised "elsewhere".

**What standard practice requires.** Grain statistics with the number of grains counted, the imaging conditions and uncertainties, and values that are compatible with each other (P-32; the authors' own full report, C-019, gives the same numbers). A reproducibility statement rests on several independent samples with their spread (P-20; C-021). Derived numbers such as density and volume should recompute from their inputs (P-17), and dimensions and masses should agree with the known densities (C-004, C-005).

**Assessment.** Gap, with credit. The route is described step by step with temperatures and ramp rates, and the paper says plainly that the process is hard to control (the "cocoon effect") and that only two of many samples are shown. The gaps: the anneal is one to two hours in Sec. II.I and 48 hours in Sec. IV (A-05); three values are given for the mean grain diameter (A-03) and the density, diameter and spacing cannot describe one section (A-04); the masses and dimensions of Table 1 imply densities of 22.5 and 26.3 g/cm³ (A-07); the cooling-rate derivation is omitted (A-08); and no replicate is shown (A-01).

**Claims affected.** A-01, A-02, A-03, A-04, A-05, A-06, A-07, A-08, E-09, G-08, G-09.

**What would close it.** The SEM images and the size histogram with the counting rule and one stated definition of the mean; one anneal time and temperature; corrected masses and dimensions; Tc, TcJ and Ic on at least three independently made samples of one composition; EDS maps of the Cu content of the grains and the Nb content of the matrix.

## Topic 2: dc magnetization and ac susceptibility

**What the paper does.** dc magnetization in a SQUID magnetometer: M(T) at 15, 35, 65 and 150 Oe (Figs. 1-2), and M(H) loops at 2 K and 3 K (Figs. 9-13). ac susceptibility at 75 Hz with a 5 Oe excitation and dc fields of 1 to 5 Oe (Figs. 3-6). Transition temperatures and characteristic fields are read from these curves by arrows and markers; a phase diagram is built in Figs. 7-8.

**What standard practice requires.** A stated criterion for each transition temperature and each characteristic field, with uncertainties (P-3, P-29; C-022); a demagnetisation correction and the field orientation for a strip (P-29); chi' with units and normalisation, and its dependence on excitation amplitude read with a critical-state model (P-30; C-008, C-027); a compact comparison with pure Nb (P-15; C-001, C-002).

**Assessment.** Sound for the observation, gap for what is read from it. Two field-dependent steps appear in the dc data and in the ac data of a second sample, and the raw curves are shown, which is how B-01 earns its verdict. The gaps: no criterion is stated for 8.2 K or for the characteristic fields, values are quoted to 0.01 Oe from data spaced by about 50 to 100 Oe (B-04, B-05), the Hc2 of 15 kOe has no definition (B-06), chi' has no units, normalisation or common axes and does not fall monotonically with the dc field as plotted (B-08), and the H-T diagram of Fig. 7 lies 1.4 to 2.4 K below the transitions of Figs. 1-2 that it is said to come from (B-07). The assignment of the lower step to Josephson coupling through Cu is an analogy to cuprate work (C-006, C-007), not a test (B-03).

**Claims affected.** B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-08, C-01, F-04.

**What would close it.** The criteria and uncertainties for each Tc and Hc; raw M(H) at fine field steps in both sweep directions with a stated orientation and demagnetisation correction; chi' on common, normalised axes with amplitude dependence; a table of the points of Figs. 7-8 with their source curves; a second sample of different grain spacing for the double transition.

## Topic 3: Magnetotransport and critical current

**What the paper does.** Four-terminal resistance R(T) at fields from 0 to 1 T and three angles (Figs. 14-15), and I-V curves at 2 K and 4 K at fields from 0 to 200 Oe, with the critical current taken at a voltage of 10^-7 V (Figs. 16-18, Sec. II.III). The abstract and conclusions add magnetoresistance up to 90 kOe, a double transition in transport, and Ic(H) with a central maximum, a long tail and oscillations.

**What standard practice requires.** A critical current defined by an electric-field criterion with the voltage-tap spacing (P-24; C-018); heating, contact resistance, ramp rate and self-field excluded (P-25, unverified judgement); one labelled I-V set per condition, so that two figures of the same sample and temperature agree (P-19; C-025 for checking whether panels show different data); Ic(H) as a curve with its scatter (P-10); a transport double transition shown by R(T) at several fields and currents (P-13).

**Assessment.** Gap, with credit. The voltage criterion is stated, the raw I-V families are shown for many fields, the noise of the R(T) zoom is left visible, and the angular series is a reasonable test of anisotropy. The gaps: the tap spacing is not given (D-05); Fig. 17 and Fig. 18 are both labelled for the same sample at 4 K and differ by a factor of about 4 in Ic (D-05); the Jc values do not follow from the figures and the geometry (D-06); the 8.2 K marker of Fig. 14 sits on a drop of 0.1 to 0.3 percent at noise level (B-02); no R(T) at different currents is shown, so the transport double transition that "depends on the applied field and current" has no figure (D-01); fields above 1 T are not shown despite "up to 90 kOe" (D-08); the key Ic(H) figure is absent (E-02).

**Claims affected.** B-02, D-01, D-02, D-03, D-04, D-05, D-06, D-08, E-01, E-02.

**What would close it.** R(T) between 4 and 9 K at several fields and currents with onset and zero-resistance points marked; Ic versus H derived from the I-V sets with the electric-field criterion, the tap spacing and error bars; a single table of Ic and Jc with sample, temperature, field and geometry; a stated upper bound on the resistivity from the voltage resolution.

## Topic 4: Calibration of the applied field

**What the paper does.** A micro-Hall sensor with ten voltage bridges is used to measure the residual field of the magnet at nominal zero; two determinations (0.19 and 0.23 Oe) are averaged to 0.21 Oe and subtracted from the field axis (Sec. II.III). The calibration data are said to be "elsewhere or at the supplementary material".

**What standard practice requires.** Sensor sensitivity, linearity and temperature dependence; the remanence of the magnet at the field values used and its history; a check of nominal against real field at the field steps used (P-5, P-33; unverified judgement of standard practice). For features with a period of 24 Oe, a field error of 0.2 Oe is small; the issue is whether the field step and history are known and shown (P-26).

**Assessment.** Gap, with credit. The offset is measured, reported with its two values and corrected. Nothing shows the response of the sensor or the field values at the 5 Oe steps of the I-V families, and no calibration data were supplied (D-07).

**Claims affected.** D-07, E-02, E-03.

**What would close it.** The sensor reading against nominal field for up and down sweeps from 0 to 200 Oe, with the field step actually applied in each I-V family.

## Topic 5: Modelling, parameter choices and the interference interpretation

**What the paper does.** An effective-medium (pseudo-phase) description of a random three-dimensional Josephson array, taken from [23], gives an Ic(H) formula (Eqs. 38-56). The parameters are H1 = 15 Oe, taken from an M(H) curve at 4 K that is not shown, R/lambda = 1.5 assumed, and the exponent 1/2 replaced by 2, after which the oscillations appear "in greater amplitude". A period of about 24 Oe is then converted into the diameter of an area threaded by one flux quantum, 1.0475 μm, and compared with the SEM spacing of 1.20 μm (Eqs. 57-62).

**What standard practice requires.** An interference claim shows the period against an independently known area, several periods, reproducibility and, ideally, a change of period with geometry (P-26, P-27; C-015, C-016 for periodic networks, where the cell area is fixed). The model used should predict what is claimed from it (P-28): the cited abstracts report "the critical current peak at H=0" for a random three-dimensional assembly (C-013), not periodic oscillations. Analysis choices should be fixed before the comparison or disclosed (P-7, P-22; C-021, C-023).

**Assessment.** Gap. The printed formula is zero at H = 0, where the central maximum is; the period follows only from the choice H1 = 15 Oe (the same sample gives Hc1J = 99.93 Oe, which would give about 155 Oe); the exponent was changed to enlarge the oscillations, which contradicts "without any change or mathematical adjustment"; any period from about 5 to 37 Oe could be matched to the SEM numbers by a choice of loop geometry; the Ic(H) figure and the fit are absent from the PDF. The arithmetic of the flux-area step is sound apart from an exponent in Eq. 61 (E-08).

**Claims affected.** E-02, E-03, E-04, E-05, E-06, E-07, E-08, E-09, F-01, F-02, F-03, C-06, G-07.

**What would close it.** The Ic(H) data at steps of 1 to 2 Oe on two samples of different grain spacing and at several temperatures; the plotted formula with fixed and fitted parameters listed and uncertainties given; a coherence-sensitive measurement above Hc1J; and an estimate of the charging energy if quantum fluctuations are to be claimed.

## Topic 6: Derived quantities and consistency between techniques

**What the paper does.** From the measured fields and temperatures the paper derives energies (Eq. 5, E_J = k_B T), coherence lengths (Eqs. 6-14), penetration depth and kappa (Eqs. 15-18, Table 2), a resistivity bound and a Maxwell estimate (Eqs. 19-26), and Jc. It compares several with "pure Nb" values from books.

**What standard practice requires.** Derived values that recompute from the printed inputs, with uncertainties propagated (P-4, P-17; C-022); one value for a quantity wherever it appears, in one unit (P-16); comparison with measured literature values for the same material (P-15; C-001). Routine recomputation of reported numbers is worthwhile: inconsistencies are common in published results (C-024).

**Assessment.** Gap, with credit. The arithmetic of E_J = k_B T, of kappa from the printed lengths and of the flux-area step reproduces, and the paper gives its inputs, which makes the checks possible. Many others do not recompute: Eq. 5 gives 2.0 eV not 1.0 eV; xi x Tc gives 1694 Å, not 1220 Å, at 8.2 K, and the Hc2-based xi(2 K) is 148 Å or 129 Å, not 187.5 Å (C-02, C-03); the factor of ten in Eq. 20 and the Jc values (D-03, D-06); the density difference of Nb and Cu has the wrong sign (A-06). Transition temperatures differ between techniques by more than the stated criteria can explain: the upper transition is 8.2 K from a noise-level marker in R(T) and 7.3 to 7.6 K from chi'(T); the lower one is 7.0 and 6.5 K from M(T) at 15 and 150 Oe but 4.6 to 5.6 K in the phase diagram of Figs. 7-8 (B-02, B-07, C-06).

**Claims affected.** A-04, A-06, A-07, B-02, B-07, C-01, C-02, C-03, C-04, C-05, C-06, D-03, D-04, D-06, G-02.

**What would close it.** A table of every derived quantity with inputs, formula, units, uncertainty and the literature value it is compared with; one Tc per technique with its criterion.

## Topic 7: Uncertainty, replication and statistics

**What the paper does.** No uncertainty is given for any measured temperature, field, current or derived quantity (the 2.02 K in "9.25 +- 2.02 K" belongs to a literature value, G-02). Two samples, one per composition, are shown; no repeat run or independent sample is reported. Agreement is described as "satisfactory" and "excellent" without a statistic.

**What standard practice requires.** An uncertainty for each reported quantity and how it was obtained (P-3, P-4; C-022); the number of independent samples and the unit of replication (P-20; C-021); effect sizes with uncertainties, and analysis choices disclosed (P-21, P-22; C-023); scatter consistent with the measurement (P-23).

**Assessment.** Gap. The noise in the I-V data (about 20 percent of the criterion at 10^-7 V in Fig. 18) is of the size of the effects discussed, and a 12.7 percent difference between 1.0475 and 1.20 μm is called "excellent agreement" (E-09). With one sample per composition, differences between compositions and between figures (D-05) cannot be attributed.

**Claims affected.** A-01, A-03, B-02, B-04, D-02, D-05, E-02, E-09.

**What would close it.** Repeat runs and independent samples; error bars on Tc, Hc values and Ic(H); a stated tolerance for "agreement".

## Topic 8: Availability of data, figures and supplementary material

**What the paper does.** There is no data or code statement. The section headed "Supplementary material" contains only a short note in Portuguese about whether to add EDS and EDX curves, and no data; the EDS and EDX curves, the statistical analysis of the sample and the Hall-sensor calibration data are all said to be "elsewhere". Eleven references to "Ref. [XX]" stand where the Cu20wt%Nb phase diagram, the Ic(H) oscillation curve, its fit and an M(H) inset should be; six captions say "Shown in Ref. [18]" for images that Sec. II.I places in Ref. [16]; text refers to "figure 19", "graph 25" and "equation 46?".

**What standard practice requires.** The data behind the main results available, with a statement of where (P-1; C-020); a description of the analysis that allows it to be repeated (P-2; C-021); each figure present, labelled and matching its caption (P-18).

**Assessment.** Gap. The figures on which the headline claims rest (oscillations, fit, phase diagram of Cu20wt%Nb, SEM images) are not in the PDF, so those claims cannot be checked from the paper. The review treats each of these only as missing evidence.

**Claims affected.** E-01, E-02, E-03, E-05, E-09, A-02, A-03, G-09, D-07.

**What would close it.** The missing figures and their data, the supplementary material that the text relies on, and a data-availability statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind results available | departs | E-02, D-07; Topic 8 |
| P-2 | Analysis described to repeat | departs | B-04, E-05; Topics 2, 5 |
| P-3 | Uncertainty on each quantity | departs | A-03, B-02, B-04; Topic 7 |
| P-4 | Uncertainty carried to derived values | departs | C-02, C-03, E-09; Topic 6 |
| P-5 | Instrument calibration described | departs | D-07; Topic 4 |
| P-6 | Control where effect is absent | departs | B-03, E-03; Topics 2, 5 |
| P-7 | Choices fixed before the data | departs | E-06, E-07; Topic 5 |
| P-8 | Alternatives tested by measurement | departs | B-03, E-03, E-04, F-01; Topic 5 |
| P-9 | Raw-to-result steps described | departs | B-08, D-02; Topics 2, 3 |
| P-10 | Raw data beside processed | departs | E-01, E-02; Topic 3 (raw I-V, R(T) and M(T) are shown; Ic(H) is not) |
| P-11 | Features survive processing choices | not enough detail to tell | E-02, D-05; Topic 3 |
| P-12 | Tier-3 claims stronger evidence | departs | E-03, F-01, F-02; Topic 5 |
| P-13 | Independent kinds of measurement | departs | D-01, E-02; Topic 3 |
| P-14 | Conclusion tied to body result | departs | A-01, D-01, F-02, F-03 |
| P-15 | Values beyond established limits | departs | A-02, B-05, B-06, C-04, D-03; Topic 6 |
| P-16 | Same value and units everywhere | departs | A-03, A-05, B-02, D-08, G-09; Topic 6 |
| P-17 | Derived numbers recomputable | departs | A-04, A-07, C-02, C-03, D-03, D-06; Topic 6 (E_J, kappa and the flux-area step recompute) |
| P-18 | Figures show what text says | departs | B-07, D-05, E-02, G-09; Topic 8 |
| P-19 | Separate figures show different data | complies | D-05 (the Fig. 17 and Fig. 18 conflict is a consistency problem, not a duplicate); Topic 3 |
| P-20 | Independent samples stated | departs | A-01; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | B-04, E-09; Topic 7 |
| P-22 | Exclusion and selection disclosed | departs | D-02, E-07; Topic 7 |
| P-23 | Scatter as expected | not enough detail to tell | E-02, B-04; Topic 7 |
| P-24 | Ic as electric-field criterion | departs | D-05, E-01; Topic 3 |
| P-25 | Heating and self-field excluded | not enough detail to tell | D-05; Topic 3 |
| P-26 | Field step and history for oscillations | not enough detail to tell | E-02; Topics 4, 5 |
| P-27 | Period against independent area | departs | E-09; Topic 5 |
| P-28 | Cited model predicts claimed effect | departs | E-03, E-05, F-01; Topic 5 |
| P-29 | Hc criterion and demagnetisation | departs | B-04, B-05, B-06; Topic 2 |
| P-30 | chi' normalisation and amplitude | departs | B-08; Topic 2 |
| P-31 | Josephson-coupling comparison | departs | B-03; Topic 2 |
| P-32 | Grain statistics with counts | departs | A-02, A-03, A-04; Topic 1 |
| P-33 | Hall sensor sensitivity shown | departs | D-07; Topic 4 |

## Effect on verdicts

No verdict changed.
