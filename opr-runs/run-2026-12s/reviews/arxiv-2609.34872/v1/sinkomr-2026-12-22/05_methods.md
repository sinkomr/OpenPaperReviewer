# Phase 5: Methods

## Topic 1: PR line-shape fit (sample C)

**What the paper does.** Fits Fig 9 with Eq. 1, n = 3, three oscillators, "the lowest number of transitions, resulting in a satisfactory fitting". Quotes 0.94, 1.06, 1.12 eV; no other parameters.

**What standard practice requires.** An exponent justified for the kind of transition, parameters with uncertainties, and a check that energies survive reasonable changes. The cited PR source [C-005] was not reachable, so what it says about n is unverified.

**Assessment.** Gap. Refit done in this review: pixels of the blue (data) and red (fit) curves of the embedded Fig 9 image were taken column by column (median row), with the x axis calibrated from the tick labels (172.5 px per 0.1 eV). Background A + B E and the amplitudes and phases were solved by linear least squares; the energies and widths (bounded to 0.85-1.24 eV and 15-150 meV) by Levenberg-Marquardt from many random starts and from the published solution. Residuals are in pixels, unweighted.

| Input | n | Oscillators | Range (eV) | Energies (eV) | rms (px) |
|---|---|---|---|---|---|
| published fit curve | 3 | 3 | 0.80-1.255 | 0.937, 1.055, 1.116 | 0.30 |
| data | 3 | 3 | 0.80-1.254 | 0.954, 1.093, 1.096 | 7.78 |
| data | 2 | 3 | 0.80-1.254 | 0.974, 1.086, 1.118 | 7.98 |
| data | 3 | 3 | 0.80-1.23 | 0.938, 1.010, 1.126 | 7.14 |
| data | 3 | 3 | 0.82-1.23 | 0.946, 1.040, 1.118 | 7.16 |
| data | 3 | 2 | 0.80-1.254 | 1.072, 1.123 | 10.17 |
| data | 3 | 4 | 0.80-1.254 | 0.855, 0.985, 1.089, 1.124 | 7.36 |

The published curve itself lies 7.84 px rms from the digitized data, so the first two rows describe the data equally well. rms values from different ranges are not comparable with each other. Three oscillators are preferred to two. The limits of this test: it works from a rendered raster, not the raw spectrum, and uses unweighted least squares; the authors' weighting and range are not stated.

**Independent check (Phase 7).** A second digitization and fit gave 0.954, 1.095, 1.095 eV on the full range and a middle energy of 1.02 to 1.05 eV with the upper end trimmed. With the middle energy held at 1.055 eV the rms is within 1 % of the best, and at 1.02 eV within 3 %: the plotted data are compatible with the published values but do not fix them.

**Claims affected.** D-03, D-05, D-06, D-07.

**What would close it.** Release the spectrum and parameters; show stability against range, n and oscillator number.

## Topic 2: PLE and the 5 K to room-temperature shift

**What the paper does.** Detects at the dot PL peak, tunes a pulsed OPO, shifts PLE and PL by -50 meV to overlay them on RT PR.

**What standard practice requires.** PLE normalised to excitation power; comparison of spectra at the same temperature, or measured shifts.

**Assessment.** Gap: normalisation not stated; one shift for all materials although the paper's InP features differ by about 75-80 meV (Figs 2 and 6). The overlay is useful as a qualitative guide.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** Normalisation statement; PR at low temperature, or PL and PLE at 300 K.

## Topic 3: Design comparisons and excitation conditions

**What the paper does.** Three structures. A to B changes barrier and thickness; B to C changes thickness and layer number. Power series compared at equal pump power; no spot size.

**What standard practice requires.** One change at a time, or a model separating them; excitation density, or per-layer carriers, for comparisons between samples.

**Assessment.** Partly sound: the power series span about four decades with smooth, consistent peak and width trends, and the three structures show clear, large shifts. Gap: confounded changes and unequal carriers per dot layer.

**Claims affected.** B-05, B-07, B-10, B-13.

**What would close it.** Single-layer 4.5 ML control; excitation density.

## Topic 4: Thermal escape and device relevance

**What the paper does.** Converts fitted spacings to temperatures.

**What standard practice requires.** Temperature-dependent PL or lifetime with activation energies [C-003].

**Assessment.** Gap. No temperature series.

**Claims affected.** D-07, E-01, E-04.

**What would close it.** Temperature-dependent PL and TRPL of A, B, C.

## Topic 5: Growth, characterisation and availability

**What the paper does.** Gives barrier compositions, nominal InAs thicknesses and layer counts.

**What standard practice requires.** Growth temperature and rates, and some morphological characterisation (size, density) when level structure is interpreted.

**Assessment.** Gap: none of these; data only on request.

**Claims affected.** A-02, A-03, D-06.

**What would close it.** AFM of uncapped dots or cross-section TEM; a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis to redo | departs | Topic 5 |
| P-2 | Uncertainties on energies | departs | D-03; Topic 1 |
| P-3 | Calibration and response | not enough detail to tell | Topics 2, 3 |
| P-4 | Comparison without the effect | departs | B-10, B-13; Topic 3 |
| P-5 | Alternatives measured | departs | D-06, B-05 |
| P-6 | Processing described and robust | departs | Topics 1, 2 |
| P-7 | Evidence proportional to conclusions | departs | D-07, E-01 |
| P-8 | Internal consistency | departs | A-02, B-11, D-05 |
| P-9 | Wafers, spots, runs | departs | not stated; no verdict rests on it |
| P-10 | PR exponent and stability | departs | Topic 1 |
| P-11 | Wetting layer excluded | departs | D-06 |
| P-12 | Temperature dependence for escape | departs | D-07; Topic 4 |
| P-13 | PLE normalisation | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed. The refit was run before the group D verdicts were written.
