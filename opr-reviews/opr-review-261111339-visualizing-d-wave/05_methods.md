# 05 Methods deep-dive

## Topic 1: SJTM measurement and the Josephson signal

**What the paper does.** Pb-coated PtIr tip (MBE-deposited Pb), calibrated on Pb(111)/Si(111) (ED Figs 1–2): SIS spectra, gJ ∝ GN², uniform gJ along a line, photon-assisted side peaks consistent with tip eigenmodes. On Bi-2223: tip-height series at one point (Fig. 2c–f) with zero-bias peak and finite-bias current extrema; Im ∝ gJ. Temperatures 66–106 mK; Vmod 30–50 μV (Figs 2–4).

**What standard practice requires.** Phase-diffusive Josephson STM is characterized by finite-voltage current peaks and EJ² scaling of the pair current [C-005], [C-006]; confirmation that a signal on the sample of interest is Josephson normally includes its scaling with the normal-state conductance [C-006], [C-008].

**Assessment.** Sound for the tip and for identifying the signal by lineshape. Gap: the gJ–GN scaling is shown only on Pb, not on Bi-2223 (Iset values of the Fig. 2 curves are not listed). A modulation of 50 μV at a feature of ~0.1 mV width is adequate.

**Claims affected.** B-01 to B-06 (all Supported); C-01.

**What would close it.** gJ versus GN² on Bi-2223 at an O site.

## Topic 2: Setpoint, normalization and tip height

**What the paper does.** All Josephson spectra and maps use a constant-current setpoint at −7 mV (spectra) or +7 mV (maps), 4 nA, i.e. inside the ~44 meV sample gap. Raw gJ and Im are compared between sites without normalization. A quasiparticle control (ED Fig. 6) uses a PtIr tip at 150 mV / 1 nA.

**What standard practice requires.** In SJTM pair-density mapping on BSCCO, the junction resistance is measured at each pixel and Ic RN (or an equivalent) is formed, so that variations affecting single-particle and pair tunnelling equally cancel [C-008]. Setpoint dependence of interpreted features is normally checked (T-STM-STS item 4); ref. 23 does so for Fe(Te,Se) [C-002].

**Assessment.** Gap. No setpoint or tip-height variation of the site pattern is shown, and GN at each site under the Josephson setpoint is not reported. Ref. 25 predicts the quasiparticle LDOS to be largest near Cu sites [C-001], so constant-current feedback would place the tip farther from the surface above Cu, which acts in the same direction as the d-wave suppression. ED Fig. 6 (same line shapes at the three sites) limits, but with a different tip and setpoint does not remove, this concern. The suppression also at hollow sites favours the symmetry explanation.

**Claims affected.** C-03, E-06.

**What would close it.** The Fig. 3 measurement repeated at two or three setpoints (for example −7 and −20 mV, 2 and 6 nA), or an Ic RN map following the procedure of ref. 17.

## Topic 3: Lattice registration and site assignment

**What the paper does.** Cu sites are placed on surface Bi positions and O sites at nearest-neighbour Bi midpoints; markers are overlaid on topographs (Figs 3a, 4a; ED Figs 3a, 4a). Fig. 4 maps and topograph are simultaneous.

**What standard practice requires.** Sublattice-resolved STM on BSCCO normally registers positions with a lattice fit and drift correction and states the registration accuracy (T-IMAGE-ANALYSIS items 3–4; T-STM-STS item 8).

**Assessment.** Gap in disclosure. The method is not described. In Fig. 3a the −90 mV topograph does not clearly resolve the Bi lattice and the markers deviate from a regular lattice by ~10–25 % in spacing (measured on the 300 dpi rendering). In Fig. 4 the overlay is better constrained, and the bright spots form the full O sublattice, which is hard to obtain from a misregistration. The assignment is probably correct but not documented.

**Claims affected.** C-02 (confidence Medium), C-03, E-06.

**What would close it.** Description of the registration procedure with its uncertainty, and the Fig. 3 sites shown on a drift-corrected, lattice-resolved topograph.

## Topic 4: Quantification, noise floor and statistics

**What the paper does.** Shows 13 O, 7 Cu and 7 hollow point spectra in three fields (Fig. 3, ED Figs 3–4) and one 40 × 31 pixel map (Fig. 4). No contrast ratio, noise floor, uncertainty or count of fields, tips, cleaves or samples is given. Gap values have no uncertainties (Fig. 1d).

**What standard practice requires.** Effect sizes with uncertainties (C-STATISTICS item 2), stated noise floor for "almost vanishes" (T-LOW-NOISE-ELECTRONICS item 4), number of independent samples and tips (C-STATISTICS item 1; T-REPRODUCIBILITY-ACROSS-SAMPLES items 1–2).

**Assessment.** Gap. From the figures, gJ at Cu and hollow sites is below about one tenth of the O-site value (noise ~±1 nS against 10–16 nS), which bounds Ic there at about a third of the O-site value; the paper does not state such a bound, so the size of any non-d-wave component the data allow is unknown. The O-site intensity in Fig. 4 varies by a factor of two or more between equivalent sites, unaddressed.

**Claims affected.** C-03, C-05, E-05, E-06.

**What would close it.** Site-averaged gJ and Im with standard errors for each site type, the noise floor, and the counts of fields, tips and cleaves.

## Topic 5: Gap extraction and controls against gap variation

**What the paper does.** Double-Lorentzian fits after a cubic background outside 30–65 mV (Methods), following refs 26–27 [C-003], [C-004]; gap maps over 3.66 nm (ED Fig. 5) and site-averaged spectra (ED Fig. 6).

**What standard practice requires.** Stated fitting procedure, fit quality and uncertainties (T-STM-STS item 7; T-MODEL-FITTING items 1, 4, 7).

**Assessment.** Sound for its purpose. The procedure is described in enough detail to repeat; numbers are internally consistent (D-01 recomputed); fit residuals and parameter uncertainties are not shown, which matters little because the gap variation (~2 %) is far too small to account for the Josephson contrast.

**Claims affected.** A-03, A-04, D-01 to D-04 (all Supported).

**What would close it.** Not needed for the conclusions; optional fit residuals.

## Topic 6: Sample and reproducibility

**What the paper does.** One "optimally doped" Bi-2223 crystal; no Tc; cleaved at 80 K in UHV; one tip condition reported for the Josephson data; three fields of view.

**What standard practice requires.** Tc of the measured crystal; tip and cleave reproducibility for STM claims (T-STM-STS item 2; T-REPRODUCIBILITY-ACROSS-SAMPLES items 1–2).

**Assessment.** Gap. The site pattern is repeated within one session but not shown with a second tip or cleave; ref. 23 supplies a second-tip check for its own main system but not for this one [C-002].

**Claims affected.** A-01, C-05, E-06.

**What would close it.** Tc measurement; the Fig. 3 measurement with a second, independently prepared Pb tip.

## Topic 7: Data availability and reporting

**What the paper does.** "All data … available from the corresponding author on reasonable request"; no code statement; Methods are two short paragraphs.

**What standard practice requires.** Data for the main figures in a repository (C-AVAILABILITY).

**Assessment.** Gap. On-request availability does not allow independent re-analysis of the maps (for example registration or line profiles).

**Claims affected.** None directly.

**What would close it.** Deposit of raw spectra and maps (Figs 2–4, ED Figs 3–6) in a public repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topics 3, 4 |
| P-3 | Same values everywhere | complies | A-04, D-01 |
| P-4 | Recomputable percentages | complies | D-01 |
| P-5 | Figures match text | departs | D-05 (caption colour); C-02 (Fig. 3a markers) |
| P-6 | Separate measurements are separate data | complies | C-05 |
| P-7 | Null control where effect absent | complies | B-01 (ED Fig. 2, uniform on Pb) |
| P-8 | Protection against expectation | not enough detail to tell | C-05; Topic 4 |
| P-9 | Alternatives tested by measurement | departs | D-04, E-06; Topic 2 |
| P-10 | Evidence proportionate (tier 3) | not applicable | no tier-3 claim |
| P-11 | Independent lines of evidence | complies | point spectra and maps (C-01 to C-03) |
| P-12 | Conclusions no stronger than results | departs | E-06, F-01 |
| P-13 | Values within established limits | complies | B-02 |
| P-14 | Processing steps described | not enough detail to tell | Topic 3 (registration, averaging) |
| P-15 | Unprocessed data shown | complies | Fig. 3b–c individual spectra |
| P-16 | Robust to processing choices | not enough detail to tell | Fig. 4 (only ±90 μV shown) |
| P-17 | Number of samples, tips stated | departs | Topic 4, Topic 6 |
| P-18 | Effect size with uncertainty | departs | C-03; Topic 4 |
| P-19 | Selection of shown data disclosed | departs | C-05; Topic 4 |
| P-20 | Scatter among equivalent sites | departs | C-02, E-05 (O-site intensity variation) |
| P-21 | Uncertainties stated | departs | A-04, B-02 |
| P-22 | Uncertainty carried into interpretation | departs | E-06 (no bound on non-d-wave component) |
| P-23 | Calibration described | complies | B-01 (tip); piezo calibration not stated |
| P-24 | Signal identified as Josephson | complies | B-03, B-04 |
| P-25 | Tip independence | departs | C-05, E-06; Topic 6 |
| P-26 | Surface identified; plane below | complies | C-04 |
| P-27 | Setpoint effects checked | departs | C-03, E-06; Topic 2 |
| P-28 | Temperature, modulation, resolution | complies | Topic 1 |
| P-29 | Gap extraction stated | complies | A-04; Topic 5 |
| P-30 | Scanner calibration, drift, processing | not enough detail to tell | C-02; Topic 3 |
| P-31 | Fit model justified | complies | A-03; Topic 5 |
| P-32 | Fit uncertainties and residuals | departs | A-04; Topic 5 (optional) |
| P-33 | Samples, cleaves, tips counted | departs | C-05; Topic 6 |
| P-34 | Noise floor stated | departs | C-03; Topic 4 |
| P-35 | Lattice registration method | departs | C-02; Topic 3 |
| P-36 | gJ ∝ GN² on the cuprate | departs | B-04; Topic 1 |
| P-37 | RN-normalized Josephson quantity | departs | E-06; Topic 2 |
| P-38 | Quantitative comparison with theory | departs | E-05 |
| P-39 | Symmetry breaking of real crystal considered | departs | E-03, C-03 |

## Effect on verdicts

No verdict changed.
