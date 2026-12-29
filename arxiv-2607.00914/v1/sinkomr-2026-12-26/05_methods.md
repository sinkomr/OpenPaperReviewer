# Phase 5: Methods

## Topic 1: Isolation of the near-field signal

**What the paper does.** Detects V_PV at the tapping frequency Ω ≈ 60 kHz with a 3–100 kHz band-pass (pp.3, 9).

**What standard practice requires.** Demodulation at 2Ω or higher, or approach curves, to remove far-field signal [C-001, C-003]; first-harmonic data can carry far-field contributions [C-002].

**Assessment.** Gap. The off-strip signal is about −0.6 µV (Fig. 1d), about equal to the strip-centre level and so consistent with a constant offset, but no control shows which part of the position-dependent V_PV is local.

**Claims affected.** B-02, F-01.

**What would close it.** nΩ data, approach curves at edge, peak and substrate, and a beam-off scan.

## Topic 2: Zero level, background and sign

**What the paper does.** Plots signed V_PV; subtracts the off-strip average for Fig. 4d only (p.6). Fig. 2a shows an abrupt change of noise and background at about 420 µA; Fig. 4a shows much larger pixel noise below the switching current than above it.

**What standard practice requires.** A stated phase reference, zero and acquisition settings.

**Assessment.** Gap. Neither the sign convention, the offset nor the change at 420 µA is explained. Widths and relative amplitudes of the Fig. 2 peak are unaffected to first order; the edge profile and absolute values may be.

**Claims affected.** B-02, C-03, D-01.

**What would close it.** Lock-in X and Y channels, settings, and any range changes.

## Topic 3: Features, averaging and fits

**What the paper does.** Averages line scans over chosen current windows, shifts trace and retrace by 1 µm, fits Gaussians, computes an ACF.

**What standard practice requires.** Stated fit models and error meaning; repeat maps; scan-to-scan correlation.

**Assessment.** Sound for the Fig. 2 peak, which is strong, stable in position over 15 currents and about five times the scatter. Gap for the Fig. 3 peaks (about twice the scatter; choice of shift, detrending and fit constraints unstated). Window averaging in current is reasonable.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Independent repeat maps and the analysis code.

## Topic 4: Transport comparison

**What the paper does.** V_PV(I) against far-field dV/dI at three temperatures with the tip retracted.

**What standard practice requires.** Transport under the same illumination and tip state, which is done for illumination; identification of the dissipation regime for a vortex interpretation.

**Assessment.** Sound as a correlation. Gap as mechanism evidence: a bolometric response follows the same curve [C-007]. R_N read from Fig. 4c (≈1.75 kΩ) is about 10 % above ρn L/(w d) = 1.006×10⁻⁵ Ω·m × 10⁻³ m / (2×10⁻⁵ m × 3.2×10⁻⁷ m) = 1.57 kΩ, within what geometry and reading allow.

**Claims affected.** E-01, E-02, E-08.

**What would close it.** Field, power and polarity dependence.

## Topic 5: TDGL simulation

**What the paper does.** 2D generalized TDGL with a static hot spot and one defect (p.9).

**What standard practice requires.** Self-consistent units, parameters linked to the sample, controls inside the model.

**Assessment.** Sound: hot-spot and defect sizes (196, 118 nm) are in proportion to the experiment. Gap: current densities and |ψ| scale do not fit the stated equation (E-05); width ratio misstated (E-06); no no-defect or thermal-only run; a 2D model for a 320 nm film is not discussed.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** Input files, unit definitions, control runs.

## Topic 6: Sample, availability and presentation

**What the paper does.** One device; SEM, XRD and EDX in a supplement; no data or code statement.

**What standard practice requires.** Data availability and a second device for generality.

**Assessment.** Gap: supplement and data not available; one device. Presentation errors: the Fig. 3a colour-bar labels run from +1 (blue) to −1 (red), opposite to Figs. 2a and 4a and to the sign in Fig. 3b; the Fig. 3 caption swaps panels c and d; ref. 23 author name is misspelt; ref. 14 (mid-infrared) is cited for the THz technique.

**Claims affected.** A-03, F-05.

**What would close it.** Publish the supplement and data; correct labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties | not enough detail to tell | C-02, C-06 |
| P-3 | zero and calibration | departs | Topic 2 |
| P-4 | null control | departs | Topic 1; B-02 |
| P-5 | alternatives measured | departs | E-02 |
| P-6 | processing described | departs | Topic 3 |
| P-7 | independent evidence | departs | E-03, F-01 |
| P-8 | conclusions matched | departs | E-03, E-08, F-01 |
| P-9 | consistency | departs | A-04, B-04, E-06; Topic 6 |
| P-10 | panels and labels | departs | Topic 6 |
| P-11 | repeats and scatter | departs | C-04, C-08, D-01 |
| P-12 | higher-harmonic detection | departs | Topic 1 |
| P-13 | resolution measurement | departs | B-03, B-05 |
| P-14 | bolometric separation | departs | E-02 |
| P-15 | simulation consistency | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
