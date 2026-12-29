# Phase 5: Methods deep-dive

## Topic 1: P-E loops, breakdown statistics and derived figures of merit

**What the paper does.** Unipolar loops (Fig. 2b), Weibull fits of about 12 breakdowns per composition (Fig. 5a), Wrec, η and UF (Fig. 5b,c).

**What standard practice requires.** Loop field, frequency and temperature, sample count and spread for Wrec and η, and values at a field below breakdown (recalled practice, not a cited standard).

**Assessment.** Sound: Weibull analysis on every composition, with data shown; 63.2 % points read correctly. Gap: the loop for x = 0.16 reaches about 720 kV/cm, where (720/729)^47.5 = 0.55 gives a failure probability of 1 − exp(−0.55) = 43 %. No loop conditions or uncertainties are stated. The x = 0.16 UF bar disagrees with Wrec/(1−η).

**Claims affected.** F-01, F-04, F-13.

**What would close it.** Wrec and η at several fields on several samples, with conditions; corrected Fig. 5b.

## Topic 2: Pulsed discharge

**What the paper does.** Discharge of x = 0.16 coupons into 200 Ω (Fig. 5d-f).

**What standard practice requires.** Wdis = R∫i²dt/(A d), with geometry, field and circuit stated (from first principles).

**Assessment.** Gap. Integrating the plotted 400 kV/cm trace gives R∫i²dt = 2.0×10⁻⁴ J. Over π(0.05 cm)² × 0.01 cm = 7.85×10⁻⁵ cm³ that is 2.5 J/cm³; scaled by (5.25/6.24)² to the 350 kV/cm trace, 1.8 J/cm³, against 5.6 J/cm³ in Fig. 5e. t90 from the same trace is 39 ns, not 31.3 ns. An unstated specimen of about 0.03-0.045 mm would reconcile the energies. Sound: currents are shown at six fields and eight temperatures, and the peak current is stable.

**Claims affected.** F-06, F-08.

**What would close it.** Specimen geometry, field and circuit parameters, and raw i(t).

## Topic 3: Atomic-resolution microscopy

**What the paper does.** Column intensity, spacing, angle and displacement maps from HAADF images with custom code.

**What standard practice requires.** Drift and scan-distortion correction, a stated precision floor, several regions, and an identically imaged reference (recalled practice).

**Assessment.** Gap: none of these is stated; the NN comparison is only in missing supplementary figures; Fig. 3e,f scale bars (0.2 nm) do not fit a field spanning tens of unit cells; Fig. 3g has a net +y shift that tilt or distortion could produce. The text gives the direction of the distortion trend both ways.

**Claims affected.** C-01 to C-06.

**What would close it.** Multi-image statistics with precision estimates and XRD lattice parameters.

## Topic 4: X-ray absorption

**What the paper does.** O K-edge TEY spectra (three compositions) and Nb K-edge EXAFS transforms (two).

**What standard practice requires.** For covalency from the O K edge, separate the contributions of the different cations and their d states [C-006]; bond lengths from fitted shells [C-013].

**Assessment.** Gap: no integration, fit, k-range or uncertainty; the Ti/Zr substitution effect on the O K edge is ignored (d count unchanged, but energies and hybridisation differ); the 1.8 Å FT peak is assigned to Nb-Nb against the paper's own Fig. 3k.

**Claims affected.** D-02, D-03, D-05, D-06, D-07, D-08.

**What would close it.** Quantitative fits, reference compounds, Ti and Zr edges, DFT.

## Topic 5: Impedance spectroscopy

**What the paper does.** 500-600 °C spectra, Gaussian decomposition, DRT, Arrhenius fits.

**What standard practice requires.** Elements assigned from their capacitances (recalled practice); fitted R and C reported.

**Assessment.** Sound: -Z'' and M'' both shown for all compositions, and the rise in resistance is clear. Gap: no R or C values in the main text; grain and grain-boundary assignment not demonstrated; high-temperature, low-field data are carried over to room-temperature breakdown and ns discharge. Eq. (13), R = R0 exp(−Ea/kT), has the sign reversed for a resistance (it should be exp(+Ea/kT), since conductivity carries exp(−Ea/kT)). Fig. 4d's abscissa label (10³ K⁻¹) does not match its numbers (1100-1400, i.e. 10⁶/T).

**Claims affected.** E-01 to E-05.

**What would close it.** Fitted element values versus temperature; room-temperature leakage and breakdown.

## Topic 6: Phase-field model

**What the paper does.** TDGL on 256 × 256 × 1 nm (Methods).

**What standard practice requires.** A complete parameter set for every composition and the noise and defect model (from the need to reproduce).

**Assessment.** Gap: only two end-phase potentials, one from Ba1-xSrxTiO3 [C-012]; no mixing rule; a single-layer grid described as a sphere. Sound: Landau and elastic coefficients of the two potentials are printed.

**Claims affected.** B-01, B-03, B-04, B-05.

**What would close it.** Input files and code.

## Topic 7: Samples, chemistry and availability

**What the paper does.** Four compositions, one processing route, sintering temperature changing with x; ICP-OES.

**Assessment.** Sound: the route is described in useful detail and the composition checked by ICP-OES, with the low Zr reported. Gap: sintering temperature and grain size vary with x; no data or code statement; 24 supplementary figures and 2 tables are absent from the preprint.

**Claims affected.** A-05 to A-08, C-03, F-07, F-11.

**What would close it.** Supplementary material, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 3 |
| P-3 | Processing described and robust | departs | Topics 3-5 |
| P-4 | NN control on equal footing | not enough detail to tell | Topic 3 |
| P-5 | Alternatives tested | departs | D-02, D-08, E-05 |
| P-6 | Evidence proportionate to tier 3 | departs | D-03, D-08 |
| P-7 | Independent methods per headline | departs | D-08 |
| P-8 | Conclusions match results | departs | C-02, D-08 |
| P-9 | Published bests acknowledged | departs | F-02, E-06 |
| P-10 | Samples and values consistent | departs | C-02, B-03, D-06 |
| P-11 | Derived numbers recomputable | departs | F-04, F-08; A-01 complies |
| P-12 | Figures match text and scales | departs | Topic 3, D-06 |
| P-13 | Separate panels, separate data | complies | no repeats seen by eye |
| P-14 | Sample numbers stated | departs | Topic 1 |
| P-15 | Selection choices disclosed | departs | Topics 1, 3 |
| P-16 | Scatter fits measurement | complies | Fig. 5a scatter is in keeping with about 12 samples |
| P-17 | Loop conditions and failure probability | departs | Topic 1 |
| P-18 | Wdis consistent with geometry and loop | departs | Topic 2 |
| P-19 | O K change attributed by cation | departs | D-02 |
| P-20 | EXAFS distances fitted | departs | D-05 |
| P-21 | Impedance assignment from C | not enough detail to tell | E-03 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed C-04; see the verification log.)
