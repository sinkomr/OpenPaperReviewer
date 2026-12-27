# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterisation

**What the paper does.** An exfoliated top layer is transferred onto H-intercalated QFMLG on SiC, rinsed and annealed (p. 5); the twist angle is read from a constant-energy map (Fig. 6) and the doping from linear-band fits (p. 2). Target 10°, measured 9 ± 1°.

**What standard practice requires.** An independently determined twist angle and a documented doping; a reference region of the same substrate. The paper has both (bare QFMLG in Fig. 3c and Fig. 13).

**Assessment.** Sound for the angle; gap for the doping (fits not shown, A-02, A-03), and the k_F used in the model does not match the Dirac energies (A-07).

**Claims affected.** A-02, A-03, A-07, D-07.

**What would close it.** The Dirac-point fits with uncertainties and one consistent set of k_F and v_F.

## Topic 2: TR-ARPES difference spectroscopy of the in-gap feature

**What the paper does.** Difference spectra against Δt = −250 fs; boxes in Fig. 2a; τ from Fig. 2d, width from one MDC (Fig. 2e).

**What standard practice requires.** Raw spectra, box definitions, a measured time-zero cross-correlation, and tests that vary the pump (fluence, energy, polarisation) and the k-position, to distinguish a bound state from nearby populations (P-5, P-8, P-21, P-22). Benchmark [20] (C-004).

**Assessment.** Gap. The observation (B-01) is visible and the time resolution is stated. The boxes, uncertainties, k-axis calibration, the offset of the MDC centre and any fluence dependence are missing, and no raw spectra at m are shown.

**Claims affected.** B-01, B-05, B-06, B-07, B-08, B-09, C-01 to C-04.

**What would close it.** A fluence and pump-energy series; a k–E map at 0.25 eV across K_b–m–K_t; line-shape fits with uncertainties.

## Topic 3: Alternative populations and the thermal tail

**What the paper does.** Argues for the exciton from four consistencies. Does not compare the X_A and C decays with the occupation tail of the measured T_e(t), though both are in the paper.

**What standard practice requires.** Excluding the ordinary explanation (hot-carrier tail and momentum broadening) by measurement (P-7, P-22).

**Assessment.** Gap (see C-02, C-04). My estimate gives a similar time scale for the bottom-layer T_e and a shorter one for the top-layer T_e; the estimate assumes constant spectral weight and is not a test.

**Claims affected.** C-01 to C-04, B-09, E-01.

**What would close it.** The predicted tail alongside the X_A data, and a measured k-dependence.

## Topic 4: Layer-resolved electron-temperature extraction

**What the paper does.** Fermi-edge fits to momentum-integrated EDCs from ROIs of equal size at K_t and K_b (p. 6); background by the MDC minimum; a second, finite-slit model; the pre-t0 EDC fixes σ_E, a and b.

**What standard practice requires.** A method that treats the unknown E_F and the broadening (benchmark [31], C-003) and shows its sensitivity (P-23).

**Assessment.** Sound for the layer ordering: both models give a 900 K difference and a ratio of 1.46–1.52. Gap for absolute values: they differ by 15–20% between models, and χ² at the peak is 4 times the pre-pump value (Fig. 9b). The layer of Figs. 9 and 10 is not stated.

**Claims affected.** D-02, D-03.

**What would close it.** A quoted model systematic and the layer labels.

## Topic 5: Three-temperature-model fits

**What the paper does.** One 3TM per layer with six free parameters and no interlayer term; parameters "strongly correlated"; no uncertainties.

**What standard practice requires.** Fitted parameters with uncertainties, or a statement of the profile of the fit quality (P-24), and dimensionally consistent inputs (P-25). Benchmark [30] (unverified, C-005).

**Assessment.** Gap: the equality of the cooling parameters (D-04, D-09) is judged from numbers without uncertainties; β's units conflict with the stated fluence by 10^4 (E-04); k_F inconsistent (A-07).

**Claims affected.** D-04, D-06, D-09, D-10, E-04, E-05.

**What would close it.** Parameter uncertainties and corrected units; a fit with an interlayer term.

## Topic 6: Controls and the reference region

**What the paper does.** Records bare QFMLG TR-ARPES (Fig. 3c, 11, 13) with a similar 3TM treatment; mentions it as reference only qualitatively.

**What standard practice requires.** The reference should enter the argument it is meant to inform (P-6).

**Assessment.** Gap. Its peak T_e is close to the bottom layer's (≈ 2400 vs 2500 K, simple model; ≈ 2500 vs 2850 K, finite slit), which bears directly on D-06, but this is not discussed. No equal-doping bilayer, no second island, no fluence series.

**Claims affected.** D-05, D-06, D-08, E-02.

**What would close it.** Discussing the QFMLG peak and adding an equal-doping or field-reversed control.

## Topic 7: Statistics and replication

**What the paper does.** One island; one fluence; fit errors on T_e; no repeat measurements.

**What standard practice requires.** The number of independent samples and the basis for it (P-18).

**Assessment.** Gap: single island and single dataset for both headline results; not stated as such.

**Claims affected.** B-01, C-01 to C-03, D-03, D-06, E-02.

**What would close it.** A second island and a second twist angle.

## Topic 8: Availability

**What the paper does.** No data or code statement; the Appendix describes the T_e analysis and the 3TM in useful detail, but not the Fig. 2 analysis.

**Assessment.** Gap (P-1).

**Claims affected.** none directly.

**What would close it.** Deposition of the spectra and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data/code availability | departs | Topic 8 |
| P-2 | Uncertainty on headline values | departs | A-03, B-05, B-07, B-08; Topic 2 |
| P-3 | Uncertainty carried through | departs | A-03, A-04, D-07; Topic 1 |
| P-4 | Calibration (k, E, time zero) | not enough detail to tell | B-03, B-06; Topic 2 |
| P-5 | A control where X_A should be absent | departs | B-06, C-01; Topic 2 |
| P-6 | Reference where layers behave equally | departs | D-05, D-06; Topic 6 |
| P-7 | Alternatives tested by measurement | departs | C-01, C-02, C-04, D-06; Topic 3 |
| P-8 | Processing steps described | complies in part | A-02, B-01; Topics 2, 4 |
| P-9 | Robustness to processing choices | complies in part | D-02; Topic 4 |
| P-10 | Evidence proportionate to tier-3 claims | departs | C-01 to C-03, D-06, D-08 |
| P-11 | Independent lines of evidence | departs | C-01, C-02, D-06 |
| P-12 | Conclusions matched to results | departs | C-03, E-01, E-02 |
| P-13 | Values beyond established limits | complies | C-04 (no value beyond a known limit) |
| P-14 | Same values everywhere | departs | A-03, A-07 |
| P-15 | Derived numbers recomputable | complies in part | A-04, D-07, E-03 agree; E-04 does not |
| P-16 | Figures show what the text says | complies in part | B-03, B-04; Fig. 9 and 10 lack layer labels |
| P-17 | Separate measurements show different data | complies | Fig. 4, 11, 13 differ in detail; Fig. 4 vs 11 are the same data analysed two ways, which the paper says |
| P-18 | Independent samples stated | departs | Topic 7 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Fig. 2 boxes; Topic 2 |
| P-20 | Scatter fits measurement noise | complies | B-08, D-04, E-05 (no excess smoothness found in Fig. 2d, 4, 13) |
| P-21 | Exciton photoemission benchmark | departs | B-05, B-07, C-02 |
| P-22 | In-gap signal distinguished from hot-carrier tail | departs | B-06, C-02, C-04 |
| P-23 | T_e extraction sensitivity | complies in part | D-02; Topic 4 |
| P-24 | 3TM parameter uncertainties | departs | D-04, D-09; Topic 5 |
| P-25 | 3TM inputs dimensionally consistent | departs | E-04 |

## Effect on verdicts

No verdict changed in Phases 1 to 6. In Phase 7 the severity of B-05 was lowered from Major to Minor (see 07_verification.md); no verdict changed.
