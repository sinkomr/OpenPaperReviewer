# Methods deep-dive

## Topic 1: single-shot polarization statistics

**What the paper does.** 1 ms pulses at 10 Hz, full Stokes per shot, 100 shots per pump polarization in Fig. 2a (pp. 2–3).

**What standard practice requires.** State detector, integration, calibration and noise floor; give shots per point everywhere.

**Assessment.** Sound in design: per-shot detection separates random selection from an average that looks unpolarized. Gap: no calibration or noise floor, and no shot number for Figs. 2b, 3, 4.

**Claims affected.** B-01, E-01, E-05.

**What would close it.** Calibration and unpolarized-reference data.

## Topic 2: bimodality measure

**What the paper does.** Hartigan dip [C-008] as a colour map (Figs. 1e, 3a).

**What standard practice requires.** Compare with the null distribution for the sample size.

**Assessment.** Gap. Monte Carlo for this review, n = 100: 95th percentile of the dip for uniform samples 0.051, 99th 0.059. Values near the bottom of the colour scale are noise; for two sharp peaks dip ≈ min(p, 1 − p)/2, so 0.2 means about 40:60 or closer. "BC" on Fig. 1e is unexplained.

**Claims affected.** B-05, D-02.

**What would close it.** Significance contours.

## Topic 3: two datasets, one scan line

**What the paper does.** Fig. 2b fixes one ellipticity per field and scans power; Figs. 1e and 3 map ellipticity and power.

**What standard practice requires.** Boundaries of a two-dimensional region taken from two-dimensional data, referred to a stated threshold.

**Assessment.** Gap. Windows differ between Fig. 1e and Fig. 2b; the balance point moves with power; Pth is not defined; Fig. 3 x axes are labelled −0.1 at both ends and power ticks repeat. The right-hand label is read here as +0.1, which Fig. 2a supports.

**Claims affected.** B-04, D-02, D-03, G-05.

**What would close it.** Corrected axes, a definition of Pth and maps at 1 and 1.25 T.

## Topic 4: averaging time

**What the paper does.** Experiment integrates 1 ms; model 200 ns (p. 4); trajectories 6–20 ns.

**What standard practice requires.** Model and experiment averaged over comparable times, or a switching-rate argument linking them [C-002].

**Assessment.** Gap. A shot keeps a definite sign only if the flip rate is well below 1 per ms; a 200 ns run tests only rates above about 5×10⁶ s⁻¹.

**Claims affected.** E-02, E-04, F-02, F-04.

**What would close it.** Simulated flip rate against power extrapolated to 1 ms, or time-resolved data.

## Topic 5: mechanism

**What the paper does.** Infers reservoir compensation from the model (p. 4).

**What standard practice requires.** Measure the quantity said to be compensated, or show each bias term in the model.

**Assessment.** Gap. No reservoir or condensate Zeeman measurement; the pump's share of the reservoir term in Eq. (1) has the same sign as the Zeeman term (C-05). The exciton diamagnetic and Zeeman calibration (Fig. 1b,c) is a sound step.

**Claims affected.** C-02, C-04, C-05.

**What would close it.** Polarization-resolved reservoir emission; condensate splitting against field.

## Topic 6: availability

**What the paper does.** No data or code statement; supplement referred to but not posted.

**What standard practice requires.** Data, code and supplement accessible.

**Assessment.** Gap.

**Claims affected.** F-01, F-04.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code and analysis detail | departs | Topic 6; F-01 |
| P-3 | Uncertainties stated | departs | A-03; C-01 |
| P-4 | Uncertainties propagated | departs | Topic 3 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Null or control setting | not enough detail to tell | B = 0 control present; D-03 |
| P-7 | Drift and selection protection | not enough detail to tell | D-01 |
| P-8 | Alternatives tested | departs | Topic 5; E-02 |
| P-9 | Processing described | not enough detail to tell | Topic 3 |
| P-10 | Unprocessed data shown | complies | distributions in Fig. 2; E-05 asks for Sx, Sy |
| P-11 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-12 | Evidence proportional | departs | C-04 |
| P-13 | Independent evidence | departs | one technique; E-02 |
| P-14 | Conclusions matched | departs | G-05 |
| P-15 | Values beyond limits | complies | ρ0 ≥ abs(ρc) holds where checked in Fig. 2c |
| P-16 | Same values everywhere | departs | B-04; D-02 |
| P-17 | Numbers recomputable | complies | A-03; C-02 |
| P-18 | Figures match text | departs | E-05; Topic 3 |
| P-19 | Separate data separate | complies | Fig. 2c declared as replot of 2b |
| P-20 | Sample size stated | departs | Topic 1 |
| P-21 | Effect sizes | complies | dip value plotted; Topic 2 |
| P-22 | Analysis choices disclosed | departs | D-02 |
| P-23 | Scatter plausible | complies | noisy maps and histograms |
| P-24 | Dip null level | departs | Topic 2 |
| P-25 | Flip time against window | departs | Topic 4 |
| P-26 | Reservoir imbalance estimate | departs | C-02 |
| P-27 | Condensate Zeeman splitting | departs | C-04 |
| P-28 | Model parameters fixed | not enough detail to tell | F-02 |

## Effect on verdicts

No verdict changed.
