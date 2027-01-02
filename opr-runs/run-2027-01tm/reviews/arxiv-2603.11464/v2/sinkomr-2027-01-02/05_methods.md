# Phase 5: Methods deep-dive

## Re-analysis used below

Curve coordinates were taken from the vector paths of Figs. 1-4 of arXiv v2 and converted to data units with the axis ticks (scatter-point values of Figs. 3(a), 3(b) were read from 400 dpi renders). An untapered FFT of Fig. 2(a) over 2-14 T reproduces Fig. 2(b) to under 1 % of peak (Hann, Hamming: 8-20 %), so only the untapered rows below describe the authors' transform. Fits used least squares in Python (numpy, scipy).

- Mass: single-field fit A = a0 X/sinh X to Fig. 3(a) gives X/T = 0.316 (0 GPa), 0.297 (2.08 GPa), that is B = 3.47 and 3.46 T at the quoted masses (X = 14.69 (m*/me) T/B).
- Forward model: A(T) = largest FFT value between 12 and 50 T of ΔR_2K(u) A_T(m*,T,u)/A_T(m*,2 K,u), u = 1/µ0H from 1/14 to u_max, zero-padded; m* fitted to the Fig. 3(a) points normalised to 2 K.

| u_max (T^-1), taper | m* 0 GPa | m* 2.08 GPa |
|---|---|---|
| 0.5, none | 0.206 | 0.216 |
| 0.25, none | 0.205 | 0.216 |
| 0.2, none | 0.205 | 0.216 |
| 0.25, Hann | 0.168 | 0.173 |
| 0.5, Hann | 0.152 | 0.166 |

- Dingle: y = ln(|ΔR_ext|/(A_T sqrt(B))) at the Fig. 2(a) extrema, TD = −slope/(14.69 m*/me).

The tapered rows are kept for reference only. At m* = 0.21-0.22 me, TD is about 8 K (0 GPa), 9-12 K (0.36-1.80 GPa) and 13 K (2.08 GPa).

| Pressure (GPa) | TD at m* = 0.075 me (0.070 at 2.08) | at 0.11 | at 0.15 | at 0.20 |
|---|---|---|---|---|
| 0 | 25 ± 4 | 17 ± 3 | 12 ± 2 | 9 ± 2 |
| 0.36 | 27 ± 7 | 19 ± 5 | 13 ± 3 | 10 ± 3 |
| 0.80 | 32 ± 8 | 22 ± 6 | 16 ± 4 | 12 ± 3 |
| 1.30 | 34 ± 7 | 23 ± 5 | 17 ± 4 | 12 ± 3 |
| 1.80 | 33 ± 6 | 22 ± 4 | 16 ± 3 | 12 ± 2 |
| 2.08 | 43 ± 4 | 27 ± 2 | 20 ± 2 | 15 ± 1 |

Uncertainties are one standard error of the slope from 5-6 points and exclude the mass.

## Topic 1: Lifshitz-Kosevich analysis

**What the paper does.** FFT amplitude against T fitted with A_T (Fig. 3(a)); Dingle plot from ΔR (Fig. 3(b)).

**What standard practice requires.** The field used in A_T is stated and represents the window that holds the oscillations, for example the average inverse field [C-007].

**Assessment.** Gap. No window or field is stated; the fit corresponds to 3.5 T, the average inverse field of the 2-14 T window that reproduces Fig. 2(b), and below the onset of visible oscillations. The Dingle construction itself reproduces well.

**Claims affected.** B-04, B-06, B-07, B-09, B-11.

**What would close it.** State the window and field; refit; report the Dingle slope or quantum mobility with TD.

## Topic 2: Frequency determination

**What the paper does.** FFT peaks with error bars of ±5 to ±11 T (Fig. 2(b)).

**What standard practice requires.** An uncertainty with a stated origin [C-007 gives one example of a cross-checked analysis].

**Assessment.** Gap, small: about three periods are resolved, so F and n are known to roughly 10-15 % from extrema, and the quoted bars are not explained. Earlier crystals gave about 45 T [C-002, C-003].

**Claims affected.** B-01, B-03.

**What would close it.** LK fit or Landau-level index plot with uncertainties; higher field.

## Topic 3: Pressure conditions, controls and replication

**What the paper does.** One crystal, six pressures, Pb and manganin manometers, Daphne 7575.

**What standard practice requires.** A homogeneity check (transition widths, as in [C-001]) and preferably a release point; knowledge of the medium's freezing behaviour [C-016].

**Assessment.** Gap. No release or repeat data, no Pb data, and the sample's own transition width doubles at 2.08 GPa. The citations for the medium are unresolved placeholders. Keeping the sample mounted is a sound choice for comparing pressures.

**Claims affected.** A-01, D-01, D-02, D-04.

**What would close it.** Release to near ambient and remeasure ρ, F, TD; a second crystal.

## Topic 4: Resistivity description

**What the paper does.** Empirical Eq. (1) below 100 K, inset of Fig. 1(a).

**What standard practice requires.** The fit range stated (done) and its effect shown.

**Assessment.** Gap: exponent depends on window (A-02); the ratio to ambient, which is nearly temperature independent, is more informative.

**Claims affected.** A-01, A-02.

**What would close it.** Plot ρ(P,T)/ρ(0,T); state sample dimensions and geometry-factor uncertainty.

## Topic 5: Superconducting transition and Hc2

**What the paper does.** Midpoint Tc, partial transition extrapolated, linear Hc2 fits.

**What standard practice requires.** Stated criterion (done), uncertainties, field direction.

**Assessment.** Sound criterion and clear raw data; no uncertainties; one of three points at 2.08 GPa is extrapolated; the field direction is described inconsistently (text "with the current", sketch perpendicular). The ξ values are swapped.

**Claims affected.** C-01, C-03, C-04, C-05.

**What would close it.** Quote uncertainties; add lower temperatures at 2.08 GPa; correct text and ξ.

## Topic 6: Data, code and reporting

**What the paper does.** No data or code statement; dimensions, orientation, excitation current, background subtraction and FFT settings are not given.

**What standard practice requires.** Enough to repeat the analysis.

**Assessment.** Gap. The vector figures allowed the checks above, but the temperature-dependent oscillation traces are not shown.

**Claims affected.** B-04.

**What would close it.** Deposit R(T,H) data and analysis settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and processing available | departs | Topic 6 |
| P-2 | Uncertainties and their origin | departs | Topics 2, 5; B-06 |
| P-3 | Pressure-release or repeat control | departs | Topic 3; D-01 |
| P-4 | Alternatives tested by measurement | departs | D-03, D-04 |
| P-5 | Processing stated and robust | departs | Topics 1, 4 |
| P-6 | Evidence for tier-3 claim | departs | D-04 |
| P-7 | Agreement with earlier work discussed | departs | B-01, B-04, C-03 |
| P-8 | Internal consistency | departs | B-10, C-04, C-05, Topic 5 |
| P-9 | Samples and cycles | departs (one of each) | Topic 3 |
| P-10 | Field used in A_T | departs | B-04 |
| P-11 | Frequency resolution | not enough detail to tell | Topic 2; B-01 |
| P-12 | Orientation known | not enough detail to tell | B-11 |
| P-13 | Hc2 against disorder and surface predictions | departs | C-06, C-07 |
| P-14 | Transition widths and homogeneity | departs | C-02, D-01, D-02 |

## Effect on verdicts

No verdict changed (the re-analysis was done before the Phase 3 verdicts were written).
