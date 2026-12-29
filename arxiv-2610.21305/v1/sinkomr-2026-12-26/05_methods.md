# Phase 5: Methods deep-dive

Recomputations here use values digitized from the vector drawing coordinates of the paper's own figures (pdftocairo -svg), then fitted by unweighted least squares (scipy curve_fit).

## Topic 1: Momentum profiles of the quasi-elastic peak

**What the paper does.** Gaussian on a smooth background (Figs. 2f, 3b); background form and range not given; no errors.

**What standard practice requires.** An uncertainty on centre and width, including the background choice [C-004 quotes both with errors].

**Assessment.** Gap. Cu L3 refits (44 points):

| Background | Range in abs(H) | Centre (r.l.u.) | HWHM (r.l.u.) | ξ (Å) |
|---|---|---|---|---|
| quadratic | 0.07-0.50 | 0.260 ± 0.008 | 0.045 ± 0.014 | 13.7 |
| cubic | 0.07-0.50 | 0.260 ± 0.010 | 0.045 ± 0.015 | 13.6 |
| exponential | 0.07-0.50 | 0.251 ± 0.010 | 0.037 ± 0.014 | 16.5 |
| quartic | 0.07-0.50 | 0.256 ± 0.012 | 0.037 ± 0.020 | 16.5 |
| quadratic | 0.10-0.45 | 0.258 ± 0.010 | 0.038 ± 0.017 | 16.3 |
| quartic | 0.10-0.45 | 0.263 ± 0.010 | 0.043 ± 0.024 | 14.4 |

ξ = 1/(HWHM in Å⁻¹), with 1 r.l.u. = 2π/3.85 Å = 1.63 Å⁻¹. At O K (H = 0.09-0.29), quadratic, cubic and exponential backgrounds starting at H = 0.09, 0.11 or 0.13 give HWHM 0.013-0.14 r.l.u. or do not converge to a peak near the data. From 0.13 the HWHM is 0.040-0.049 with standard errors 0.025-0.087.

**Claims affected.** B-01, B-02, B-04, C-01, C-02.

**What would close it.** Background measured or justified, errors on q and ξ, and an upper limit on a second peak.

## Topic 2: Spectral fit model

**What the paper does.** Cu L3: elastic, one phonon, two-phonon, smooth background. O K: elastic, one phonon, weak linear term. Voigt profiles with the resolution as Gaussian part (Supplement II, III).

**What standard practice requires.** Where coupling of a phonon to a charge continuum is claimed, a component or model for the continuum [C-002]; at O K, allowance for buckling and acoustic branches [C-004, C-006].

**Assessment.** Gap. Neither model has a component for the CDW fluctuations (the Cu L3 fit has only a smooth background for a weak continuum), so the excitations named in the title and abstract are never quantified, and whatever weight they carry goes into the elastic and phonon peaks. The fitted elastic lines are broader than the stated resolution: about 43 meV against 32 meV (Fig. S2a) and 34-38 meV against 22 meV (Fig. S3, all ten spectra).

**Claims affected.** A-02, B-05, D-03, D-04, D-07, D-09, D-11.

**What would close it.** A measured elastic reference, a fit including a continuum and a second low-energy mode, and parameter tables.

## Topic 3: Phonon energies and their uncertainties

**What the paper does.** Fig. 2(e) compares 30 and 300 K; Fig. 3(a) gives 12 O K energies.

**What standard practice requires.** Errors on each energy and a test that a dip is specific to the wavevector claimed.

**Assessment.** Partly sound: Cu L3 errors are plotted and Δω = 7.1 meV at 0.29 is recovered. Gaps: the 300 K minus 30 K difference is 3-7 meV throughout |H| = 0.22-0.35 (5.9 meV at 0.25); the 300 K curve also dips near 0.3; below |H| = 0.18 the 30 K fit returns 72-95 meV, far above the 300 K values, without comment; O K energies sit on a 2.0 meV grid with plotted errors near ±1 meV.

**Claims affected.** D-05, D-07, D-09.

**What would close it.** Errors including fit-model choice; the unreliable small-|H| points flagged; the O K grid explained.

## Topic 4: Sensitivity to the layers

**What the paper does.** In-plane scans at 2θ = 150°; no L dependence; Cu and O resonances.

**What standard practice requires.** A statement about inter-layer coherence needs a probe that depends on the relative phase or identity of the layers.

**Assessment.** Gap.

**Claims affected.** C-02, C-03, C-04, C-05.

**What would close it.** Layer-selective or L-resolved measurement.

## Topic 5: Sample characterization and controls

**What the paper does.** Laue pattern and magnetization; one crystal; 300 K as the warm reference.

**What standard practice requires.** A null comparison for the claimed signal.

**Assessment.** Sample characterization is sound: a sharp transition at 110 K. Energy-resolved detection is a strength over integrated scattering for separating quasi-elastic weight. The 300 K elastic profile is not shown.

**Claims affected.** A-01, B-07.

**What would close it.** The 300 K quasi-elastic profile fitted like the 30 K one.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or a statement.

**Assessment.** Gap.

**Claims affected.** None changes verdict.

**What would close it.** Deposit spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 2 |
| P-3 | Uncertainties on quantities | departs | Topics 1, 3 |
| P-4 | Calibration described | not enough detail to tell | claim A-02 |
| P-5 | Null comparison | departs | claim B-07 |
| P-6 | Alternatives tested | departs | claims C-02, D-07 |
| P-7 | Robust to fit choices | departs | Topic 1 |
| P-8 | Evidence for trilayer coherence | departs | claim C-03 |
| P-9 | Independent lines of support | complies | claims B-01, B-03; departs for C-03 |
| P-10 | Conclusions match results | departs | claims C-03, D-07, E-03 |
| P-11 | Internal consistency | departs | claim E-01; Topic 2 |
| P-12 | Features shown quantitatively | departs | claims D-04, D-08 |
| P-13 | Number of crystals and scans | departs | extraction, Methods |
| P-14 | Scatter against errors | not enough detail to tell | Topic 3 |
| P-15 | Continuum in fit model | departs | Topic 2 |
| P-16 | Other phonon branches | departs | Topic 2; claim D-09 |
| P-17 | Line widths against resolution | departs | claim A-02 |
| P-18 | Momentum range for background | departs | Topic 1; claim B-04 |

## Effect on verdicts

No verdict changed.
