# Phase 5: Methods deep-dive

## Topic 1: time-resolved ARPES and time resolution

**What the paper does.** 6.2 eV probe, 1.55 eV pump of 210 fs, total resolution better than 300 fs (p. 2). Residual band motion is Fourier transformed (Figs. 2–4).

**What standard practice requires.** State the response function and, for periods close to it, the amplitude attenuation; the instrument paper gives about 280 fs [C-006].

**Assessment.** Gap. At 3.1 THz a 280 fs Gaussian response keeps about 7 % of the amplitude (calculation in B-02). The peak remains observable, and ratios at one frequency under one response are unaffected, but amplitudes at different frequencies are not comparable.

**Claims affected.** B-02 (caveat only).

**What would close it.** Measured cross-correlation and a statement on attenuation.

## Topic 2: fitting, background removal and Fourier analysis

**What the paper does.** Lorentzian MDC fits, a linear-dispersion window, a rise-and-decay fit (in the SM), residual times velocity, PSD, RSS over a chosen window (pp. 3–4). The raw dispersion, fit and residuals are shown for β, which is sound practice.

**What standard practice requires.** Delay range and step, window function, normalization and window choice stated; equal grids for compared spectra.

**Assessment.** Gap. The PSD grids are 0.25 THz (Figs. 2e, 3b), 0.333 THz (Fig. 3c), 0.294 THz (Fig. 4b) and 0.263 THz (Fig. 4d), so delay windows of about 4.0, 3.0, 3.4 and 3.8 ps; none is stated. Windows for the two ratios differ. γ and α traces and fits are not shown.

**Claims affected.** C-02, C-03, E-02, E-03.

**What would close it.** All residual traces, the analysis parameters and ratios for several windows.

## Topic 3: uncertainty, noise and replication

**What the paper does.** Two ratios carry ± values; no origin is given. No number of runs, samples or spots.

**What standard practice requires.** A stated noise floor and repeat scatter for spectral amplitudes.

**Assessment.** Gap. The denominators of both ratios are at the noise level of their spectra. The repeated appearance of the β peak at two fluences is a real strength.

**Claims affected.** C-02, C-03, C-04, E-02, E-03, E-06.

**What would close it.** Repeat runs, errors on PSD amplitudes, upper limits where no peak is seen.

## Topic 4: controls and mode identification

**What the paper does.** A 70 K run for the CsV3Sb5 β band (Fig. 2d,e), and comparison with Raman and reflectivity frequencies.

**What standard practice requires.** Temperature points that bracket competing onsets; here about 60 K as reported in [C-004].

**Assessment.** The 70 K control is sound and the persistence of the 1.3 THz peak shows the signal chain still works there. It does not separate amplitude-mode damping from an onset near 60 K. KV3Sb5 has no temperature control.

**Claims affected.** B-05.

**What would close it.** A temperature series.

## Topic 5: frozen-phonon calculation

**What the paper does.** Frozen A1g distortion on the CDW structure; shifts read at highlighted points (Fig. 3d); settings in the SM.

**What standard practice requires.** Stated displacement amplitude and structure (CDW stacking changes the mode spectrum [C-005]) and shifts at the measured momenta and energies.

**Assessment.** Gap. Evaluation energies differ from the measured window; α and β inset labels are ten times too large; amplitude and settings unavailable. The inset offsets do reproduce all three quoted ratios once corrected.

**Claims affected.** C-05, C-06.

**What would close it.** Shift-versus-energy curves and the SM.

## Topic 6: availability and supplementary material

**What the paper does.** No data or code statement; SM referred to but not posted.

**What standard practice requires.** Data for the main results in a repository; SM available with the preprint.

**Assessment.** Gap.

**Claims affected.** D-02, E-04, E-05.

**What would close it.** Posting SM and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | supplementary material | departs | Topic 6 |
| P-3 | ratio uncertainties | departs | C-02, C-03 |
| P-4 | effect-absent comparison | complies (α, γ, 70 K) in CsV3Sb5 only | Topic 4 |
| P-5 | alternatives measured | departs | B-05 |
| P-6 | processing described, robust | not enough detail to tell | Topic 2 |
| P-7 | conclusions match results | departs | F-01, F-02 |
| P-8 | internal agreement | departs | C-06 |
| P-9 | separate panels separate data | complies (β in Figs. 2e and 3b is the same run, shown as such by equal values) | Topic 2 |
| P-10 | number of runs stated | departs | Topic 3 |
| P-11 | windows disclosed, fixed | departs | C-03 |
| P-12 | peaks against noise floor | departs | Topic 3 |
| P-13 | time resolution | departs | Topic 1 |
| P-14 | equal bins and windows | departs | Topic 2, E-02 |
| P-15 | matched excitation and analysis | not enough detail to tell | C-04, E-06 |
| P-16 | temperature sampling | departs | B-05 |
| P-17 | DFT energy matches measurement | departs | C-05 |
| P-18 | frozen amplitude and settings | not enough detail to tell | C-05 |
| P-19 | plotted shifts give ratios | complies after label correction | C-05, C-06 |

## Effect on verdicts

No verdict changed.
