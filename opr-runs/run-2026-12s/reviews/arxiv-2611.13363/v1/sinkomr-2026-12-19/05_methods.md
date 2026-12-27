# Phase 5: Methods deep-dive

## Topic 1: Transient XUV reflection–absorption measurement

**What the paper does.** A 1 kHz Ti:sapphire system drives few-cycle (<6 fs) HHG in argon; a 100 nm Al filter removes the driver; the 40–60 eV continuum is reflected at 10° grazing incidence from a mm-size crystal and compared pump-on/pump-off; "edge-pixel referencing" suppresses source noise (SI Note 2, pp. 16–17). ΔOD = −log10(I_on/I_off) is read as an absorption change (p. 5).

**What standard practice requires.** Noise handled by referencing and averaging, a stated energy calibration, and a stated relation between reflectivity changes and absorption changes at the angle used [C-002, C-004].

**Assessment.** Gap (in part). Sound: a single broadband probe covers both edges, and referencing is used. Gap: the energy calibration, number of scans, noise level, and the conversion between ΔR/R at 80° incidence and absorption are not given (A-05); the static spectra (Fig. S3) agree at the Re edge but not at the Se edge (S3b).

**Claims affected.** A-03, A-05, C-01 to C-04, D-01.

**What would close it.** Energy calibration and noise statistics; a BSE reflectivity (not absorption) calculation at 80°.

## Topic 2: Excitation conditions and carrier density

**What the paper does.** 400 nm, ≈9 mJ/cm², "excited carrier density of ~4.1 × 10^21 cm^-3" (pp. 4, 16).

**What standard practice requires.** An absorbed-fluence calculation with spot size, reflectivity and absorption depth, and a fluence series to show that the interpretation does not depend on density [C-003]. For XUV core-level spectroscopy, density-dependent screening and renormalisation are documented [C-003, C-004].

**Assessment.** Gap. The quoted density is consistent in order of magnitude with the fluence (44 nm effective depth, A-02) but corresponds to ≈1.2 pairs per cell. The BSE model "does not account for carrier density" (SI p. 19), the polaron saturation density in the same material is about 3 orders of magnitude lower [C-001], and the Auger rate rises with the cube of density [C-007]. No fluence dependence is shown for any result.

**Claims affected.** A-02, C-03, C-05, C-08, E-03, E-05, G-02.

**What would close it.** A fluence series (at least one decade) of the Re and Se edge spectra and of the oscillation amplitude.

## Topic 3: Time axis, time zero and resolution

**What the paper does.** An optomechanical delay stage; step ≈0.07 ps (read from Fig. 4a); delay windows ≈1.85 ps (Re) and ≈2.7 ps (Se). The instrument response and t0 are not given.

**What standard practice requires.** The cross-correlation (instrument response function) and t0 with uncertainty, especially for phase-sensitive oscillation analysis; [39] quotes a 6.4(5) fs response and fits with it [C-002].

**Assessment.** Gap. Without them the phase claim (F-04), and any statement on rise times (Figs. 2d, 3d), cannot be checked. The delay windows (1.85 and 2.7 ps) are short compared with the fitted plateaus (≈2τ and ≈3τ) so long-time offsets are extrapolated.

**Claims affected.** C-06, D-04, F-01, F-04.

**What would close it.** Reported IRF and t0 uncertainty; a longer delay range.

## Topic 4: SVD of the Re O2 spectrum

**What the paper does.** Three singular values retained; components 1, 2, 3 assigned to holes, electrons and BGR; components 2 and 3 plotted as an unspecified weighted average (SI Note 3, Fig. S2).

**What standard practice requires.** Singular values, residuals and time-dependent weights, and a physical model to rotate the basis; an assignment rests on both spectra and kinetics [C-002].

**Assessment.** Gap. The component-1 spectrum has a fixed shape, so it cannot carry thermalization (C-07). Components 2 and 3 are ≈5–8% of component 1 and are interpreted as electron and BGR contributions with no supporting calculation (C-08). Sound: the rank-3 reconstruction reproduces the data map (Fig. S2c), and the statement that the weaker components are an order of magnitude smaller is honest.

**Claims affected.** C-05, C-07, C-08, G-01.

**What would close it.** Singular-value spectrum, V(t) for all components, and a constrained model fit.

## Topic 5: BSE state-filling model and comparison with experiment

**What the paper does.** DFT (PBE) plus an OCEAN BSE with a state-filling modification: carriers fill bands up to cutoffs Eh and Ee (≤3.1 eV), compared by eye to lineouts at two delays per edge (pp. 5–8, SI Note 4).

**What standard practice requires.** A validated ground-state spectrum, an explicit quantitative misfit, declared free parameters and tests of model sensitivity [C-004, C-003].

**Assessment.** Mixed. Sound: the authors state the limitation "does not consider carrier density" and that Eh and Ee are phenomenological; the ground-state Re-edge comparison is reasonable (Fig. S3a). Gap: the Se ground state is not reproduced in the 57–58 eV region (S3b); cutoffs come from four-point grids and visual choice; the electron cutoff is fixed and differs between edges; the text and Fig. 2 caption disagree on the 1.7 ps cutoffs; at 0.07 ps the theory is off by ≈0.9 eV near 44 eV (C-02); Eq. S1–S2 and the definition of Eh/Ee are garbled in print.

**Claims affected.** C-02 to C-05, D-01, D-03, D-05, E-01, E-03, E-05.

**What would close it.** A global fit with Ee(t), Eh(t) free, a defined metric and cutoff uncertainties; corrected definitions.

## Topic 6: Kinetic fits and uncertainties

**What the paper does.** Exponential fits to traces averaged over narrow windows give τ = 0.8 ± 0.2 ps (Re), 0.9 ± 0.2, 0.7 ± 0.3 and 0.8 ± 0.4 ps (Se) (Figs. 2d, 3d).

**What standard practice requires.** Fit function, fit range, definition of ±, and tests of window choice [JCGM-type guidance, checklist P-3, P-10].

**Assessment.** Gap. None of the four is stated; all four values agree within one standard deviation, so they cannot discriminate between mechanisms; the plateau offsets are free; and the traces have no error bars (scatter ≈±1 × 10^-4).

**Claims affected.** C-06, D-04, E-03.

**What would close it.** Fit details and a global fit sharing parameters across edges, with uncertainties.

## Topic 7: Coherent-oscillation analysis

**What the paper does.** One trace averaged over 45.9–46.3 eV, a sine fit shown, an FFT (Fig. 4a, 4b).

**What standard practice requires.** Subtraction of the incoherent response, a fit with frequency, damping, phase and uncertainties using the instrument response, energy-resolved analysis, fluence dependence [C-002].

**Assessment.** Gap. The plotted fit has a ≈0.55 ps period against a stated 270 fs (F-01); the FFT has no window or noise floor; the phase (F-04) and "hole-mediated" (F-05) conclusions do not follow from one window.

**Claims affected.** F-01 to F-08, G-02.

**What would close it.** As F-01, F-04, F-05.

## Topic 8: Sample growth and characterisation

**What the paper does.** CVT growth with masses and temperatures (SI Note 1); a photograph (Fig. S1); no diffraction, composition, orientation, surface preparation or vacuum/temperature during measurement.

**What standard practice requires.** Evidence of phase purity and orientation, surface condition, and sample temperature when a polaronic material is studied [C-006].

**Assessment.** Sound for synthesis (a clear recipe); gap for characterisation and measurement conditions. The measurement temperature matters because the valence-band-edge bandwidth in this material changes by an order of magnitude between 70 and 300 K [C-006].

**Claims affected.** A-01, E-05, E-06.

**What would close it.** XRD and composition; sample temperature and surface preparation; damage check at 9 mJ/cm².

## Topic 9: Replication, independent measurements and controls

**What the paper does.** One material, one crystal piece shown; no repeated crystals, spots or scans are reported; no pump-fluence, polarization or crystal-orientation dependence; no pump-off or sub-gap control.

**What standard practice requires.** At least a fluence series and a repeat on an independent spot or crystal for results that depend on a nonlinear regime and on small amplitude modulations.

**Assessment.** Gap. The central conclusions (electron relaxation not resolved, element-specific hole transfer, phonon phase) are each drawn from one data set per edge.

**Claims affected.** E-03, E-05, F-08, G-01, G-02.

**What would close it.** Replicate scans, fluence series, a sub-gap or low-fluence control.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** A Supplementary Information is included (Notes 1–4). No data, raw spectra, BSE inputs or analysis code are offered; no availability statement.

**What standard practice requires.** Repository or stated reason; analysis described in enough detail to repeat [FAIR/reproducibility guidance, checklist P-1, P-2].

**Assessment.** Gap. The SI is helpful, but data and analysis code for SVD, fits and FFT are not available.

**Claims affected.** All quantitative ones.

**What would close it.** Deposit raw ΔOD maps and processing scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 10 |
| P-2 | Analysis detail / code | departs | Topics 4, 7, 10 |
| P-3 | Uncertainty on each quantity | departs | C-06, F-01; Topic 6 |
| P-4 | Uncertainty carried through | departs | A-02; Topic 2 |
| P-5 | Calibration, t0, IRF, fluence | departs | A-02, F-04; Topic 3 |
| P-6 | Control where effect should be absent | departs | A-01; Topic 9 |
| P-7 | Ordinary alternatives tested | departs | C-05, E-03, F-05; Topics 2, 5, 9 |
| P-8 | Every processing step described | departs | C-07, G-01; Topics 1, 4 |
| P-9 | Raw data alongside processed | departs | Topic 10 |
| P-10 | Robustness to processing choices | not enough detail to tell | C-06, F-02; Topics 4, 6 |
| P-11 | Evidence strength vs claim size | departs | E-03, E-05, G-02 |
| P-12 | Independent lines of evidence | departs | E-05, F-08, G-01; Topic 9 |
| P-13 | Conclusions match results | departs | E-07, F-07, G-02, G-03 |
| P-14 | Values beyond established limits | complies (no limit is exceeded; DFT gap differs from measured, B-01) | B-01, E-06 |
| P-15 | Same values everywhere | departs | text/caption cutoffs (C-05); 270 fs vs figure (F-01); "Ee" for Eh (SI) |
| P-16 | Numbers recomputable | complies in part | A-02 (order of magnitude recomputed), F-01 |
| P-17 | Figures show what text says | departs | C-06 (0.4 eV not in Fig. 2d), F-01, B-03 |
| P-18 | Separate panels, separate data | complies | Figs. 2a/S2c show the same data as reconstruction (stated); Figs. 2d/4a different windows |
| P-19 | Number of independent samples | not enough detail to tell | Topic 9 |
| P-20 | Effect sizes with uncertainty | departs | C-02, D-03, E-01 |
| P-21 | Analysis choices disclosed | departs | C-05, D-03, D-05; Topic 5 |
| P-22 | Scatter fits the measurement | complies in part | Fig. 4a pre-t0 scatter ≈0.7 × 10^-4; theory curves are smooth, as models |
| P-23 | (ad hoc) Phonon fit, phase, DECP vs ISRS | departs | F-01 to F-05 |
| P-24 | (ad hoc) Reflection geometry, density effects | departs | A-05, C-03, C-08; Topic 2 |
| P-25 | (ad hoc) SVD components justified | departs | C-07, C-08, G-01; Topic 4 |
| P-26 | (ad hoc) BSE vs experiment quantified | departs | C-02, D-03, D-05; Topic 5 |
| P-27 | (ad hoc) DFT vs known electronic structure | departs | B-01, B-03, E-05, E-06; Topic 8 |

## Effect on verdicts

No verdict changed.
