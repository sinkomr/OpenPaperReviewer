# Phase 5: Methods deep-dive

Eight topics are assessed. The checklist is the one written in Phase 1 (P-1 to P-21 from the seven core cards, P-22 to P-28 ad hoc; no technique cards were installed in this run). Sources are the citations table (citations.json).

## Topic 1: Sample preparation and microstructure characterization

**What the paper does.** Cu (about 99.999 %) and Nb are arc-melted and RF-levitation-melted, dropped into a cooled Cu crucible (cooling rate about 2800 K/s from Eqs. 1-3, fall time 0.3-0.5 s) and annealed at 1100 C (Sec. II.I pp. 3-6; the Conclusion says 48 h, the methods 1-2 h). Microstructure comes from SEM and is described by d_m = 1.20 um, D_m '> 2.2 um', 1.785 grain/um2; the images and the EDX are in refs. [16]/'[18]' and not in the PDF. Two samples (10-01 and 11-02) out of more than 50 are shown; Table 1 gives dimensions and masses.

**What standard practice requires.** Cooling rate, composition and Nb distribution determine whether the alloy superconducts through percolating Nb chains or isolated grains (C-004, abstract); a statement of grain size needs the distribution, the number of grains counted and the imaged area, reconciled with the Nb volume fraction (P-15, P-16, P-28). The actual Nb content of each measured piece is needed because the paper itself describes Nb migration to the periphery (A-08, C-002).

**Assessment.** gap. The preparation is described, but: the cooling rate rests on a calculation not shown and a fall time ten times that of ref. [16]; the annealing time and temperature disagree between sections and the temperature is above the Cu melting point given in the same text; Table 1 masses and dimensions imply densities of 22.5 and 26 g/cm3 (A-09); the grain statistics are contradictory (A-03) and not mutually consistent with the stated density (P-28); no image or EDX is shown (Supplementary section is a draft note); the actual Nb content of the measured strips is not stated. The qualitative Nb migration to the surface is documented in ref. [16] (A-08, Supported).

**Claims affected.** A-01, A-02, A-03, A-04, A-05, A-08, A-09, A-10, E-05, E-08

**What would close it.** The SEM images with scale bars, the grain-size histogram with the number of grains and area, EDX or a bulk composition of each measured strip, measured sample mass and volume, one value for annealing time and temperature.

## Topic 2: Magnetometry: M(T), ac susceptibility, M(H)

**What the paper does.** ZFC and FC M(T) at 15-150 Oe (Figs. 1-2), ac susceptibility at 75 Hz with h_exc = 5 Oe and dc fields of 1-5 Oe (Figs. 3-6), and M(H) loops at 2 and 3 K (Figs. 9-13) are used to define Tc(H), TcJ(H) and the four characteristic fields; the temperature-field diagrams are Figs. 7-8. Sec. II.II pp. 7-17.

**What standard practice requires.** A two-step transition is the established signature of a granular superconductor (C-005, C-006, abstracts); the ac excitation amplitude should be small against the dc field and the field of interest; M must be normalized to sample volume or mass and corrected for demagnetization when characteristic fields are read from it (P-5, P-8, P-14).

**Assessment.** gap, with a sound core. The two-step transition is clearly displayed in Figs. 1-6 (B-01, Supported). The gaps: the excitation field (5 Oe) is larger than or equal to the dc fields (1-5 Oe) and larger than the Hc1J of 3.6 Oe at 3 K, so the labelled Tc(H) and TcJ(H) are not at a defined field; axes are in emu or arbitrary units; no demagnetization correction for a plate-like strip; characteristic fields are quoted to five digits with no criterion (B-06); the H-T diagrams (Figs. 7-8) disagree with the transitions in Figs. 1-2 (B-08); and the field axis of Fig. 9 is labelled with 'H [kOe]' and ticks 0 and 300.

**Claims affected.** B-01, B-02, B-03, B-04, B-06, B-07, B-08, D-02, D-03

**What would close it.** A table of how each Tc, TcJ and field value is read from the curves with a criterion and an uncertainty; ac data with an excitation much smaller than the dc field; moment normalized to volume with a demagnetization correction.

## Topic 3: Transport: R(T,H,theta), I-V curves and Ic extraction

**What the paper does.** ac R(T) at fields to 90 kOe and angles 0, 45, 90 degrees (Figs. 14-15; Tc onset 8.2 K; normal-state R about 1.56e-4 ohm); dc I-V curves at 2 K (Fig. 16, 40 fields 5-200 Oe) and at 4 K (Figs. 17-18) with a criterion V = 1e-7 V for Ic (Sec. II.III pp. 19-24). Jc is quoted as 78 to 406 A/cm2 from a cross-section of 0.002 cm2.

**What standard practice requires.** Ic is usually defined by a threshold electric field, which needs a voltage-tap spacing, a criterion well above the noise, and a statement of contact geometry (C-003, full text); a transport claim about a two-step transition needs R(T) at several currents (B-02), and heating and self-field must be shown small at currents of 0.1-0.8 A (P-22 to P-24).

**Assessment.** gap. The curves are of good visual quality, but the criterion is a bare voltage 1e-7 V against a noise of about 3e-8 V (Fig. 18), no tap spacing or contact geometry is given, Figs. 17 and 18 (both 4 K, Cu20wt%Nb) disagree on Ic by a factor of about four (40 and 160 mA), and Fig. 16 reaches only 0.19 A where Jc = 406 A/cm2 requires 0.81 A (C-06). R(T) shows a single onset, and no measurement at different currents is given (B-02). Resistivity values of 1e-24 ohm cm are taken from the literature (C-02) and an Eq. 20 evaluation is off by a factor of ten (C-03). No transport anisotropy was seen (C-01, Supported).

**Claims affected.** B-02, B-03, C-01, C-02, C-03, C-04, C-05, C-06, E-01

**What would close it.** Voltage-tap spacing, Ic defined as an electric field, I-V of the same contacts at repeated field cycles, and R(T) at several currents.

## Topic 4: Field calibration: Hall sensor and residual field

**What the paper does.** A micro-Hall sensor (5.0 x 0.2 x 0.01 mm3, ten transverse voltage pairs) is mounted on the puck with the sample; two calibrations of the magnet gave a residual field of 0.19 and 0.23 Oe, and the average 0.21 Oe is subtracted (Sec. II.III pp. 19-20, 24). The calibration data are said to be 'elsewhere or at the supplementary material'.

**What standard practice requires.** A claim about a feature of 24 Oe in field needs a field axis known to a small fraction of that period at each field point, including history-dependent remanence of the superconducting magnet, which is typically of order tens of Oe after high-field excursions (recalled from magnet practice, not verified; P-23, P-25).

**Assessment.** gap. A residual field of 0.2 Oe at one setting is a modest correction; the claim that the field is known 'obtain the best accuracy' for the oscillation measurements is not supported by data on sensor sensitivity, offset, linearity, the field at the sample position against the sensor's, or the magnet history before each sweep. No measured number beyond the residual field is given for the sensor (C-07).

**Claims affected.** C-07, E-01, E-02

**What would close it.** The Hall calibration curves (sensor voltage against field, the 0.19 and 0.23 Oe runs, the history of each), and the sweep protocol of the Ic(H) measurement.

## Topic 5: Data processing and model fitting

**What the paper does.** Characteristic fields are read from M(H) loops; Tc and TcJ from M(T) and chi'(T) features; Ic from a voltage criterion; the Ic(H) data are fitted with Eq. 55, a variant of the effective-medium model [23] (Eqs. 38-56), with parameters R/lambda = 1.5 (assumed), H1 = 15 Oe 'value measured in the curve' and an exponent changed from 1/2 to 2; the period is converted to a contact diameter with Eqs. 57-62 (Sec. III pp. 25-33).

**What standard practice requires.** Fit parameters should be fixed by data independent of the one fitted, the plotted function should be the model's, and uncertainties should be carried through (P-4, P-8, P-10, P-20, P-27).

**Assessment.** gap. The model function in the comparison is not the model (exponent), parameters are chosen to place the period (E-02, E-06), no goodness of fit or residual is given, and the fitted Ic(H) figure is missing from the PDF (E-01, E-07). The derived lengths (xi, lambda, kappa) cannot be reproduced from the equations as printed (D-01 to D-06), and in the mean-contact-diameter step a loop area is compared with a spacing (E-08).

**Claims affected.** B-04, B-05, B-06, D-01, D-02, D-03, D-04, D-06, E-02, E-04, E-06, E-07, E-08, E-09

**What would close it.** The fit with fixed parameters and the exponent of the model, residuals, and a fit against an alternative with no oscillation (for example a smooth Fraunhofer-type decay).

## Topic 6: Statistics and uncertainty

**What the paper does.** Two samples out of more than 50 are shown; no uncertainty is given on Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, Ic, Jc or the period; values are quoted to four or five digits (for example 199.25 Oe, 400.03 Oe, 1.0475 um); Tc(Nb bulk) carries a printed uncertainty of 2.02 K that has no source (A-07).

**What standard practice requires.** Every reported quantity needs an uncertainty, its origin, and its propagation into derived values (P-3, P-4); the number of independent samples and repeat measurements should be stated (P-19).

**Assessment.** gap. The number of digits is not matched by anything in the measurement; no replicate, up/down sweep or second sample is shown for any quantity, so the 24 Oe period, the TcJ values and the characteristic fields each rest on one curve of one sample.

**Claims affected.** B-04, B-06, C-06, D-01 to D-07, E-01, E-08

**What would close it.** Uncertainties from fit and from repeat runs on more than one sample, and the number of samples measured for each figure.

## Topic 7: Consistency across techniques and across the paper

**What the paper does.** The paper brings together magnetic, transport and microstructure numbers: Tc and TcJ, Hc1J and Hc2J, the period of 24 Oe, the grain spacing and density, and the sample mass and dimensions.

**What standard practice requires.** Quantities obtained by different techniques should agree in scale and units, and the same quantity should have the same value wherever it appears (P-15, P-16, P-17).

**Assessment.** gap. Several disagreements are present: TcJ (text 7.31-7.64 K, Figs. 1-2 labels 6.5-7.0 K; B-04); Hc1J at 2 K (99.93 Oe) against 3 K (3.61 Oe) (B-06); H-T diagrams against Figs. 1-2 (B-08); grain size (A-03); annealing time (A-10); Table 1 densities (A-09); and the Ic of Figs. 17 and 18. By contrast, the kB T arithmetic of Eqs. 32-37 and the Phi0/24 Oe arithmetic of Eqs. 57-62 reproduce (Phase 7).

**Claims affected.** A-03, A-09, A-10, B-04, B-06, B-08, C-06, E-08

**What would close it.** A single table of all characteristic values with the figure, sample and criterion each comes from.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No statement on data or code is given. The 'Supplementary material' section is a draft note between co-authors in Portuguese; the Ic(H) figure, the SEM statistics, the EDX curves and the magnet calibration are referred to ('Ref. [XX]' 11 times, 'figure 26', 'figure 19') and are not in the PDF; arXiv lists no ancillary files.

**What standard practice requires.** The data behind a headline result, and the figure on which it rests, should be available to the reader (P-1, P-9, P-17).

**Assessment.** gap, and the most consequential one: the central evidence for the headline claim (E-01) is missing from the document supplied, so it is Cannot Evaluate and the dependent claims are blocked.

**Claims affected.** E-01, E-02, E-03, E-04, E-07, F-03, A-03

**What would close it.** The missing Ic(H) figure, raw I-V sets, the SEM and EDX material, and the calibration data, posted with the paper.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | claims B-06, E-02; Topics 2, 5 |
| P-3 | Uncertainty on reported quantities | departs | claims B-03, B-06; Topic 6 |
| P-4 | Uncertainty propagated to derived values | departs | claims D-01 to D-04, E-08, E-09; Topic 5 |
| P-5 | Instrument calibration described | departs | claim C-07; Topics 2, 4 |
| P-6 | Control where effect should be absent | departs | claims E-02, E-05; Topic 5 |
| P-7 | Alternatives tested, not only argued | departs | claims E-02, E-03, E-05 |
| P-8 | Steps from raw data to results described | departs | claims B-06, E-01; Topics 2, 3, 5 |
| P-9 | Raw next to processed headline data | departs | claims E-01, E-07, F-03; Topic 8 |
| P-10 | Features survive criterion and fit changes | departs | claims E-01, E-06; Topic 5 |
| P-11 | Tier-3 evidence excludes ordinary causes | departs | claims E-02, E-05, F-02 |
| P-12 | More than one independent measurement | departs | claims B-02, E-04, E-05 |
| P-13 | Conclusions match stated results | departs | claims F-01, F-03, E-04 |
| P-14 | Values beyond established limits | departs | claims D-02, D-04, D-05; Hc1 and Hc2 against Nb values (recomputed in Phase 7) |
| P-15 | Same value wherever it appears | departs | claims A-03, A-10, B-04, B-06; Topic 7 |
| P-16 | Derived numbers recomputable | departs | claims A-09, C-03, C-04, D-01, D-02; Phase 7 table |
| P-17 | Figures show what text says | departs | claims B-08, E-01; Topic 7 |
| P-18 | Separate figures show different data | not enough detail to tell | Figs. 17 and 18 are the same sample at 4 K with different Ic (about 40 and 160 mA); whether they are separate runs is not stated; Topic 3 |
| P-19 | Number of independent samples stated | departs | Topic 6 |
| P-20 | Analysis choices fixed or disclosed | departs | claim E-06; Topic 5 |
| P-21 | Scatter consistent with stated measurement | departs | claims E-01, C-06; Topic 3 |
| P-22 | Ic by electric-field criterion above noise | departs | claim C-06; Topic 3 [C-003] |
| P-23 | Field-sweep protocol and history stated | departs | claim E-01; Topic 4 |
| P-24 | Self-field and Joule heating shown small | departs | claim E-01; Topic 3 |
| P-25 | Hall calibration documented to 24 Oe scale | departs | claim C-07; Topic 4 |
| P-26 | Two-step transition behaves as weak links need | departs | claims B-02, B-03 [C-005, C-006]; Topic 2 |
| P-27 | Fit parameters fixed independently | departs | claims E-02, E-04, E-06; Topic 5 |
| P-28 | Grain size, spacing and density consistent | departs | claim A-03; Topic 1 |

Note: the large number of "departs" answers reflects what the paper does and does not report; it does not by itself set a verdict (Phase 3 judges each claim on what that claim needs, and optional items are noted as such there).

## Effect on verdicts

No verdict changed.
