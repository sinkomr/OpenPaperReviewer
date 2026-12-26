# Phase 5: Methods

## Topic 1: Optical emission spectroscopy
**What the paper does.** One fibre, fixed geometry, ALS baseline, Voigt fits of one Sr I and one "Cu I" feature, at least ten runs per setting; raw spectra in S1 (Secs. 2.2, 4, S1).
**What standard practice requires.** Isolated lines or explicit deconvolution; excitation temperature from several lines before a ratio is compared between plasma conditions [C-014].
**Assessment.** Sound: replication and raw spectra are shown. Gap: line blend (B-02), effective resolution (B-03), temperature (B-09), no gate, delay or viewing region given, no time series.
**Claims affected.** B-01, B-02, B-03, B-04, B-07, B-09.
**What would close it.** Blend test with an Sr-only target or Cu I 510.55/578.2 nm; Boltzmann temperature per setting.

## Topic 2: Film composition
**What the paper does.** Infers Sr content from emission, c, I002/I001 and properties.
**What standard practice requires.** Direct measurement; Wicklein et al. combined chemical and structural analysis [C-009].
**Assessment.** Gap: no composition measurement.
**Claims affected.** A-01, C-08, D-03, D-07, D-10, F-01.
**What would close it.** RBS or ICP on all films.

## Topic 3: XRD analysis
**What the paper does.** (00l) scans, profile fits, c from (002), I002/I001 against a VESTA calculation (Secs. 2.3, 4).
**What standard practice requires.** Fit uncertainties, thickness/footprint and Lorentz-polarization treatment appropriate to an epitaxial film.
**Assessment.** Sound: the phase is identified and thickness fringes are fitted. Gap: no uncertainties; calibration of I002/I001 not fixed (C-06).

*Calculation (mine).* F(00l) = f_Cu + 2 o f_O + (-1)^l x f_Sr, for Cu at (0,0,0), O at (1/2,0,0) and (0,1/2,0), Sr at (1/2,1/2,1/2) (x = Sr occupancy, o = O occupancy). R = |F002/F001|^2 x LP002/LP001, s = l/(2c), c = 3.43 A, Cromer-Mann coefficients, powder LP = (1+cos^2 2th)/(sin^2 th cos th), single-crystal LP = (1+cos^2 2th)/sin 2th, dispersion (f', f'') at Cu K-alpha from standard tables as recalled.

| x | with dispersion | without | B = 0.6 A^2 | single-crystal LP |
|---|---|---|---|---|
| 0.5 | 0.75 | 0.71 | 0.70 | 1.51 |
| 0.7 | 2.02 | 1.77 | 1.87 | 4.05 |
| 0.9 | 8.2 | 6.2 | 7.6 | 16.4 |
| 1.0 | 24.8 | 15.7 | 23.0 | 49.6 |

At x = 1, o = 0.95 gives 32 and o = 0.90 gives 44.

**Claims affected.** C-02, C-04, C-05, C-06, C-07.
**What would close it.** Calibration films of known composition and equal thickness.

## Topic 4: Controls and confounds
**What the paper does.** Fixes pulse number, so thickness varies from 3.4 to 46.7 nm; area and optical mode change together.
**What standard practice requires.** Matched thickness for structure and transport; thickness-dependent structure is known in SrCuO2 [C-007]; oxygen changes c and resistivity [C-006].
**Assessment.** Gap: thickness, oxygen and mode are confounded with composition; area ranges of the modes do not overlap.
**Claims affected.** B-07, C-04, D-10, D-11.
**What would close it.** Equal-thickness films; equal-area spots of different aspect ratio; oxygen anneal test.

## Topic 5: STEM-EELS and XAS
**What the paper does.** Three films; 50 x 0.5 s frames, zero-loss alignment, power-law background; TEY XAS.
**What standard practice requires.** Energy-aligned spectra, several areas, noise estimate.
**Assessment.** Sound: dual EELS with zero-loss alignment; XAS as an independent check. Gap: 1.1 eV offset between Cu L3 maxima, noise, one spectrum per film, EELS/XAS disagreement.
**Claims affected.** D-04, D-05, D-06, D-07.
**What would close it.** Repeats and difference spectra.

## Topic 6: Plume model
**What the paper does.** Analytical spreading model with fluence-scaled sigma0 and an added alpha_Sr (S4).
**What standard practice requires.** Free parameters fixed by independent data; realistic launch velocities [C-003, C-004].
**Assessment.** Sound: equations are given and Table S1 reproduces; the sensitivity to alpha is shown. Gap: alpha_Sr and sigma0 unfounded; radii and temperature not stated; no streaming velocity along the target normal.

*Calculation (mine).* Re-implementation of Eqs. S2-S10, T = 803 K, r = 2.15 (Sr), 1.28 (Cu), 1.73 A (O2), assumed. Change in rho between the smallest and largest spot, %:

| sigma0,ref (m/s) | alpha 1: focus | alpha 1: image | alpha 14: focus | alpha 14: image |
|---|---|---|---|---|
| 100 | -0.001 | -0.002 | +1.60 | -5.67 |
| 300 | -0.03 | -0.01 | +1.57 | -5.68 |
| 1000 | -2.85 | -0.31 | -1.84 | -5.97 |
| 3000 | -4.08 | -10.9 | -6.29 | -18.8 |
| 10000 | -0.51 | -17.1 | -0.86 | -30.5 |
| 20000 | +0.26 | -7.6 | +0.28 | -16.4 |

The results did not change on a finer time grid. At 100 m/s, T = 300 K gives +1.83 / -6.48 and radii scaled by 0.6 give +1.53 / -5.53 (alpha 14). The inversion at 100 m/s is insensitive to these; it depends on alpha_Sr > 1 and, at 1-10 km/s, is lost (it returns weakly at 20 km/s). At 100 m/s and alpha 1 the Sr spreading width is 0.76 of Cu's (mass and radius alone).

**Claims affected.** E-01, E-02, E-03, E-04.
**What would close it.** Measured angular distributions and velocities.

## Topic 7: Availability
**What the paper does.** Data on request; no code.
**Assessment.** Gap: per-run OES values, raw XRD and model code are needed to check the headline results.
**Claims affected.** B-05, E-01.
**What would close it.** Deposit them.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 1, 6 |
| P-3 | Same samples and values | complies | Phase 0 sample lists |
| P-4 | Numbers recomputable | departs | A-03, C-03, Table S1 reproduces |
| P-5 | Figures match text | departs | C-03, D-05, D-06 |
| P-6 | Separate data | complies | S1 spectra differ between settings |
| P-7 | Null comparison | departs | B-07 |
| P-8 | Protection against expectation | not enough detail to tell | peak choice not justified against alternatives |
| P-9 | Alternatives tested | departs | C-04, D-07, D-10 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-11 | Independent lines | departs | A-01 |
| P-12 | Conclusions matched | departs | F-01, D-11 |
| P-13 | Established limits | departs | B-03, E-03, C-06 |
| P-14 | Processing described | complies | Methods, S1; parameters of ALS not given |
| P-15 | Unprocessed data shown | complies | S1 |
| P-16 | Robust to processing | not enough detail to tell | B-02, D-05 |
| P-17 | Sample size | departs | one film per setting implied; B-05 |
| P-18 | Effect sizes with uncertainty | departs | C-02, C-05 |
| P-19 | Analysis choices disclosed | not enough detail to tell | B-02 |
| P-20 | Scatter fits measurement | not enough detail to tell | B-05 |
| P-21 | Uncertainty stated | departs | Topic 3 |
| P-22 | Uncertainty carried through | departs | C-06 |
| P-23 | Calibration | departs | B-01, B-03, D-05 |
| P-24 | Lines unblended | departs | B-02 |
| P-25 | Temperature handled | departs | B-09 |
| P-26 | Direct composition | departs | A-01 |
| P-27 | Oxygen and thickness | departs | Topic 4 |
| P-28 | Model parameters | departs | Topic 6 |

## Effect on verdicts
No verdict changed.
