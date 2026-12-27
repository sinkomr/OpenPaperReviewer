# Phase 5: Methods deep-dive

Review date: 2026-12-13.

## Topic 1: Device set, references and replication

**What the paper does.** Three SIsFS devices (A, B, C) are compared with two SIsS references, one Al and one Nb (Sec. II, Table I). Each configuration is represented by one device. The Al reference matches Sample A in every listed parameter. The single Nb reference has an area of 13 µm² and RNA of 1.0 kΩ µm². Sample B has 100 µm² and 3.6 kΩ µm², and Sample C 3 µm² and 1.3 kΩ µm². The interlayer thickness of the Nb reference is not given.

**What standard practice requires.** A control that differs from the device only in the variable under test, and several devices per configuration so that the spread is known (P-6, P-15, P-27, P-28).

**Assessment.** The Al pair is sound. For Nb there is a gap. The comparison of Sample B with its reference mixes the Py effect with differences in barrier and geometry, and no claim has a device-to-device spread to set its scale. The large Sample C suppression is robust to this; the 30 % Sample B reduction is less so.

**Claims affected.** A-02, C-02, D-01, F-01, F-04, F-07.

**What would close it.** A statement of how many devices were measured, with their spread, and a Nb reference matched to Sample B in barrier and geometry.

## Topic 2: Josephson-junction characterization and the magnetic state of Py

**What the paper does.** The paper shows I–V curves at several temperatures (Figs. 1(a), 2(a), 3(a)) under current-ramp bias at about 1.1 Hz. Ic, Ir, Vswitch and 2Δ/e are read from these curves, but the criteria (voltage threshold, averaging, number of sweeps) are not stated. No Ic(H) Fraunhofer pattern is shown, and the magnetic history of Py (demagnetized, saturated, as cooled) is not stated. The paper does not say whether the measurement is four-terminal.

**What standard practice requires.** For ferromagnetic Josephson junctions, an Ic(H) pattern at base temperature. It shows that the supercurrent is uniform, that no flux is trapped, and that the zero-field Ic is the maximum Ic, which matters because the barrier's own magnetization shifts the pattern. The definitions of Ic and Ir should also be given, with switching statistics for small Ic (P-12, P-30, P-31). The benchmark for this item (Barone and Paterno [51]) was not opened, so the item stands as unverified judgement.

**Assessment.** Gap. Without Ic(H), the IcRN amplitudes of B and C, and so the 30 % and 20–30× figures, may include a contribution from Py flux. The rough estimates in C-02 and D-01 suggest the effect could be tens of percent for Sample B, but it probably does not account for Sample C's factor of 20–30. For Samples A and C, with Ic of tens of nA, premature switching and phase diffusion are likely. They would affect the measured IcRN against AB (B-06) and Ir/Ic (D-06), and the paper does not analyse them.

**Claims affected.** B-02, B-06, C-02, C-05, D-01, D-06, F-01, F-02, F-06.

**What would close it.** Ic(H) patterns at base temperature for all devices, with the Py magnetic state specified; the Ic and Ir criteria; switching-current distributions for Samples A and C.

## Topic 3: Temperature, thermalization and noise

**What the paper does.** The samples are anchored to the mixing chamber of a Triton dilution refrigerator, with "custom low-noise filtered wiring" [55] (Sec. II). The paper names no thermometer, gives no calibration and does not say how the sample temperature was established during sweeps to 8 K. The electron temperature is not checked.

**What standard practice requires.** Thermometer and calibration, and the thermal path to the sample (P-25). For nA-level Ic at mK temperatures, evidence that the electron temperature and noise do not limit the switching current (P-26).

**Assessment.** Not enough detail to tell. The conclusions rest mostly on behaviour between 0.5 and 8 K, where thermometry is less critical. The 10-mK points are where it matters most, and the paper excludes the 10-mK point of Sample C from its fits without explaining why (Suppl. III).

**Claims affected.** E-07 (fit range), B-06, D-06.

**What would close it.** Thermometer type and calibration, and the reason for excluding the 10-mK point.

## Topic 4: Model fitting

**What the paper does.** A self-consistent Usadel model with KL boundary conditions is fitted to IcRN(T) of Samples B and C (Table S1). The shared inputs Tc = 8 K, Tc,s = 6 K, γ = 1 and ξs = 10.7 nm are fixed. Tc,s comes from a literature value that this review could not confirm (C-03), and ξs is set so that ds/ξs = 2.80 for Sample B. Four parameters are sample-specific: dF/ξD,F, heff, γB and ζI. A two-parameter reduced model is fitted separately to Sample C (Table S2). The goodness of fit is reported as RMSE. The objective function, the search procedure, parameter uncertainties and correlations, and residual plots are not given.

**What standard practice requires.** A number of free parameters matched to the resolution of the data, reported uncertainties and correlations, residuals, and sensitivity to fixed inputs (P-21 to P-24; T-MODEL-FITTING items 1, 2, 4, 6, 7).

**Assessment.** Gap. The fits are good and the text says plainly that the parameters are correlated and not unique, which is to the paper's credit. But Sample C's 6–8 points constrain four sample-specific parameters. The heff values (1.0 against 6.8 for the same Py thickness, both far from the bare estimate of about 92) show that the description works through flexible effective parameters. No sensitivity test on Tc,s is given, though the "tail above T*" interpretation depends on it. The reduced model's ETh^eff changes by 41 % when one point is included.

**Claims affected.** C-04, E-01, E-02, E-05 (robustness), E-07, E-08, F-02, F-07.

**What would close it.** Confidence regions for the fitted parameters; a refit with Tc,s free; a refit in which only ds differs between B and C; residual plots.

## Topic 5: Consistency between quantities and techniques

**What the paper does.** IcRN, jc, RNA and 2Δ/e in Table I agree with one another: jc × RNA reproduces IcRN for every row, as recomputed in B-01, C-01 and D-01. The figures agree with the table.

**What standard practice requires.** Quantities obtained in different ways should be cross-checked (P-3, P-4, P-11).

**Assessment.** Mostly sound, with these points:
- (i) IcRN/(πΔ/2e) is about 0.22 for the Al pair and about 0.78 for the Nb reference, and the paper does not discuss it (B-06).
- (ii) Sample C's Vgap of 1.94 mV implies a spectral gap on the s side of about 0.6 meV. The model's tunnel-side density of states is not compared with it (E-05).
- (iii) Fig. 3(b) shows six Sample-C points and Fig. S7 eight (E-07).
- (iv) The "20–50" range mixes a jc ratio of about 9 with IcRN ratios of 22–32 (D-01).
- (v) In Fig. 2(c) the Nb reference's 2Δ/e stays near 1.7 mV at 7.5–8 K while its IcRN in Fig. 2(b) reaches about zero at 8 K; the paper does not comment.

**Claims affected.** B-06, D-01, E-05, E-07.

**What would close it.** Corrections of (iii) and (iv), and a comparison of the model's tunnel density of states with Vgap.

## Topic 6: Film thickness and interfaces

**What the paper does.** Thicknesses are nominal (from deposition rates). No thickness measurement (XRR, TEM), interface characterization or Py magnetic characterization is reported. Interface transparency enters only as a hypothesis (Al, B-04) and as a fitted γB (Nb).

**What standard practice requires.** Thickness calibration for layers whose thickness is the control variable (P-19), and interface characterization where an interface mechanism carries a conclusion (P-20).

**Assessment.** Gap. The control variable (10 against 30 nm) and the interface explanation for Sample A are not measured on these films. Nominal sputter thicknesses are usually reliable to within some tens of percent, so the order-of-magnitude argument (D-07) survives. The interface hypothesis does not.

**Claims affected.** B-04, B-05, D-07, F-04, F-08.

**What would close it.** XRR or TEM on companion films; TEM/EELS of the Al/Py interface; magnetization of a 3-nm Py film on Al and on Nb.

## Topic 7: Availability of data and code

**What the paper does.** Data are "available from the corresponding author upon reasonable request". There is no code statement for the self-consistent solver. The Supplemental Material is included in the PDF (Sec. II of `00_extraction.md`).

**What standard practice requires.** Deposited data for the main figures, and the code, or enough detail to reimplement it (P-1, P-2).

**Assessment.** Gap. The model equations and parameters are given in enough detail for an expert to reimplement them, but the fitting procedure is not.

**Claims affected.** E-02 (reproducibility of the fits).

**What would close it.** A data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or fit procedure | departs | Topic 7; E-02 |
| P-3 | Same value everywhere | departs | Topic 5; D-01, E-07 |
| P-4 | Recomputable derived numbers | complies | B-01, C-01, D-01 |
| P-5 | Figures show what text says | complies | B-01, C-06, D-05 |
| P-6 | Matched control comparison | departs | Topic 1; A-02, C-02 |
| P-7 | Analysis choices disclosed | complies | E-07 (10-mK exclusion disclosed) |
| P-8 | Alternatives tested | departs | C-02, C-04, D-06, B-04 |
| P-9 | Independent lines of evidence | departs | D-06, F-01 |
| P-10 | Conclusions matched to results | departs | F-05, F-06, F-07, F-08 |
| P-11 | Values versus established limits | departs | B-06 |
| P-12 | Processing steps described | not enough detail to tell | Topic 2 |
| P-13 | Unprocessed I–V shown | complies | Figs. 1(a), 2(a), 3(a) |
| P-14 | Robustness to fit range | departs | E-07, E-08 |
| P-15 | Number of devices stated | departs | Topic 1 |
| P-16 | Effect sizes with spread | departs | C-01, D-01 |
| P-17 | Scatter versus measurement | not enough detail to tell | B-01 |
| P-18 | Uncertainties stated | departs | Topics 4, 5 |
| P-19 | Thickness determination | departs | Topic 6; D-07 |
| P-20 | Interface quality measured | departs | Topic 6; B-04 |
| P-21 | Free parameters matched to data | departs | Topic 4; E-02 |
| P-22 | Residuals and goodness of fit | departs | Topic 4 |
| P-23 | Fixed parameters justified | departs | Topic 4; C-03 |
| P-24 | Fitted-parameter uncertainties | departs | Topic 4 |
| P-25 | Thermometry | not enough detail to tell | Topic 3 |
| P-26 | Wiring filtering, noise | not enough detail to tell | Topic 3 |
| P-27 | Yield and typical device | departs | Topic 1 |
| P-28 | Samples compared on equal footing | departs | Topic 1; A-02 |
| P-29 | Py magnetic history | departs | Topic 2 |
| P-30 | Terminal configuration, Ic criterion | not enough detail to tell | Topic 2 |
| P-31 | Fraunhofer pattern | departs | Topic 2; C-02 |
| P-32 | IcRN against AB value | departs | B-06 |
| P-33 | Hysteresis at matched EJ, βc | departs | C-05, D-06 |
| P-34 | Consistency with SIsFS theory | complies | A-04, A-05, D-07; ref_46 |
| P-35 | Physical plausibility of effective parameters | departs | E-02; Topic 4 |

## Effect on verdicts

No verdict changed.
