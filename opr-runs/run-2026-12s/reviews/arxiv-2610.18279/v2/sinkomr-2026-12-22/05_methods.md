# Phase 5: methods

## Topic 1: pump-probe reflectivity and two-setup combination

**What the paper does.** Two amplifier systems cover different energies (p. 2, SM p. 2). Fluence from knife-edge spot sizes and power.

**What standard practice requires.** Cross-calibration at a shared energy; stated pulse durations at the sample (unverified judgement).

**Assessment.** Sound: spot sizes measured, pointing checked (Fig. S1), probe much smaller than pump, pump spectra measured (Fig. S2). Gap: no same-energy overlap, mid-IR durations not given, "sole difference" statement is wrong. From the 0.009-0.011 eV RMS widths, a Gaussian transform limit gives about 70-85 fs for the second setup's mid-IR pulses (calculation).

**Claims affected.** A-02, A-03, B-07.

**What would close it.** Measure 0.357 eV on both setups at equal fluence; report mid-IR durations.

## Topic 2: responsivity extraction and uncertainty

**What the paper does.** FFT peak after background subtraction; slope of a line through the origin (Fig. 2).

**What standard practice requires.** Uncertainties and a stated fit range [JCGM 100 is the card benchmark].

**Assessment.** Gap: no error bars on any amplitude or responsivity, fit range unstated, 0.358 and 0.429 eV superlinear, 0.485 eV one fluence. Sound: the same Fourier procedure throughout, raw traces and backgrounds shown.

**Claims affected.** B-06, B-08.

**What would close it.** Errors from repeated scans; slope against fit window.

## Topic 3: background subtraction and time zero

**What the paper does.** Piecewise backgrounds with continuous joins (SM pp. 5-8); time zero from the first transient maximum up to 0.429 eV, carried over to higher energies.

**What standard practice requires.** Time zero independent of the sample response (unverified judgement).

**Assessment.** Sound: the joins are specified and raw traces shown. Gap: time zero at 0.470 and 0.485 eV is not measured; the phase reading depends on it. The first-maximum convention for the other energies is itself sample dependent.

**Claims affected.** A-05, D-02, E-06, E-07.

**What would close it.** Cross-correlation at each wavelength.

## Topic 4: absorption and excitation density

**What the paper does.** Transmission on thin samples gives sub-gap absorption; literature constants above gap (SM pp. 8-12).

**Assessment.** Sound: internal reflections included; limits of the gap fit stated; penetration depth far exceeds probe depth. Gap: the sub-gap value is about ten times the literature one (stated), so sub-gap carrier densities may be overestimates; this strengthens rather than weakens the finding that carriers cannot account for the sub-gap signal (calculation on Fig. S5).

**Claims affected.** A-04, C-01, C-02.

**What would close it.** Nothing needed for the conclusions drawn above gap.

## Topic 5: DFT force model

**What the paper does.** Frozen-phonon deformation potentials, Wannier interpolation, Gaussian broadening, free scale (SM pp. 17-21).

**What standard practice requires.** Spin-orbit coupling where it shapes the bands [C-007, C-010]; comparison of the model's absorption with the measured one (unverified judgement).

**Assessment.** Sound: mesh convergence and symmetry check shown; sign convention stated; limits below gap partly stated. Gap: no spin-orbit; broadening of 0.125 eV against a sharp measured edge; no non-resonant term; no sigma sensitivity; no population dynamics; the statement that only the scale is fitted is wrong.

**Claims affected.** E-02, E-03, E-04, E-08, F-01.

**What would close it.** Spin-orbit calculation; residual-against-sigma plot; model absorption against Fig. S4-S5.

## Topic 6: controls and alternatives

**Assessment.** Gap: no control shows that the setup's sensitivity is the same at 0.470-0.485 eV as at 0.429 eV, although the whole signal drops there; no polarization, pulse-duration or phase test separates the mechanisms. The sub-gap fluence linearity is a useful check against multiphoton absorption below gap.

**Claims affected.** E-04, F-01.

**What would close it.** Interleaved 0.429 and 0.470 eV measurements with a reference sample.

## Topic 7: availability

**Assessment.** Data and scripts on request only (SM p. 21); a repository would allow the fit-window and time-zero questions to be checked. Gap.

**Claims affected.** none.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties stated | departs | Topic 2 |
| P-3 | Calibrations described | not enough detail to tell | Topics 1, 3 |
| P-4 | Phonon-specific control | departs | Topic 6; E-04 |
| P-5 | Alternatives tested | departs | C-02, F-01 |
| P-6 | Processing described | complies | Topic 3 |
| P-7 | Robustness to choices | departs | B-06, E-02 |
| P-8 | Evidence for tier-3 claims | departs | E-03, F-01 |
| P-9 | Internal consistency | departs | A-02, A-03, C-07, C-08, E-08 |
| P-10 | Scans and fit points stated | departs | Topic 2 |
| P-11 | Point selection disclosed | departs | B-06 |
| P-12 | Independent time zero | departs | Topic 3 |
| P-13 | Cross-calibrated setups | not enough detail to tell | Topic 1 |
| P-14 | Spin-orbit included | departs | Topic 5 |
| P-15 | Broadening against absorption | departs | Topic 5; E-03 |

## Effect on verdicts

No verdict changed.
