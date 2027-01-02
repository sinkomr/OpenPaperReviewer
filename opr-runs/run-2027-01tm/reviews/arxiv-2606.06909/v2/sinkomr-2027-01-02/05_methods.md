# Methods

The refits below use curve vertices taken from the vector graphics of the paper's Figs. 2 and 3, Fig. 6 and Supplement Fig. S2 (`pdftocairo -svg`), calibrated on the axis ticks. Peaks were fitted with pseudo-Voigt profiles on a linear baseline, varying the Lorentzian fraction (free, 0, 0.5, 1), adding a quadratic baseline term and changing windows; a model-free cross-correlation checked the shifts. These are the plotted data, not the raw data, and any processing applied before plotting is included.

## Topic 1: circular-polarization Raman and polarization purity

**What the paper does.** Backscattering with QWP, polarizers and a non-polarizing beamsplitter; four configurations (II B, S1). LL = RR for A modes is offered as a bias control (S3).

**What standard practice requires.** A measured extinction for each configuration, or a reference sample (unverified judgement).

**Assessment.** Gap. A(1), A(2) appear in LR/RL at about 18% of LL/RR area, and E(1) in LL/RR at about 7% of LR/RL. Reversal between faces protects the E-mode sign; the leakage changes g_ROA of E(1) only at second order. LL = RR does not constrain b_i/b_s.

**Claims affected.** A-03, A-04.

**What would close it.** Extinction values and LR/RL on an achiral reference.

## Topic 2: frequency determination of sub-linewidth splittings

**What the paper does.** Voigt fits; LR and RL recorded under identical conditions; fit errors in Table III.

**What standard practice requires.** A zero-splitting reference and repeats.

**Assessment.** Sound in design, gap in reporting. Refit results (LR − RL, cm⁻¹; median over fit choices):

| Mode | Back (Table III) | Back (refit) | Front (refit, not in paper) | Calc. |
|---|---|---|---|---|
| E(1) | — | −0.04 | +0.03 | 0 |
| T(1) | +0.3 | +0.28 | +0.30 (0.23 to 0.34) | +0.2 |
| T(2) | +0.8 | +0.81 | +0.58 (0.53 to 0.63) | +0.5 |
| T(4) | −0.4 | −0.41 | −0.69 (−0.78 to −0.60) | −0.3 |

Anti-Stokes T(1) and T(2) agree in sign; anti-Stokes T(4) is too weak to fit. The E(1) row is a strong internal null. Front and back Stokes positions differ by about 2.4 cm⁻¹ for both E(1) and T modes, showing a session-to-session zero offset that the LR/RL pairing cancels. Spectral resolution, calibration and the number of repeats are not stated.

**Claims affected.** C-01 to C-05, C-08, A-05.

**What would close it.** Statistics of Δω over the many map positions already measured for Fig. S3.

## Topic 3: surface orientation as a test

**What the paper does.** {111} front and back, and {110} (Fig. 3).

**What standard practice requires.** Null and reversal geometries.

**Assessment.** Sound, and under-used. Along [110] a spin-1 splitting Δω = αq does not vanish: with the class-23 T tensors, each circular channel weights the helicity +1 and −1 branches 9:1, so the expected LR − RL is 0.8 of the {111} value, with the same sign, while the E(1) intensity asymmetry is exactly zero (calculation made for this review; assumes the linear isotropic term of [C-001], electric dipole, negligible mode mixing). The refit of Fig. 3 gives E(1) g = +0.03 and T(2) LR − RL = +0.55 cm⁻¹ against 0.46–0.65 expected. T(1) sits on the E(1) wing (+0.20, range −0.21 to +0.31) and T(4) is too weak. This is an independent check of the chirality interpretation that the paper does not use.

**Claims affected.** B-06, C-07.

**What would close it.** Report Δω on {110} and compare with 0.8 × the {111} value.

## Topic 4: intensity extraction

**What the paper does.** Integrated Voigt areas for g_ROA (Eq. 1).

**What standard practice requires.** Uncertainty and baseline stated.

**Assessment.** Sound for E(1), a strong isolated peak (values reproduce to about 0.1). Weak-peak and blended-peak areas depend on line shape: T-mode g values move by up to 0.5 with fit choice, and T(3)+E(2) cannot be decomposed.

**Claims affected.** B-01, B-02.

**What would close it.** Quoted uncertainties and a stated E(2) treatment.

## Topic 5: resonant Raman calculation

**What the paper does.** PBE, no spin-orbit, one scattering channel (electron in the conduction band), γ = 0.05 eV, 40³ grid (S2).

**What standard practice requires.** Convergence tests and comparison at the laser energies [C-006].

**Assessment.** Gap. At 1.58 eV the calculated E(1) g is about 0.34 against 1.2–1.3 measured; 1.96 eV is not computed; no convergence test; hole scattering omitted. Phonon frequencies agree within 6 cm⁻¹, which is sound.

**Claims affected.** E-01, E-02.

**What would close it.** Converged all-channel calculation at 1.58 and 1.96 eV.

## Topic 6: samples and availability

**What the paper does.** One L-CoSi crystal; handedness by x-ray; no data or code statement.

**What standard practice requires.** Data availability; for a chirality claim, ideally the other enantiomer [C-009].

**Assessment.** Gap in availability; R-CoSi is an optional control given the symmetry argument.

**Claims affected.** C-07, F-01.

**What would close it.** Deposit raw spectra; measure R-CoSi.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties cover reproducibility | departs | C-02; Topic 2 |
| P-3 | calibration described | departs | Topics 1, 2 |
| P-4 | nulls present | complies | B-06, C-04; Topic 3 |
| P-5 | ordinary alternatives excluded | complies for headline signs | B-04, C-01, A-03 |
| P-6 | fit choices and robustness | not enough detail to tell | Topic 4 |
| P-7 | conclusions match scope | departs | B-01, E-02 |
| P-8 | internal agreement | departs | A-04 |
| P-9 | repeats stated | departs | C-02 |
| P-10 | polarization purity | departs | A-04; Topic 1 |
| P-11 | reversal test of chirality | complies in part (faces, not enantiomer) | C-05, C-07 |
| P-12 | zero-splitting reference | complies in the data, not quoted | C-04; Topic 2 |
| P-13 | theory at experimental energies | departs | E-02; Topic 5 |

## Effect on verdicts

No verdict changed.
