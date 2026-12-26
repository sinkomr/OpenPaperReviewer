# Phase 5: Methods deep-dive

## Topic 1: TRARPES energy reference under pumping

**What the paper does.** Aligns energies with a Fermi-Dirac cutoff: negative delays fitted, all positive delays given the 25 ps offset (Supp. I). Fig. 3(c) and S4 subtract or compare against −5 ps.

**What standard practice requires.** A reference fixed independently of the effect studied, and a negative-delay spectrum shown to equal the unpumped one. This is unverified judgement (P-8); no outside benchmark was opened.

**Assessment.** Gap. The reason for the alignment is stated openly, which is sound. The −5 ps spectra change shape with fluence (claim D-01) and no unpumped spectrum is shown. The alignment of Figs. 2 and 3(a) is not described.

**Claims affected.** A-01, D-01, D-02, E-04.

**What would close it.** Pump-blocked spectra interleaved with fluence steps; a reference metal or core level.

## Topic 2: EDC fitting and the gap

**What the paper does.** Lorentzian fits, two peaks below Fc and one above (Figs. 2, 3); S6 and S7 vary the momentum window.

**What standard practice requires.** A stated model (background, Fermi function, resolution) and an objective rule for the number of components (P-4, P-9; unverified judgement).

**Assessment.** Gap for the model; sound for the window test, which shows the behaviour does not depend on the momentum window.

**Claims affected.** B-01, B-02, B-05.

**What would close it.** Fit formula, amplitudes and uncertainties of both peaks, and one- versus two-peak comparison.

## Topic 3: Coherent-phonon analysis

**What the paper does.** FFT and damped-cosine fits with full and truncated windows (Supp. II).

**What standard practice requires.** Cross-checks of window and method (P-4).

**Assessment.** Sound in the main: frequencies agree across three analyses and match 4Hb Raman data [C-004]; the equations S1–S4 are consistent with one another (FWHM = 1/(πτ)). Gap: damping and amplitude differ between windows (C-08), and fit phases are not reported.

**Claims affected.** C-04, C-05, C-07, C-08.

**What would close it.** A table of fit parameters.

## Topic 4: Relaxation-time fits

**What the paper does.** One- and two-component exponentials to 20 ps (Fig. 4(d,e)).

**What standard practice requires.** A delay range comparable to or longer than the fitted time, and a stated model with offset (P-12; unverified judgement).

**Assessment.** Gap: τslow of 40–70 ps from 20 ps of data; formula not given.

**Claims affected.** D-05, D-06, E-01.

**What would close it.** Longer delays.

## Topic 5: Controls for a long-lived state

**What the paper does.** Low-fluence data serve as an internal comparison; a bulk 1T-TaS2 write test (S10) addresses heating.

**What standard practice requires.** A test of cumulative and transient heating under the measurement's own conditions (P-11). Maklar et al. choose temperature and repetition rate so the sample relaxes between pulses [C-006].

**Assessment.** Gap: S10 is read with the pump blocked; no repetition-rate or temperature series on 4Hb.

**Claims affected.** D-02, E-01, E-03.

**What would close it.** Repetition-rate series; temperature-dependent equilibrium spectra for comparison.

## Topic 6: Fluence calibration and equilibrium instrumentation

**What the paper does.** Elliptical Gaussian peak fluence with cos 50° projection (S III, eqs. S5–S7).

**What standard practice requires.** Stated beam sizes, angle and uncertainty (P-2).

**Assessment.** Sound: the formula is correct for the stated definitions and the <5% uncertainty recomputes to about 4.2%. The probe (20 µm) is small against the pump (80 µm), which limits fluence variation across the probed area. The quoted 0.26 meV resolution and "resolution-limited" peak do not match Fig. 1(d) (A-04).

**Claims affected.** E-08, A-04.

**What would close it.** Resolution test for the 7 eV setup.

## Topic 7: Samples, replication and availability

**What the paper does.** Crystals grown by vapor transport, cleaved in situ.

**What standard practice requires.** Number of crystals and cleaves, repeat measurements, data availability (P-1, P-7).

**Assessment.** Gap: no number of samples or cleaves; S III says there is no statistically meaningful sample-to-sample distribution of Fc; no data or code statement.

**Claims affected.** B-02, D-06.

**What would close it.** State replication and deposit EDCs and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | B-02, D-06; Topic 6 |
| P-3 | Controls and tested alternatives | departs | E-01, E-03; Topic 5 |
| P-4 | Processing described and robust | not enough detail to tell | Topics 2, 3 |
| P-5 | Conclusions matched to evidence | departs | D-02, E-02 |
| P-6 | Consistent values across paper | departs | B-02, D-06, A-04 |
| P-7 | Independent samples stated | departs | Topic 7 |
| P-8 | Energy and negative-delay reference | departs | D-01; Topic 1 |
| P-9 | Gap closing versus loss of weight | departs | B-01 |
| P-10 | Electronic versus lattice timescale | not enough detail to tell | C-02 |
| P-11 | Long-lived state versus heating | departs | D-02, E-03; Topic 5 |
| P-12 | Lifetime constrained by delay range | departs | D-06; Topic 4 |

## Effect on verdicts

No verdict changed.
