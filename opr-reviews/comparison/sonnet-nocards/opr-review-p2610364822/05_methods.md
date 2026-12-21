# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and microstructure

**What the paper does.** Arc melting and RF "levitation" melting of Cu (99.999 %) and Nb, then an anneal at 1100 C (Sec. II.I). SEM (backscatter, 30 kV) on cut pieces; superconducting measurements on stripes at least five times smaller. More than 50 samples made, two discussed (Table 1). Grain statistics are "in the graph of Ref. [16]" and the SEM images are not in the PDF.

**What standard practice requires.** A defined composition and microstructure of the measured piece, replicate samples, and local composition (EDS) of the phases; for Cu-Nb in particular, the percolation behaviour of the Nb network matters (C-002, abstract).

**Assessment.** Gap. The melting route and the arc/RF steps are described, and the dependence of microstructure on cooling is consistent with the literature (A-07). But the grain size is given in three incompatible ways (A-03), the images and statistics are absent (A-04), the annealing time and temperature are inconsistent (A-01), the cocoon shell may be on the measured stripes (A-05), the Table 1 masses are 22-26 g/cm^3 against volumes (Q-9), and composition of the grains is not measured (B-04).

**Claims affected.** A-01, A-03, A-04, A-05, B-02, D-01, D-04.

**What would close it.** SEM images with grain-size and spacing histograms of the measured stripe, EDS maps showing whether the Nb shell is present, replicate samples, and one annealing protocol.

## Topic 2: Magnetisation and ac susceptibility

**What the paper does.** dc M(T) (ZFC/FC) and M(H) loops in a SQUID magnetometer; ac susceptibility at 75 Hz with h_exc = 5 Oe on a PPMS (Sec. II.II, Fig. 1-13).

**What standard practice requires.** Stated protocols (field step, sweep rate, sample orientation, demagnetisation), background subtraction, uncertainties on characteristic fields and temperatures.

**Assessment.** Mixed. The two-step transitions are clearly visible in two samples and two techniques (B-01), and the temperature dependence with field is shown. The weaknesses are that characteristic fields are read by eye to five figures (B-03), the sample label of Fig. 12 disagrees with its legend, the high-field background of the loops is not described, the ac excitation (5 Oe) is as large as the dc fields, and the upper and lower steps both shift with a 4 Oe field (B-02).

**Claims affected.** B-01, B-02, B-03, D-07, D-08.

**What would close it.** Stated criteria and uncertainties for each field and transition, the demagnetisation correction, and ac data at several excitation amplitudes.

## Topic 3: Transport and critical-current extraction

**What the paper does.** ac R(T) at three field orientations (Fig. 14, 15); I-V curves at 2 and 4 K with fields from 0 to 86 Oe; Ic from a 1e-7 V criterion (Fig. 16-18); stripes 0.4 x 0.2 x 0.01 cm.

**What standard practice requires.** Four-terminal geometry and contact description, a criterion that is stated relative to the noise, repeat sweeps, Ic(H) with error bars, and a check on heating.

**Assessment.** Gap. The criterion is stated, and Fig. 18 does show a clear drop of Ic with field. But the criterion is only two to three times the noise in Fig. 18; Fig. 17 and Fig. 18 show a factor 4 difference in Ic for the same label and temperature; Fig. 16 is labelled with the other sample; no uncertainties are given; and the figure with the oscillations is absent (C-09, C-10, C-08).

**Claims affected.** C-01, C-08, C-09, C-10, D-02, D-04, D-05.

**What would close it.** Contact geometry, repeated Ic(H) sweeps in both directions, error bars, and the Ic(H) data.

## Topic 4: Field calibration and uncertainty

**What the paper does.** A Hall sensor in series with the sample is said to give the field at the sample; the magnet residual field was measured twice (0.19, 0.23 Oe; mean 0.21 Oe) and subtracted.

**What standard practice requires.** Sensor sensitivity, linearity and offset; a statement of the field uncertainty; the field reference used for every plotted point (C-005 as a general benchmark; not opened beyond its record).

**Assessment.** Gap. The residual-field arithmetic is right (C-03) but no sensor specification or accuracy is given, and no quantity in the paper carries an uncertainty (the numbers Hc1J = 99.93 Oe, 199.25 Oe, 400.03 Oe, xi, kappa, E_J, the 24 Oe period).

**Claims affected.** B-03, B-05, B-06, C-03, C-09, C-10, D-07.

**What would close it.** An uncertainty budget for field, temperature and Ic, carried into the derived quantities.

## Topic 5: Data processing

**What the paper does.** Not described: background removal on the M(H) loops, normalisation of the ac and R(T) data ("note that these values are normalized"), baseline handling in the I-V traces, and the generation of the model curves (exponent changed from 1/2 to 2).

**What standard practice requires.** Every step stated, raw and processed data side by side, and results shown for a range of parameters (P-9 to P-11).

**Assessment.** Gap. The chosen exponent in the model (D-03) and the criterion voltage (C-09) are processing choices on which the headline oscillation depends; neither is tested for robustness.

**Claims affected.** B-03, C-09, C-10, D-02, D-03.

**What would close it.** Ic(H) at several criteria; the fit with the original exponent.

## Topic 6: Statistics and replication

**What the paper does.** Two samples, one cooldown each; no repeated measurements described; no statistical tests; no uncertainties.

**What standard practice requires.** Independent samples, repeat runs, and uncertainties carried into conclusions (P-20 to P-23).

**Assessment.** Gap. The headline results (oscillation period, central maximum, characteristic fields) rest on a single run each, and Fig. 17 and 18 disagree. Nothing in the paper allows the scatter of the data to be compared with the stated noise (P-23).

**Claims affected.** A-01, B-03, C-09, C-10, D-04.

**What would close it.** At least three samples per composition, and repeat sweeps with the spread reported.

## Topic 7: Consistency between techniques and across the paper

**What the paper does.** Compares Tc and TcJ from M(T), chi(T) and R(T); applies one set of fields (2 K) to a 4 K transport measurement; uses SEM spacing to check the interference period.

**What standard practice requires.** One value per quantity, one label per sample, and a stated temperature for each comparison.

**Assessment.** Gap. The same quantity takes different values in different places: the grain size (A-03), T_cJ (6.5-7.0 K in Fig. 1-2, 7.31-7.64 K in Eq. 32-33, D-07), Ic at 4 K (C-09), annealing time (A-01), the sample named in Fig. 12 and the coherence length (B-05 and B-06 differ by 6.5 times). Several derived numbers do not recompute (B-06, C-05, C-06, Eq. 61). The consistent items are the Hall-sensor mean, the flux-quantum arithmetic (D-09), the Eq. 32-35 products and lambda(2 K) (B-11), and the normal-state R (C-11).

**Claims affected.** A-01, A-03, B-05, B-06, C-05, C-06, C-09, D-07.

**What would close it.** A single table of quantities, sample labels and temperatures; recomputation of all derived values.

## Topic 8: Interpretation, controls and alternatives

**What the paper does.** Attributes the lower step to Josephson coupling through Cu, the Ic oscillation to flux-quantum interference, and the vanishing of the oscillation to phase randomisation. It fits one published formula.

**What standard practice requires.** A control in which the effect is absent, tests that separate the mechanism from its alternatives (P-6, P-8), and for Cu-Nb, a demonstration that the weak links are not a continuous Nb network (P-24, C-002).

**Assessment.** Gap. No control sample (without the Nb shell, pure Nb, a composition below the percolation threshold, or a sample with different grain spacing) is measured. No test of the interference interpretation (temperature or sample dependence of the period) is made. "Quantum fluctuations" in the title is not analysed at all (D-06).

**Claims affected.** B-02, D-01, D-04, D-05, D-06.

**What would close it.** The measurements listed in Section 8 of the synthesis.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The "Supplementary material" is a note between authors. Figures cited as "Ref. [XX]", "Figure 26", "graph 25", "graph 15" and the SEM figures are missing; several symbols and words are unfinished.

**What standard practice requires.** Data for the main results in a repository or stated reasons (C-004, abstract opened: transparency and reproducibility measures), and a version of the manuscript that can be read.

**Assessment.** Gap, serious. The main result (the Ic oscillation) cannot be seen, and the SEM data behind the microstructure claims are not supplied.

**Claims affected.** A-03, A-04, C-10, D-02, D-04, D-05.

**What would close it.** The missing figures and data files, and a complete manuscript.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; C-10 |
| P-2 | Analysis detail | departs | Topic 3, 5; D-02 |
| P-3 | Uncertainty stated | departs | Topic 4; B-03, C-09 |
| P-4 | Uncertainty carried through | departs | Topic 4; B-05, B-06 |
| P-5 | Calibration | not enough detail to tell | Topic 4; C-03 |
| P-6 | Control comparison | departs | Topic 8; B-02 |
| P-7 | Analysis fixed in advance | not enough detail to tell | Topic 6; D-03 |
| P-8 | Alternatives tested | departs | Topic 8; B-02, D-04, D-05 |
| P-9 | Processing steps described | departs | Topic 5; B-03 |
| P-10 | Raw data alongside processed | departs | Topic 5; C-10 |
| P-11 | Robustness to processing | departs | Topic 5; C-09 |
| P-12 | Tier-3 evidence strength | departs | C-10, D-04, D-05 |
| P-13 | Independent lines of evidence | departs | B-02, D-01 |
| P-14 | Conclusions match results | departs | D-06, E-03 |
| P-15 | Values beyond limits | departs | C-04 (1e-24 ohm cm as a result); B-07 |
| P-16 | One value per quantity | departs | Topic 7; A-03 |
| P-17 | Numbers recomputable | departs | Topic 7; B-06, C-05, C-06 |
| P-18 | Figures show what text says | departs | A-04, C-10, D-08 |
| P-19 | Separate measurements, separate data | departs | C-09 (Fig. 17 vs 18); B-03 (Fig. 9 vs 12 appear to show the same loop) |
| P-20 | Sample size and unit | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | C-10, D-02 |
| P-22 | Analysis choices disclosed | departs | D-03 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-09; Topic 3 |
| P-24 | Percolating Nb vs Josephson links | departs | B-02, D-01 |
| P-25 | Compared with high-purity Nb | departs | B-07, B-09 |
| P-26 | Period tested against geometry | departs | D-04 |

## Effect on verdicts

No verdict changed.
