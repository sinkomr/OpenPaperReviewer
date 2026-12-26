# Phase 5: Methods deep-dive

## Topic 1: Pressure calibration across four cells

**What the paper does.** Four cells and three gauges: He-DAC with ruby (IPPS-Ruby2020) cross-checked by Au (XRD, 15 K); Paris–Edinburgh press with Pb EOS (neutron, 10–20 K); membrane DAC with ruby (XES, 300 K); DAC with Daphne 7373 and ruby read at room temperature only (transport). All results are then placed on one pressure axis (Fig. 3b; p. 5 overlap argument). Methods p. 6–7, SI Notes 1–2.

**What standard practice requires.** Each gauge's calibration and the temperature of the reading (P-37, P-38), and, when results from different cells are compared, a common scale (P-23). The sample's lattice parameters, available here from two experiments, provide that check.

**Assessment.** Gap. The XRD and neutron unit-cell volumes (Tables S1, S2) disagree by the equivalent of ~1.5 GPa at the neutron's nominal 5.5 and 7.7 GPa (A-04). The transport cell's pressure at low temperature is unknown. Individual gauges are standard and well cited (ruby [39], Pb [40]); the problem is their combination.

**Claims affected.** A-04, E-04, F-01, D-04.

**What would close it.** Place every data set on one scale, e.g. via the sample's measured lattice parameters, and give low-temperature pressures for the transport cell.

## Topic 2: Hydrostaticity and pressure media

**What the paper does.** He (XRD), ethanol–methanol (neutron and XES), Daphne 7373 (transport). The paper notes that non-hydrostaticity can suppress SC in this quasi-1D compound (Methods p. 7).

**What standard practice requires.** Media used within their hydrostatic range, or the pressure gradient measured (P-39, P-40). For Daphne 7373 above ~2.2 GPa and ethanol–methanol at low temperature, gradients are expected.

**Assessment.** Sound for XRD (He). Gap for transport: the medium is solid at all SC pressures and the cited source does not cover it (A-05, C-009). Takahashi et al. found zero resistance only with a liquid medium in a cubic press [C-001]. This bears directly on whether the resistive drops are filamentary.

**Claims affected.** A-05, E-03, F-01.

**What would close it.** Ruby linewidths or multi-ruby gradients in the transport cell; a repeat with a more hydrostatic medium.

## Topic 3: Superconductivity evidence

**What the paper does.** Two ρ(T) curves (7.5, 8.2 GPa) with resistive maxima and partial drops (Fig. 4b); Tc defined at the maximum ("onset").

**What standard practice requires.** CL-SUPERCONDUCTIVITY items P-24 to P-29: zero resistance or a stated residual, field and current dependence, a bulk probe, a stated Tc criterion. The prior reports on this compound include field dependence, zero resistance and shielding [C-001].

**Assessment.** Gap. None of the standard discriminating tests is reported; one run, one sample (P-58).

**Claims affected.** E-03, E-04, F-01, F-04, F-05, G-06.

**What would close it.** ρ(T, H) at 7.5–8.5 GPa; ac susceptibility in the same cell.

## Topic 4: XES as a measure of the local moment

**What the paper does.** Kβ spectra at 300 K, IAD against FeS2, error bars from photon statistics only, S normalised to S0 (Fig. 3; Methods p. 7). No SI section on XES despite the main text's pointer.

**What standard practice requires.** Ad hoc items P-60 to P-63 (benchmarks C-006, C-007, C-008): state normalisation and integration window, define S0, test line shapes against covalency, justify the temperature, and put S/S0 on an absolute scale when comparing with an ordered moment.

**Assessment.** Partly sound: the FeS2 reference and the IAD method are standard (C-007), and the authors state the covalency caveat themselves. Gaps: S0 ≠ the plotted 0 GPa value; no systematic errors; no covalency test; 300 K vs 10 K; no absolute scale; scatter (9.4 GPa above 7.1 GPa) not discussed. The implied ambient local moment (≈4 µB) needed for µord ≤ µloc at 7.7 GPa is not examined (D-04).

**Claims affected.** D-01, D-02, D-04, F-02, F-03.

**What would close it.** Low-temperature XES at the neutron pressures; Kβ1,3 first-moment and difference-shape analysis; absolute calibration of S0.

## Topic 5: Neutron refinement of a single magnetic reflection

**What the paper does.** Nuclear Rietveld to 120°, then atomic positions fixed and the stripe model refined below 35° on the (½ ½ 1) peak; D1B and D20 data rescaled to a common wavelength; background subtracted (Fig. 2, S2; Table S2).

**What standard practice requires.** P-42 to P-45, P-57: demonstration of magnetic origin (temperature dependence), model alternatives, normalisation, empty-cell background.

**Assessment.** Largely sound for the purpose: the magnetic peak is clear at 2–7.7 GPa and absent at 9.9 GPa in the same instrument; uncertainties of ±0.2 µB are honest for a single peak. Gaps: no pattern above TN to confirm magnetic origin at high pressure; R(mag) = 46% at 2 GPa; no detection limit at 9.9 GPa; no points between 7.7 and 9.9 GPa. Raw data are deposited at ILL, which is good practice.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** A high-temperature pattern at 7.7 GPa; an upper limit for µord at 9.9 GPa; intermediate pressures.

## Topic 6: Structure determination

**What the paper does.** Single-crystal XRD with He, six pressures, full refinements and deposited CIFs (Table S1, Fig. 1, S1).

**What standard practice requires.** P-49, P-50: refinement quality, model plausibility, consistent uncertainties.

**Assessment.** Sound: good refinements (R ≤ 0.074, S ≈ 1.0), extinction evidence shown, CIFs deposited. Minor gaps: only two pressures around the transition; volume uncertainties in Table S1 inconsistent with lattice-parameter uncertainties (e.g. 521.58(3) Å3 vs ±1.2 Å3 propagated); Fe–S–Fe angles not reported though the interpretation uses them.

**Claims affected.** B-02, B-04, B-05, B-06.

**What would close it.** Intermediate pressures near 1 GPa; corrected volume uncertainties; tabulated bond angles.

## Topic 7: Samples, replication and data availability

**What the paper does.** One self-flux batch; purity and composition referred to ref. [23]; one loading per technique as far as stated. CIFs and neutron data deposited; XES and transport on request (Methods p. 6; Data availability).

**What standard practice requires.** P-1, P-17, P-51, P-52, P-58.

**Assessment.** Mixed. Deposition of CIFs and neutron raw data is sound. Gaps: no composition or Fe-excess value in this paper; no replicate transport run or second sample for the SC claim; XES and transport data not deposited.

**Claims affected.** A-01, A-02, E-03.

**What would close it.** Batch composition in the SI; a second transport run; deposition of XES and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 (XES, transport on request; CIFs and neutron deposited) |
| P-2 | Analysis detail | departs | Topic 4 (IAD details missing) |
| P-3 | Same value throughout | departs | D-02, G-01, D-01 (S0) |
| P-4 | Recomputable numbers | complies | E-04, D-02 |
| P-5 | Figures match text | departs | D-02 ("8 GPa"), E-03 (arrows at maxima) |
| P-6 | Duplicate panels | complies | Fig. 2 vs S2 show the same data as rescaled plot and fit, as stated |
| P-7 | Control comparison | departs | FeS2 reference present; no field dependence for SC (E-03) |
| P-8 | Protection against expectation | not enough detail to tell | not stated |
| P-9 | Alternatives tested | departs | F-02, F-05, D-01 |
| P-10 | Tier-3 evidence | departs | F-01 |
| P-11 | Independent lines | departs | F-01 (one probe per order, separate cells) |
| P-12 | Conclusions matched | departs | D-04, F-04, G-06 |
| P-13 | Values beyond limits | not enough detail to tell | D-04 (implied ≈4 µB ambient local moment) |
| P-14 | Processing steps | departs | Topic 4 |
| P-15 | Unprocessed data | complies | Fig. S2 shows observed patterns; Fig. 3a spectra |
| P-16 | Robustness to processing | not enough detail to tell | Topic 4 |
| P-17 | Sample size | departs | Topic 7 |
| P-18 | Effect sizes | complies | C-02, Table S2 |
| P-19 | Analysis choices disclosed | not enough detail to tell | which curves shown in Fig. 4 not explained |
| P-20 | Scatter vs error bars | departs | D-01 (9.4 GPa point) |
| P-21 | Uncertainty stated | departs | E-03, E-04 (no transport pressure or Tc errors) |
| P-22 | Uncertainty carried through | departs | E-04; Table S1 volumes |
| P-23 | Calibration | departs | Topic 1 |
| P-24 | Zero resistance | departs | E-03 |
| P-25 | Shielding fraction | departs | E-03 |
| P-26 | Thermodynamic signature | departs | E-03 |
| P-27 | Tc criterion | departs | E-03 (onset at ρ maximum) |
| P-28 | Field/current response | departs | E-03 |
| P-29 | Which phase superconducts | not enough detail to tell | A-02, E-03 |
| P-30 | Order parameter measured | complies | B-01, B-02, C-01 |
| P-31 | Transition vs crossover | departs | C-03 |
| P-32 | Volume fraction | departs | F-01 |
| P-33 | Order of transition | not enough detail to tell | B-02 (volume step unremarked) |
| P-34 | Transition width / inhomogeneity | not enough detail to tell | Topic 2 |
| P-35 | Static long-range order | complies | C-01, C-04 |
| P-36 | Order in main phase/most of sample | departs | F-01, F-05 |
| P-37 | Gauge and scale | complies | Topic 1 (each gauge named and cited) |
| P-38 | Pressure at measurement T | departs | Topic 1 (transport) |
| P-39 | Medium within hydrostatic limit | departs | A-05, Topic 2 |
| P-40 | Pressure distribution | departs | Topic 2 |
| P-41 | Leads and insulation | not enough detail to tell | Methods p. 7 (gasket insulation not described) |
| P-42 | Magnetic origin | not enough detail to tell | C-01 |
| P-43 | Magnetic model alternatives | departs | Topic 5 |
| P-44 | Moment normalisation | not enough detail to tell | C-02 |
| P-45 | Spurious scattering/background | not enough detail to tell | C-01 |
| P-46 | Terminal configuration | complies | four-probe stated |
| P-47 | Geometry → resistivity | not enough detail to tell | dimensions not given |
| P-48 | Excitation level | not enough detail to tell | current not given |
| P-49 | Refinement quality | complies | Topic 6 |
| P-50 | Lattice-parameter accuracy | departs | A-04, Topic 1, Table S1 volume errors |
| P-51 | Measured composition | not enough detail to tell | A-02 |
| P-52 | Sample per measurement | complies | A-01 (one batch) |
| P-53 | Beam damage | not enough detail to tell | not discussed |
| P-54 | Background subtraction | not enough detail to tell | Fig. 2 "background subtracted", method not given |
| P-55 | Instrument configuration | departs | counting times, beam sizes not given |
| P-56 | Residuals | departs | E-05 |
| P-57 | Fixed parameters | complies | stated (positions fixed) in SI Note 2 |
| P-58 | Samples/runs | departs | E-03, Topic 7 |
| P-59 | Comparison with other labs | departs | E-04, B-04, G-01 |
| P-60 | IAD normalisation, S0 | departs | D-01 |
| P-61 | Covalency vs spin | departs | D-01, F-02 |
| P-62 | Temperature mismatch justified | departs | D-04 |
| P-63 | Absolute scale, µord ≤ µloc | departs | D-04 |

## Effect on verdicts

No verdict changed.
