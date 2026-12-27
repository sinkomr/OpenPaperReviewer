# Phase 5: Methods deep-dive

Eight topics. Where a paper practice is sound it is said so. Sources used are those of Phase 4 (C-001 to C-008); the standard-practice statements that rest on recall are marked as unverified.

## Topic 1: Sample preparation and microstructure

**What the paper does.** Cu with 10 and 20 wt% Nb is melted (arc or RF furnace, pp. 4-5), cooled fast (about 2800 K/s, A-02) and annealed (1 to 2 h in the methods, 48 h in the Conclusion, A-07). Grain size, spacing and density are taken from SEM statistics of Ref. [16] (p. 6, A-03). No SEM image appears in this paper; the captions on pp. 4-6 say "Shown in Ref. [18]" and cite a fuel-cell paper. No composition measurement of the grains or matrix is shown (B-03).

**What standard practice requires.** Grain statistics come from the sample measured, with the number of grains, the area, the scale and the method; composition by EDX or similar; annealing parameters given once (P-27, P-19). Ref. [16] (C-001) itself gives 85 grains of 1 to 4 um, which is the benchmark here.

**Assessment.** Gap. The three printed numbers (d_m, D_m, rho) cannot all be true together, the inequality on D_m is reversed relative to the source, the Conclusion gives a fourth value (1.0475 um), and the title's "nano" does not match micron-scale grains. The source sample is not stated to be one of the two samples studied. The anneal temperature given in the source (1100 C) is above the stated Cu melting point.

**Claims affected.** A-01 to A-09, E-02, E-09.

**What would close it.** SEM images with scale bars of the two measured samples, grain counts and sizes from those images, and one stated anneal protocol.

## Topic 2: dc and ac magnetization and the extraction of Tc, TcJ and the characteristic fields

**What the paper does.** M(T) at several dc fields and chi'(T), chi''(T) at h_exc = 5 Oe are shown for the two compositions (Figs 1-6); M(H) loops (Figs 9-13) give Hc1, Hc2 and Hc1J, Hc2J. Onsets are read from the curves; no criterion is stated (pp. 8-17).

**What standard practice requires.** A stated onset criterion, field-cooled and zero-field-cooled runs, demagnetisation correction, background subtraction, and an ac amplitude below the intergranular critical field when TcJ is read from chi(T), with the amplitude and frequency dependence shown (P-8, P-24, P-26; the Araujo-Moreira abstract, C-008, treats the intergranular response against ac amplitude). A two-step transition in chi(T) is the usual signature of weakly coupled grains (B-07), and a first step near the intragranular Tc and a second at lower temperature are the expected pattern.

**Assessment.** Sound in part. The two-step magnetization is shown for both compositions and is what the explanation predicts, and the plotted quantities are what the captions say (B-07, B-08). Gaps: the onset definition, the magnetic Tc(H) shifts of 0.33 K for a 1 to 5 Oe change (not compatible with the Hc2 slope, B-01), the use of onset values Tc(H) from the Cu20wt%Nb chi figures as the TcJ of the M x T energies in Eqs. 32-33, where the Cu10wt%Nb figures give 6.5 to 7.01 K (B-06), M scales differing by factors of ten between Figs 9, 12 and 13 for the same sample and temperature, and no amplitude or frequency dependence of the ac response.

**Claims affected.** B-01 to B-08, C-01 to C-06.

**What would close it.** Onset criterion with example, ZFC and FC curves at the same fields on the same sample, ac amplitude and frequency sweeps, and one common axis convention for the M(H) figures.

## Topic 3: Transport and critical current

**What the paper does.** R(T,H,angle) is shown for Cu20wt%Nb (Figs 14-15); I(V) families at 2 and 4 K at low fields (Figs 16-18); the paper reports Jc from them (pp. 23-24, 30).

**What standard practice requires.** Four-terminal contacts and tap spacing stated; a stated electric-field criterion for Ic (typically 1 uV/cm, from standards for wire, not opened here); baseline offsets and self-heating at 0.1 to 0.2 A addressed; resistivity checked against the expected normal-state value (P-25, P-14, P-5).

**Assessment.** Gap. The normal-state R of 1.56e-4 ohm on the stated geometry implies a resistivity about 900 times the paper's own estimate (D-03); Figs 17 and 18 show different Ic and field dependences for the same sample and temperature (D-04, E-01); the quoted Jc is four to five times what the figures give; there are no I(V) data for Cu10wt%Nb; "90 kOe" in the abstract is the instrument limit and the data shown reach 10 kOe in R and about 200 Oe in V(I) (D-06). Sound in part: the zero-field R(T) onset does not depend on angle (D-01).

**Claims affected.** D-01 to D-06, E-01, E-07.

**What would close it.** Contact scheme, tap spacing, the field criterion and offsets, and the I(V) data for both compositions with the cross-section used.

## Topic 4: Applied-field calibration

**What the paper does.** Fields of 1 to 20 Oe are set with a superconducting magnet. A micro-Hall sensor (5.0 x 0.2 x 0.01 mm^3 in the PDF; micrometres in the arXiv listing) sits on the puck, in series with the sample during current sweeps (p. 24). Two residual-field readings (0.19 and 0.23 Oe, mean 0.21 Oe) are quoted and subtracted (p. 20). The calibration data are placed "elsewhere or at the supplementary material" and were not supplied.

**What standard practice requires.** At the 1 to 20 Oe level the residual field of a superconducting magnet (often several Oe or more after high-field excursions; instrument documentation, recalled and unverified) must be measured after the field history used, and the Hall sensor compared with a reference; the zero-field point of every Ic(H) data set depends on it (P-28, P-5).

**Assessment.** Gap, and a large one: every field-dependent result below 20 Oe, and any oscillation of period 24 Oe, depends on it. A sensor and a residual-field value are stated, which is the right idea; the calibration, the sensor current and its response during sample-current sweeps, and the field history of the 0.21 Oe value are not shown. The Tc shift of 0.33 K for 1 to 5 Oe (B-01) also does not fit the field being what the label says.

**Claims affected.** D-05, B-04, E-01, E-02.

**What would close it.** The calibration curve of the sensor, the magnet residual field after the field history used, and the field actually measured during each I(V) sweep with the sensor in series.

## Topic 5: Derived length scales and the resistivity model

**What the paper does.** xi from Hc2 (Ginzburg-Landau), xi_J from Hc2J, lambda from a free-electron value averaged with a table value, kappa from them (pp. 17-19); a Maxwell-type mixing rule for the resistivity of the composite (Eqs. 20-26).

**What standard practice requires.** Inputs, formula, uncertainty and propagation shown; relations applied within their conditions (P-3, P-4, P-16, P-14).

**Assessment.** Sound in part. The arithmetic of kappa = 2.858 from the printed inputs is right (C-05), and E_J = Phi0 I_J / 2 pi is standard (F-02). Gaps: the printed xi(2 K) = 187.5 A is not recovered from the printed inputs (129 to 148 A, C-03); xi_J is 1118 to 1285 A against the printed 1248 (C-04); "21 A" should be 210 A (C-02); the mixing rule used is a first-order form with a weight fraction as volume fraction (D-03); no uncertainties are carried.

**Claims affected.** C-01 to C-06, D-02, D-03.

**What would close it.** Each derived number with its input values, uncertainty and the equation as applied.

## Topic 6: Interference analysis and model fit of Ic(H)

**What the paper does.** Ic(H) is said to oscillate with period 24 Oe; the period is converted to a loop area (a = Phi0/dH = 8.6e-9 cm^2, diameter 1.047 um) and compared with the SEM spacing (pp. 31-33); the model of Ref. [23] with Eq. 55 is fitted, with the exponent changed from 1/2 to 2 and parameters chosen (pp. 26-33).

**What standard practice requires.** The Ic(H) data shown with noise and number of points per period; the loop area derived from the structure independently and compared with the period; scaling with field orientation, temperature and junction size; a fit with fixed independent parameters and a fit statistic (P-23, P-9, P-10, P-20; Rosenblatt abstracts C-002, C-003).

**Assessment.** Gap, and the most serious one. The figure that carries the oscillations is not in the PDF (E-01, E-07). With grains of 2 um or more the loop cross-section is about 3.8 um^2 and the period would be a few Oe, not 24 (E-02); the period also follows from the chosen parameters (zeta from R/lambda = 1.5 and H1 = 15 Oe gives about 23 Oe) (E-02). The central maximum of Ic(H) in granular assemblies was reported earlier (C-003), which contradicts "unprecedented" (E-04). The fit uses a model outside its stated range and with a changed exponent (E-03, E-06, F-01).

**Claims affected.** E-01 to E-09, F-01, F-03.

**What would close it.** The Ic(H) data on a fine field grid in two orientations and at two temperatures; the loop-area statistics from SEM of the same sample; the fit with fixed parameters.

## Topic 7: Consistency between figures and between techniques

**What the paper does.** Quantities such as Tc, TcJ, Hc1J, Hc2J, Ic, and grain size are quoted in the abstract, the text, the figures and the Conclusion.

**What standard practice requires.** One value per quantity, or a stated reason why not (P-15, P-17, P-18).

**Assessment.** Gap. Examples: Tc 8.2 K (resistive) against magnetic onsets 7.3 to 7.64 K (B-02); TcJ for Cu10wt%Nb 6.5 to 7.01 K against 7.31 to 7.64 K used (B-06); Hc2J = 199.25 Oe and Hc1J = 99.93 Oe at 2 K used with 4 K Ic data (E-05); Ic at 4 K is 35 to 40 mA in Fig. 17 and 90 to 160 mA in Fig. 18; the abstract in the arXiv listing differs from the PDF abstract (5 and 15 compositions in one place).

**Claims affected.** A-04, A-08, A-09, B-02, B-06, D-04, E-05, E-09.

**What would close it.** A table of every quoted quantity with its source figure, temperature, field and uncertainty.

## Topic 8: Availability, completeness and state of the manuscript

**What the paper does.** No data or code statement. The text carries placeholders ("Ref. [XX]", "figure 26", "graph 25"), no figure after Fig. 18, image captions with no images, an unused reference [22], and a private note written in Portuguese under "SUPPLEMENTARY MATERIAL". No supplementary files were supplied to this review.

**What standard practice requires.** Data for the key results available; every figure cited exists (P-1, P-2, P-9).

**Assessment.** Gap. The missing figures hold the evidence for the interference claim, the Hall-sensor calibration and the model fit; those claims are judged Cannot Evaluate or Unsupported on this basis, not on a guess of what the figures show.

**Claims affected.** D-05, E-01, E-02, E-03, E-07.

**What would close it.** The missing figures and the data tables, deposited with the paper.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; E-01 |
| P-2 | Analysis repeatable | departs | Topics 2, 6; B-04 |
| P-3 | Uncertainties on quantities | departs | Topics 5, 6; C-03, E-09 |
| P-4 | Uncertainty propagation | departs | Topic 5; C-01, C-04 |
| P-5 | Instrument calibration | departs | Topic 4; D-05 |
| P-6 | Control or comparison absent effect | departs | Topics 3, 6; D-04, E-01 |
| P-7 | Alternatives tested | departs | Topic 6; E-02 |
| P-8 | Processing steps described | departs | Topic 2; B-02 |
| P-9 | Raw data shown | departs | Topics 6, 8; E-01 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 6; E-03 |
| P-11 | Tier-3 evidence strength | departs | E-02, E-03, E-04 |
| P-12 | Independent supporting measurements | departs | B-01, E-05; F-03 |
| P-13 | Conclusions match results | departs | A-08, E-05 |
| P-14 | Values beyond known limits | departs | Topics 3, 5; D-02, D-03 |
| P-15 | One value per quantity | departs | Topic 7; A-08, B-02 |
| P-16 | Numbers recomputable | departs | Topic 5; C-03, C-04, D-04 |
| P-17 | Figures show what text says | departs | Topic 7; F-03 |
| P-18 | Separate panels show different data | departs | Topic 7; D-04, B-04 |
| P-19 | Number of samples | departs | Topic 1; A-01 |
| P-20 | Effect sizes with uncertainty | departs | Topic 6; E-01, E-09 |
| P-21 | Choices fixed or disclosed | departs | Topic 6; E-05, E-06 |
| P-22 | Scatter matches measurement | not enough detail to tell | Topic 3; D-04 |
| P-23 | Period against independent loop area | departs | Topic 6; E-02, E-09, F-01 |
| P-24 | TcJ criterion and ac dependence | departs | Topic 2; B-01, B-06 |
| P-25 | Ic criterion and tap spacing | departs | Topic 3; D-04 |
| P-26 | Hc fields by stated criterion | departs | Topic 2; B-04 |
| P-27 | Grain statistics stated | departs | Topic 1; A-03 |
| P-28 | Residual field and Hall calibration | departs | Topic 4; D-05 |

## Effect on verdicts

No verdict changed.
