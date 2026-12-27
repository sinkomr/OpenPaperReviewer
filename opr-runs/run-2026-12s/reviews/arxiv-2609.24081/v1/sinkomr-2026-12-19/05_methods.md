# Phase 5: Methods deep-dive

## Topic 1: TDTR measurement and fit

**What the paper does.** 80 nm Al transducer; 8.4 MHz only; 12 μm 1/e² spot; cylindrical heat-equation model (ref [37]); fit parameters κ(film) and G(Al/film); G(film/substrate) fixed high; Cv fixed at 2.9 MJ m⁻³ K⁻¹ for film and substrate; substrate κ fixed at the control value (21.8, text 22 ± 2); film κ_r set equal to κ_z (Table S2) (pp. 6, 15, 17).

**What standard practice requires.** Sensitivity analysis for every fitted and assumed parameter, enough contrast between film and substrate, and an uncertainty that propagates the assumed inputs (C-012).

**Assessment.** Sound in structure: the sensitivity plots (Figs. S2, S3) are shown, the lack of sensitivity at low x is recognised and reported as a one-sided bound, and a resistance estimate (B-04) agrees that the film is 9-19% of the stack. Gaps: a single modulation frequency, with κ(film) and G sharing similar sensitivity curves (a positive correlation in Fig. S4a); film in-plane κ assumed isotropic; no raw traces beside the fits other than Fig. 3; the number of spots per film and repeat runs are not stated.

**Claims affected.** B-04, B-07, E-01, E-02.

**What would close it.** Two or more modulation frequencies or spot sizes on each film; repeat spots; the fit residuals.

## Topic 2: Uncertainty analysis

**What the paper does.** Monte Carlo (N = 1000) on Al κ (± 10), thickness (± 3 nm) and substrate κ (± 1.7); one-sided 95% bounds, reported as error bars (Fig. S4, pp. 6-7).

**What standard practice requires.** Every assumed input to which the fit is sensitive is in the budget, noise and repeatability are included, and the confidence level is stated for the interval shown (C-012).

**Assessment.** Gap, small. The MC is appropriate for non-symmetric distributions and the one-sided bounds are honest about the unbounded upper limit. Not included: fit noise, repeat scatter, film κ_r and Cv, spot size and G2; the error bars are 90% two-sided but described as "95% bounds"; the thickness uncertainty does not say which layer it applies to, although the Al thickness has the highest sensitivity (≈ -0.7 to -1.4, Fig. S3).

**Claims affected.** B-05, C-04, D-01 (through the x = 0.206 bound against the VCA).

**What would close it.** An expanded budget and a statement of the interval's coverage.

## Topic 3: Sample set, growth conditions and confounds

**What the paper does.** One film per composition (x = 0.011, 0.035, 0.137, 0.206), 112, 116, 130 and 82 nm, MBE at 700-750 °C; the x = 0.2 film grown at 2 SCCM O2 for 23 min, the others at 3 SCCM for 30 min (S1, p. 13).

**What standard practice requires.** When a trend with composition is claimed, the other growth variables are held fixed or their effects are shown to be small, and sample-to-sample variability is estimated (P-19).

**Assessment.** Gap. Composition varies together with thickness (the thinnest film has the highest x), O2 flow and growth time at the top of the range; the temperature range (700-750 °C) is not tabulated by sample. There are no repeats at any composition, so the sample-to-sample variability of κ and G is unknown, and G at x = 0 and 0.011 differs by 27% for nearly equal composition (E-02).

**Claims affected.** B-07, D-01, D-02, E-02.

**What would close it.** A thickness series at one composition; repeat films at two compositions; a table of growth temperature per sample.

## Topic 4: XRD characterisation

**What the paper does.** (020) 2θ-ω with fringes, (020) and (420) rocking curves, a survey scan, one RSM for x = 0.206; Al content from the peak position (pp. 4-5, 16).

**What standard practice requires.** Composition from a resolved peak with an uncertainty (C-013); a defect-density statement from TEM or equivalent, not from rocking-curve widths alone; stated detection limit for secondary phases (C-010).

**Assessment.** Sound for the quantities XRD measures: fringes show coherent, flat films, rocking-curve widths are small, and no γ peak appears. Gaps: x = 0.011 and 0.035 overlap the substrate peak, no uncertainty on x, one RSM, the [001] strain value has no basis in the map shown, and the claims about dislocation density and phase separation go further than XRD can reach.

**Claims affected.** A-03, A-07, A-08, A-09, A-10, D-01, D-05.

**What would close it.** Cross-sectional TEM and an RSM of each film; an XRD detection-limit statement.

## Topic 5: Debye-Callaway VCA model

**What the paper does.** Eqs. 1-4 with parameters fitted to bulk κ(T) of [39]; sound speeds from [45]; V = primitive-cell volume (pp. 8-9).

**What standard practice requires.** Scatterer volume and Γ in one formalism (C-006), verified inputs, and a comparison that tests the mechanism, not only the trend.

**Assessment.** Gap, with a strength. The model is transparent and fully specified, so it could be reproduced here (the printed curve is reproduced to within the reading uncertainty). The volume and Γ are in different formalisms and the sound speeds could not be checked (C-02, C-03); with consistent pairing the model predicts about 2 times the measured κ at x = 0.206. No other mechanism is calculated. Sensitivity (this review's calculation, 300 K): constant velocity changes the printed model by -8% at x = 0.206.

**Claims affected.** C-01, C-02, C-03, C-04, D-01.

**What would close it.** A model with Γ_uc (or consistent per-atom values), strain and force-constant terms and a verified velocity table.

## Topic 6: DMM and interface conductance

**What the paper does.** Debye film with three acoustic branches and a sine-type dispersion for Al; stiffening of the transverse velocities from [45]; compared with G(x) (Fig. 5, pp. 9-10).

**What standard practice requires.** Listed inputs (cutoffs, velocities), a test with and without the proposed mechanism, and a treatment of optical modes where they matter (C-009).

**Assessment.** Gap. The Al parameters and the film cutoff are not given, so the line in Fig. 5 cannot be reproduced; the model overestimates G by 18-40%; the argument that optical modes do not matter is contradicted by the premise tested in [48] for magnitudes. The paper itself limits the model to the acoustic modes.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** DMM inputs listed; a run with constant velocity; repeat G on the x = 0 interface.

## Topic 7: Consistency between figures and text

**What the paper does.** Same four compositions in Table S1, Figs. 3-5 and S1-S4; G at x = 0.206 in Fig. 5 (≈ 27) agrees with Fig. S4c (26-29); κ distribution in Fig. S4b (mode ≈ 6) agrees with Fig. 4a (≈ 6.5).

**Assessment.** Sound for the values that can be cross-read. Small mismatches: substrate κ 22 ± 2 (text), 21.8 (Table S2), ± 1.7 (Fig. S4); the (420) FWHM "< 350”" against 350” in Table S1; the abstract's "x < 0.20" against the measured 0.206; Fig. 3 caption colours; the dagger for x = 0.035 in the text but not the table; the reference list's gaps (refs 35, 36 missing; placeholder authors).

**Claims affected.** A-06, B-01, F-04 (Minor and Cosmetic).

**What would close it.** Editing.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement; no raw TDTR traces or per-sample κ and G table.

**Assessment.** Gap, small for a letter-length paper; the Supporting Information carries the growth, sensitivity and Monte Carlo detail. Fig. 3, Fig. 4 and Fig. 5 values are plotted but not tabulated, so the numbers in this review are read from the figures.

**Claims affected.** None beyond reproducibility.

**What would close it.** A data table (x, thickness, κ with bounds, G with bounds) and the traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | complies for the VCA, departs for the DMM | Topics 5, 6; C-01, F-04 |
| P-3 | Uncertainty on each quantity | departs (none on x, strain, thickness) | A-03, B-05; Topic 2 |
| P-4 | Uncertainty carried through | departs | B-05; Topic 2 |
| P-5 | Calibration described | not enough detail to tell | Topic 1; B-01 |
| P-6 | Control where effect absent | departs (no In-free film; x = 0 interface of another kind) | A-10, D-05, E-02 |
| P-7 | Interpretation tested by measurement | departs | A-10, C-04, D-01, E-02 |
| P-8 | Processing steps described | complies for the TDTR model, departs on fit quality | C-01; Topic 1 |
| P-9 | Unprocessed data | departs (one set of traces, Fig. 3) | B-08; Topic 1 |
| P-10 | Robustness to fitting assumptions | complies in part (sensitivity plots) | B-02, B-03 |
| P-11 | Evidence proportionate to tier-3 claim | departs | D-01 |
| P-12 | Independent lines of evidence | departs (XRD and κ only for defects) | A-07, D-01 |
| P-13 | Conclusions match results | departs | D-02, D-05, E-05, F-05 |
| P-14 | Values beyond limits or prior bests | complies in part (x = 0.011 nominal 27 above the substrate, stated as unbounded) | B-04, D-02, D-07 |
| P-15 | Same values everywhere | departs (small) | A-06, B-01; Topic 7 |
| P-16 | Numbers recomputable | complies | A-02, D-03; Topic 7 |
| P-17 | Figures show what text says | departs (Fig. 3 caption colours) | B-08 |
| P-18 | Separate panels, separate data | complies | B-08 |
| P-19 | Independent samples stated | departs (one film per x, no repeats) | A-07, E-01; Topic 3 |
| P-20 | Effect sizes with uncertainties | complies in part | B-07 |
| P-21 | Analysis choices disclosed | complies in part | B-05, C-02 |
| P-22 | Scatter fits the measurement | not enough detail to tell (one point per x) | E-01 |
| P-23 | Film κ resolvable from substrate | complies where bounded, reported as a bound otherwise | B-04, B-06 |
| P-24 | κ and G separable | not enough detail to tell (one frequency) | B-03, E-01, E-02 |
| P-25 | Budget includes sensitive inputs | departs | B-02, B-03, B-05 |
| P-26 | Al content with uncertainty | departs | A-03, A-06 |
| P-27 | XRD supports defect statements | departs | A-04, A-05, A-09 |
| P-28 | Γ and V consistent | departs | C-02, C-04 |
| P-29 | Sensitivity to velocities and omitted terms | departs | C-03, C-04 |
| P-30 | Optical modes and stiffening tested | departs | E-02, E-04 |

## Effect on verdicts

No verdict changed.
