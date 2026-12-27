# Phase 5: Methods deep-dive

Eight topics. Sources are named by citation id (see `citations.json`).

## Topic 1: MOF synthesis, coating and characterization

**What the paper does.** Both MOFs are made at room temperature in methanol; the core-shell material by adding a Co nitrate solution and 2-methylimidazole to ZIF-8 seeds (Sec. II.A, p. 2). The coatings are drop-cast from methanolic dispersion at 40 °C with a glass slide above the device, vacuum-dried overnight at 50 °C (Sec. II.B). Characterization is SEM (Fig. 1a, b, d, e) and XRD (Fig. 1c).

**What standard practice requires.** A seed-mediated core-shell ZIF-8@ZIF-67 is reported by Tang et al. [C-011] (abstract). Showing a shell needs a spatially resolved composition method, because ZIF-8 and ZIF-67 are isostructural and diffract at the same angles (unverified judgement, P-27). Yield, Zn:Co ratio and coating mass would normally be given (P-28, P-26).

**Assessment.** Gap. The synthesis is described with quantities (checked: 0.2933 g Zn(NO3)2·6H2O = 0.986 mmol; 0.6489 g 2-methylimidazole = 7.90 mmol; 2.91 g Co(NO3)2·6H2O = 0.0100 mol; 3.08 g = 0.0375 mol, all agree with the quoted values), which is good. One inconsistency: 0.986 mmol of zinc can give at most 0.986 mmol x 227.6 g/mol = 0.224 g ZIF-8, yet 0.25 g of ZIF-8 is used as seed (11% above the maximum of the one batch described), so a larger or repeated batch is implied and not stated. But the shell is not shown (A-01): Co is in about nine-fold molar excess over the seed Zn (10 mmol against 1.10 mmol), with a possible ZIF-67 mass up to 8.8 times the seed mass at full conversion (the product could then be mostly ZIF-67 around a small ZIF-8 core) (upper bound; yield not given), SEM panels a and b are at different magnifications, and XRD is non-discriminating. The loading per device is not given, though amplitude depends on it [C-004].

**Claims affected.** A-01, B-03, C-01, C-03, E-03.

**What would close it.** EDS mapping or TEM cross-sections, Zn:Co by ICP or XPS, yield, and coating mass per device (for example from the QCM frequency shift of a coated witness crystal or from weighing).

## Topic 2: The SAW device and RF readout

**What the paper does.** A single two-terminal IDT on 128° YX LiNbO3, nominal 300 MHz, each terminal on a separate calibrated VNA port, S21 at 301 MHz (Sec. II.C). The coated device has a dip at 300.66 MHz (Fig. 2b); k²_eff = 6.52 ± 0.46% and Q = 42.1 ± 2.1 for the uncoated device.

**What standard practice requires.** A reference device or reference path to remove temperature and flow effects [C-004 used an uncoated reference delay line on the same chip]; spectra of every device under test; a way to separate electrical loading from acoustic loading [C-009 for the electrical channel] (P-24 to P-26).

**Assessment.** Gap, with sound parts. The readout is simple and the excitation power is given (-5 dBm = 0.316 mW into 50 ohm: 10^(-5/10) mW = 0.316 mW, agrees), and the 3.3 ns period at 300 MHz is correct. Recomputed order of magnitude: the S21 of a single IDT between two 50 ohm ports behaves in this measurement like a series element; the off-dip level of -2.0 dB gives about 6.9 pF effective capacitance and a 0.1% change in |S21| about 0.27% (19 fF) in capacitance, and the -3.1 dB level of the coated device at the dip gives about 5.2 pF and 0.2% (10 fF) (assumption: series-capacitor model; the motional branch, which makes the dip, is ignored), so the device is a sensitive dielectric detector, which supports the authors' electrical reading but also means that the readout cannot tell acoustic from electrical loading (E-02). The uncoated and coated spectra in Fig. 2b differ in baseline (by about 0.4 to 0.5 dB) and fine structure; no ZIF-8 device spectrum is shown. No reference device, no spectra under exposure.

**Claims affected.** A-02, A-03, A-05, C-03, E-02, E-03.

**What would close it.** Before/after spectra for each device, spectra under exposure with an equivalent-circuit fit, a reference device in the same chamber.

## Topic 3: Vapour generation and exposure protocol

**What the paper does.** Dry N2 through two mass-flow-controlled lines, syringe-pump liquid injection into a vapour-generation line, 100 sccm, 25 °C, "ambient pressure and humidity conditions", 0.5 to 20 ppm (Sec. II.C).

**What standard practice requires.** Calibrated and verified concentrations with an uncertainty, stated humidity, recovery and repeat exposures [C-004 reports reversibility and repeatability; C-001 tests mixtures and water vapour] (P-29 to P-31).

**Assessment.** Gap. Calculation: 100 sccm at 25 °C is 4.09 mmol/min of gas; 0.5 ppm is 2.0e-9 mol/min, i.e. 0.15 nL/min of liquid acetone (density 0.79 g/mL, M = 58.08 g/mol) and 0.08 nL/min of methanol (0.792 g/mL, 32.04 g/mol); 20 ppm is 6.0 and 3.3 nL/min. Those rates need a staged dilution that the paper does not describe, and the concentration is not verified independently. The statement of "ambient humidity" with a dry N2 carrier leaves the water content unknown, which matters in ZIFs. Exposure and baseline durations and the order of concentrations are not stated.

**Claims affected.** A-04, B-01, B-03, F-01, F-02.

**What would close it.** An independent concentration measurement (PID, FTIR or GC) at three concentrations, humidity stated, exposure times and order, and replicate cycles.

## Topic 4: Data processing

**What the paper does.** S21 in dB is converted to linear magnitude; R = 100 |10^((s - s0)/20) - 1| relative to the preceding N2 baseline (Eq. 1); the complex perturbation delta = (S21,g - S21,0)/S21,0 (Sec. III.B).

**What standard practice requires.** Every step stated: averaging, IF bandwidth, the length of baseline and exposure windows, sign convention; unprocessed traces for headline results (P-9 to P-11).

**Assessment.** Mixed. Sound: the response is defined relative to the preceding baseline, which removes slow drift, and the formulas are given. Gap: the absolute value in Eq. 1 removes the sign, so the direction of the change is not reported, and for small signals it rectifies noise into a positive bias, which acts as an additive offset; as the B-03 table shows, an offset of 0.04% (0.0035 dB) takes the ZIF-8 acetone exponent from 0.058 to 0.151. No VNA settings, no baseline noise, no time traces are shown.

**Claims affected.** B-01, B-03, E-04, D-01.

**What would close it.** Time traces of S21 (magnitude and phase) through baseline and exposure for each concentration, the noise level, and signed responses.

## Topic 5: Fitting and statistics

**What the paper does.** Power-law fit R = A (C/Cref)^beta to six concentrations per data set, Cref = 1 ppm; local sensitivity S = beta R / C (Eqs. 2, 3); the Freundlich analogy (Eq. 4). No uncertainties, no stated number of replicates or devices; some points have error bars, undefined.

**What standard practice requires.** Fit uncertainties, replicate units named, the weighting; effect sizes with uncertainty (P-3, P-20 to P-23, P-32).

**Assessment.** Gap. My refit of values read from Fig. 3 reproduces Table I and gives regression standard errors of 0.005 to 0.012 on beta (95% intervals ±0.015 to ±0.034 with 3 or 4 degrees of freedom), against which the exponent differences between analytes (0.198 and -0.051) are large within one device. Between-device spread is unknown. Derived quantities (S(1 ppm) ratio 4.87 ± about 0.6 from fit error alone; crossover 4.0 to 4.2 ppm) have no stated error. A visible pattern of residuals for core-shell acetone suggests a curved response in the log-log plane. The ZIF-8 methanol marker at 2 ppm is missing from Fig. 3.

**Claims affected.** B-01 to B-04, C-01, C-02.

**What would close it.** Fit tables with uncertainties, replicate devices, a stated rule for which points are shown.

## Topic 6: Controls and alternative explanations

**What the paper does.** No bare-device exposure, no blank (N2-to-N2) switch, no solvent-residue check (the coatings are cast from methanol, and one of the analytes is methanol), no physical-mixture control, no check of operating point.

**What standard practice requires.** A control in which the effect should be absent and tests of the ordinary alternatives for each interpretation (P-6, P-8).

**Assessment.** Gap, and it affects the central comparison: the offset sensitivity (Topic 4), the unmatched coating mass and operating point (Topics 1 and 2), and kinetic limitation (the paper's own reference [C-001] shows that diffusion in ZIF-8 differs widely between molecules; Sec. III.A itself notes that methanol is the smaller molecule and that the nominal window is 3.4 Å) are all untested. The authors do state plainly that the data do not establish charge transfer and do not separate capacitive from motional terms, which is the correct handling of the mechanism and is credited in E-02.

**Claims affected.** B-03, C-03, E-02, E-03, F-01.

**What would close it.** The controls listed under B-03 and the spectra under exposure of E-02.

## Topic 7: Consistency between sections and techniques

**What the paper does.** Values appear in the abstract, Sec. III.A, Tables I and II, Fig. 3 and the conclusion.

**Assessment.** Largely consistent, with these exceptions (all small). (a) The abstract's 2.5-fold at 20 ppm is the fitted ratio; the conclusion gives the measured 2.24-fold; Table I rounds exponents to 0.25, 0.090, 0.15 where the abstract has 0.254, 0.089, 0.145. (b) Table II's core-shell methanol value 0.122 against about 0.112 in Fig. 3 at 20 ppm; the concentration of Table II is not stated. (c) A missing methanol marker at 2 ppm. (d) The embedded PDF title differs from the printed title (document properties only). The numbers that can be recomputed do recompute: S(1 ppm) from Table I, the 4.8-fold, the 4.3 ppm crossing (4.0 to 4.2), the 2.24-fold, 0.316 mW, 3.3 ns, and the synthesis amounts.

**Claims affected.** C-01, C-04, D-02, B-02.

**What would close it.** One set of numbers throughout; state the concentration of Table II and reconcile 0.122.

## Topic 8: Availability

**What the paper does.** No data or code statement; no raw traces; no supplementary material.

**Assessment.** Gap (P-1, P-2). The numbers behind Fig. 3 (the six concentrations for four data sets) and the S21 traces would let a reader refit; I had to read the values off a 568 x 513 pixel raster.

**Claims affected.** all quantitative claims.

**What would close it.** A data table or repository with the S21(t) traces and fit inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable from text | departs | Topics 4, 5; claim B-02 |
| P-3 | Uncertainty on headline quantities | departs | B-02, C-02; Topic 5 |
| P-4 | Uncertainty in derived quantities | departs | C-01, C-02, B-04 |
| P-5 | Calibration of readout and vapour | departs | A-04; Topic 3 |
| P-6 | Control in which effect is absent | departs | B-03; Topic 6 |
| P-7 | Order and analysis protection | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested by measurement | departs | E-02, E-03; Topic 6 |
| P-9 | Processing steps described | not enough detail to tell | Topic 4 |
| P-10 | Raw traces shown | departs | D-01; Topic 4 |
| P-11 | Robustness to processing choices | departs | B-03 table; Topic 4 |
| P-12 | Evidence in proportion to tier | departs | B-03, C-03 |
| P-13 | Independent lines of evidence | departs | E-01, E-02, E-03 |
| P-14 | Conclusions match results | departs | C-01, E-03 |
| P-15 | Values beyond established limits | complies | Topic 2 (no value found beyond what I could check; k²_eff not checked against a source) |
| P-16 | Same numbers everywhere | departs | Topic 7; C-01, D-02 |
| P-17 | Derived numbers recompute | complies | Topic 7; B-04, C-02, C-04 |
| P-18 | Figures show what text says | departs | Topic 7; Fig. 1a/b, Fig. 3 |
| P-19 | Separate panels, separate data | complies | A-03 (Fig. 2b traces differ visibly; Fig. 1 panels are different images) |
| P-20 | Independent units stated | departs | B-03, C-03 |
| P-21 | Effect sizes with uncertainty | departs | B-02 |
| P-22 | Analysis choices disclosed | departs | B-01; Topic 5 |
| P-23 | Scatter fits measurement | not enough detail to tell | B-01; Topic 5 |
| P-24 | Acoustic and electrical channels separated | departs | E-02, E-03 |
| P-25 | Reference device; RF figures derived | departs | A-02, A-03; Topic 2 |
| P-26 | Same operating point; matched coating | departs | C-01, C-03; Topics 1, 2 |
| P-27 | Shell shown by composition mapping | departs | A-01 |
| P-28 | Yield, Zn:Co, shell thickness | departs | A-01; Topic 1 |
| P-29 | Concentration generated and verified | departs | A-04; Topic 3 |
| P-30 | Response time, reversibility, noise | departs | F-02 |
| P-31 | Selectivity, humidity, mixtures | departs | F-01 |
| P-32 | Fit uncertainties and form | departs | B-01, E-04; Topic 5 |
| P-33 | Isotherm regime check | departs | E-01 |

## Effect on verdicts

No verdict changed.
