# Phase 5: Methods deep-dive

Citation ids: C-002 (ref 8), C-001 (ref 21), C-018 (Kirilyuk, Kimel, Rasing, Rev. Mod. Phys. 82, 2731 (2010), record only), C-019 (ref 43, Aku-Leh et al., record only), C-020 (ref 42, Juraschek and Spaldin, record only), C-021 (Boyd, Nonlinear Optics: recalled, no identifier, unverified).

## Topic 1: Time-resolved Faraday rotation as a probe of spin magnetization

**What the paper does.** A linearly polarized, frequency-doubled probe stretched to ≈5 ps; balanced detection after a Wollaston prism; helicity of the centrifuge reversed at 26 Hz by a Pockels cell and detected with a lock-in (Fig. 2A, p. 5). Delays of 300–600 ps are used so that the pump's intensity tail and the Kerr effect have gone (p. 7).

**What standard practice requires.** A helicity-odd Faraday signal assigned to spin magnetization is checked against a spin-free sample or against an applied field, and calibrated with the Verdet constant of the sample at the probe wavelength and temperature (C-018, P-24, P-25).

**Assessment.** Gap with sound parts. The lock-in modulation and the long delay are sound and the signal is clearly helicity-odd (C-02) and not a pump-tail effect (C-06, recomputed). The assignment to spins is not tested by a spin-free crystal or an applied-field calibration, and the Verdet constant is extrapolated (p. 10). No conversion of the rotation to magnetization is given.

**Claims affected.** C-03, E-02, F-01.

**What would close it.** The same experiment on LaF3; the rotation against an applied magnetic field in the same cryostat.

## Topic 2: Centrifuge excitation and the controls on it

**What the paper does.** A 139 ps pulse with near-constant rotation frequency, tunable; two circular components of nearly equal intensity; off-resonance control at 1.96 THz; helicity reversal; power series at 350 ps (Figs. 2B, 3).

**What standard practice requires.** Controls in which the effect should vanish (off-resonance, balanced components), shown with error bars, and a frequency scan of the measured response, not only of an auxiliary observable (P-6, P-8).

**Assessment.** Gap. The Raman response is scanned over 1–7 THz (Fig. 2B), but the Faraday response is measured at two frequencies. The control at 1.96 THz has eight points, no error bars, and scatters ±3 µrad (C-01, C-08). How the OIFE of "each individual beam" was subtracted (p. 3: "after carefully subtracting the trivial optical inverse Faraday effect (OIFE) from each individual beam") is not described in the main text.

**Claims affected.** C-01, C-03, C-08, D-07.

**What would close it.** Faraday rotation against centrifuge frequency across 1–5 THz with error bars; a description of the single-beam subtraction.

## Topic 3: Time-resolved Raman and the population lifetime

**What the paper does.** Sideband intensity against delay at 1.4 K, fitted with Eq. 1 and a four-wave-mixing term (Fig. 2C; model in a supplement not supplied).

**What standard practice requires.** A long lifetime is reported with a temperature dependence and with a check that the signal is population and not another slow process (C-019, P-27).

**Assessment.** Sound for what it shows, with a gap. One trace at one temperature, a statistical error of ±7 ps, and a signal that agrees with the Faraday tail (my fits 295 and 238 ps) which together make a persuasive case; no τph(T) is shown, though D-04 and D-05 need it. The model's pump shape and fit window are not stated.

**Claims affected.** B-03, B-05, D-04, D-05.

**What would close it.** Time-resolved Raman at 10, 20 and 30 K at the energy of Fig. 4B.

## Topic 4: Magneto-Raman spectroscopy and the phonon moment

**What the paper does.** Circular-polarization-resolved Raman at 7 T, 11 K; peak positions against field (Fig. 1B) and temperature at 7 T for two samples (Fig. 4A); a moment of 0.07 and a fit to a spin-polarization law (pp. 3, 8).

**What standard practice requires.** A moment with its definition and uncertainty, field- and temperature-specific (C-020, C-014; P-28).

**Assessment.** Mostly sound. The splitting is clearly seen (0.0067 ± 0.0016 THz) and Fig. 4A is in two samples with error bars, which is good practice; the moment's definition is not stated (0.068 or 0.034), the fit function, g-factor and saturation value are inconsistent or missing in the main text (D-01).

**Claims affected.** A-01, A-02, D-01.

**What would close it.** The definition, the fit function and g, and uncertainty on the moment.

## Topic 5: Rate model for spin and phonon populations (Eq. 1–2)

**What the paper does.** A driven damped oscillator for Q(t) and a first-order paramagnetic relaxation equation with B(t) = B0 n(t), B0 free, fitted to the 300–600 ps data (p. 6).

**What standard practice requires.** Parameters constrained by data over the time range where they matter; a fit with a free amplitude does not fix a lifetime that only multiplies the amplitude (P-11).

**Assessment.** Gap. In the window shown, M(t) ∝ n(t) and τs is degenerate with B0: my refit gives equal χ² for τs up to ≈40 ps, a Δχ² of 3 at 74 ps (within 2σ) and excludes ≳100–150 ps depending on the assumed drive and τph, so it bounds τs from above only (C-04, rechecked in Phase 7). The model otherwise is a standard form, the same as in C-002, and the fitted n(t) comes from the data, not from theory, which is good practice.

**Claims affected.** B-07, C-04, B-04.

**What would close it.** Data before 300 ps or the Faraday decay after n has decayed; fit uncertainties that include the B0–τs correlation.

## Topic 6: Quantitative estimates, statistics and consistency

**What the paper does.** Error bars on Figs. 1B, 3B, 4A; none on Figs. 2C (fit error only), 3A, 4B; a Verdet constant extrapolated from susceptibility; a theory-to-experiment gap of ≈2000 in field (pp. 9–10).

**What standard practice requires.** Uncertainties on each headline number, stated pump energy and temperature for each figure (P-3, P-5, P-20 to P-23).

**Assessment.** Gap. Pump energy is missing for Figs. 3A and 4B; the same quantity at 350 ps, 1.4 K reads ≈29 µrad (Fig. 3A), ≈24 µrad (Fig. 4B) and ≈3–20 µrad (Fig. 3B at 20–49 µJ), which cannot be reconciled without the energies. The paper states plainly which sources may explain the theory gap and which numbers are order-of-magnitude, which is honest reporting; the model's amplitude is therefore not tested. The conclusion's "strong spin-phonon coupling" differs from the body (F-07). The 422 fs oscillation period is 0.8% from the static line (B-09).

**Claims affected.** C-05, D-02, E-02, E-03, F-07.

**What would close it.** Pump energy and temperature in every caption; error bars on Figs. 3A and 4B; number of crystals and repeats.

## Topic 7: Availability

**What the paper does.** Refers to Supplementary Secs. 3 and 6, Figs. S2–S4 and Table S1. The PDF has no data or code availability statement.

**What standard practice requires.** Data and analysis available or described to repeat them (P-1, P-2).

**Assessment.** Gap: a reader of the main text cannot repeat the fits, and the supplement is not part of the file reviewed.

**Claims affected.** A-04, A-05, B-09, C-07, D-02, E-01, E-03.

**What would close it.** A data-availability statement and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 5, 7; A-05, E-01 |
| P-3 | Uncertainty on headline numbers | departs | A-02, C-04, Topic 6 |
| P-4 | Uncertainty propagated | departs | A-02, E-02 |
| P-5 | Calibration (Verdet, energy, spot) | departs | Topics 1, 6; E-02 |
| P-6 | Control where effect is absent | complies | C-01, C-08; Topic 2 (with limits) |
| P-7 | Randomization or blinding | not enough detail to tell | Topic 6 |
| P-8 | Alternatives excluded by measurement | departs | C-03, D-07; Topics 1, 2 |
| P-9 | Processing steps described | departs | A-03, B-09; Topic 2 |
| P-10 | Raw and processed data shown | not enough detail to tell | Topic 3 |
| P-11 | Robustness to processing | departs | C-04; Topic 5 |
| P-12 | Evidence for tier-3 claims | departs | B-03, B-08, C-03 |
| P-13 | Independent lines of evidence | complies in part | B-03, C-03, D-04 |
| P-14 | Conclusions match results | departs | F-03, F-04, F-07 |
| P-15 | Values beyond limits | complies | B-03 (long lifetime, no limit is crossed) |
| P-16 | Same values everywhere | departs | F-07, B-09 |
| P-17 | Numbers recomputable | complies in part | A-02, C-06 (recomputed); D-01 (saturation vs curve) |
| P-18 | Figures show what text says | departs | B-01 (Fig. 2B), F-02 |
| P-19 | Separate panels show separate data | complies | C-02, C-08 (Figs. 3A, 3B, 4B read; no repeated trace seen) |
| P-20 | Number of independent samples stated | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | complies in part | C-05, D-01 |
| P-22 | Analysis choices disclosed | departs | Topic 2 (OIFE subtraction), Topic 6 |
| P-23 | Scatter consistent with measurement | complies in part | C-08; Fig. 3A fits are smooth against ≈1.5 µrad point scatter |
| P-24 | Spin origin of the Faraday signal tested | departs | C-03; Topic 1 |
| P-25 | Verdet constant at probe and temperature | departs | E-02, D-02 |
| P-26 | Power law over range with uncertainty | complies in part | C-05 |
| P-27 | Lifetime backed by T dependence | departs | B-03, D-05 |
| P-28 | Moment defined | departs | A-02 |

## Effect on verdicts

No verdict changed.
