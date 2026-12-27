# Phase 5: Methods deep-dive

## Topic 1: Self-referenced two-reflection chirped-pulse diffraction

**What the paper does.** One spectral window diffracts into (222) and (220) on one detector; the delay is set by the central electron energy (pp. 4-5, Fig. 2).

**What standard practice requires.** A common probe for signal and reference, and a scan in which the pumping part of the pulse is absent.

**Assessment.** Sound idea, gap in controls. Common-mode intensity jitter cancels, and because the diffracting energy and crystal angle are fixed, static geometry effects do not move with delay. But delay and central electron energy are one and the same knob: everything that changes with the setting is read as time dependence, and attenuation (which changes dose alone) leaves the early fall unchanged.

**Claims affected.** D-01, D-02, B-03, B-06.

**What would close it.** The same setting scan with no preceding dose (monochromatised or unchirped beam), and I220 and I222 shown separately for all fluences.

## Topic 2: Time axis, intensity profile and resolution

**What the paper does.** Time from a streaked electron image at 5.58 GeV scaled to 4.32 GeV, 5 % assigned; time zero from the spectrum edge above noise, 2 fs; intensity taken linear in time (pp. 21-22, 26).

**What standard practice requires.** A measured time map at the working point, a resolution function, and fluence integrated from the measured profile. A published all-X-ray transient-grating fit includes a resolution width [C-006].

**Assessment.** Gap. Fig. 3 shows a convex time profile and curved chirp, and a trace 20-33 fs wide at fixed energy; no resolution is quoted or convolved. Time zero defined by the highest energy above a noise floor depends on that floor.

**Claims affected.** B-01, B-04, C-03, C-05.

**What would close it.** Publish t(E), dN/dt and the resolution; refit.

## Topic 3: Dose and fluence

**What the paper does.** Six attenuation settings; F_end from the incident photon number and a 10 × 10 µm² spot measured by fluorescence; damage threshold cross-check (pp. 22-23).

**What standard practice requires.** Incident energy, spot size, incidence angle and absorption length stated, with uncertainties.

**Assessment.** Largely sound at the order-of-magnitude level: the dose per atom at 0.22 nJ/µm² and the threshold cross-check (0.58 against 0.65 eV/atom) are consistent. The way F_end was computed for each setting is not given; 3.8×10^8 photons at 6 keV over 100 µm² is about 3.6 nJ/µm² for the whole pulse against F_end = 1.2 nJ/µm² to 125 fs, which fits if only about a third arrives by then. No uncertainties on fluence.

**Claims affected.** D-03.

**What would close it.** A table of pulse energy, transmission, fraction before 125 fs and F_end.

## Topic 4: Data reduction at low counts

**What the paper does.** Local background subtraction, a half-photon pixel threshold, a 0.29 MeV hysteresis shift, different Al foils on the two reflections, ratio of means over 500 shots (pp. 23-24).

**What standard practice requires.** Stated parameters and a test that results survive reasonable changes; raw data available.

**Assessment.** Gap, size unknown. I220 is under 100 counts per shot at the first setting and I222 a few counts, so background and threshold choices matter most where the fast fall is seen; no variation is shown. R0 ≈ 6 % also sits below a rough estimate of about 10-15 % from the 2.88×10^-3 rocking-curve ratio and the foils (tabulated Al attenuation recalled, not opened); the paper says only relative changes matter.

**Claims affected.** D-01, C-01.

**What would close it.** Background and threshold variations, and dark or off-Bragg runs at each setting.

## Topic 5: Global fit and statistics

**What the paper does.** Seven parameters, 228 points, timing error folded into weights, errors scaled by √χ²ν (p. 27, Table S1).

**What standard practice requires.** Goodness of fit, parameter correlations, alternative models and systematic errors.

**Assessment.** Partly sound: weighting, scaling and residuals are shown. Reduced χ² of 2.27 indicates missing error or model terms; a 5 % scale error is correlated, not per point; no correlations or alternative forms. The suppression has no fluence dependence by construction.

**Claims affected.** C-03, C-04, D-07, D-08.

**What would close it.** Fits with fluence-dependent ΔR0, measured time profile and resolution; correlation matrix.

## Topic 6: Availability

**What the paper does.** Data DOI (ref. 49); no code statement.

**What standard practice requires.** Data and analysis code or an equivalent description.

**Assessment.** Cannot be judged: the deposit is unreachable here.

**Claims affected.** B-07.

**What would close it.** Open the record; deposit shot-level data and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | B-07; Topic 6 |
| P-2 | Uncertainties and their propagation | departs | C-03; Topic 5 |
| P-3 | Time and dose calibration described | departs | B-01; Topics 2, 3 |
| P-4 | Null measurement without dose | departs | D-01; Topic 1 |
| P-5 | Alternatives tested by measurement | departs | D-01, D-07 |
| P-6 | Processing steps and robustness | departs | B-03; Topic 4 |
| P-7 | Evidence proportionate to claims | departs | E-01, E-02 |
| P-8 | Conclusions matched to results | departs | E-01, E-05 |
| P-9 | Values against physical limits | departs | D-01 |
| P-10 | Internal consistency and recomputation | departs | B-04; abstract differs from listing |
| P-11 | Sample size and fit statistics | departs | C-04; one crystal, 500 shots per point |
| P-12 | Chirp map and intensity ramp | departs | B-04; Topic 2 |
| P-13 | Instrument response deconvolved | departs | B-01, C-03 |
| P-14 | Effect scales with dose | departs | D-01 |
| P-15 | Enough excited electrons | departs | D-01, D-02 |
| P-16 | Phonon symmetry and significance | departs | D-07, D-08 |

## Effect on verdicts

No verdict changed.
