# Methods deep-dive

## Topic 1: Magnetotransport and device characterization

**What the paper does.** Four-terminal lock-in measurements of square antidot regions (W = L = 3 µm) in two devices, 1.5 K (Methods p.20; §2.1).

**What standard practice requires.** Transport parameters of the measured (patterned) regions, density calibration, and field-symmetry or repeat-sweep checks.

**Assessment.** Sound: several periods on one device, a density range, a temperature series. Gap: µ and n* are given for pristine regions only and without data; no density calibration; one H1 line and resistance scale disagree with the rest (Fig. 3a).

**Claims affected.** A-01, A-02, B-06, B-11.

**What would close it.** A table per region of density calibration, mobility, mean free path; corrected Fig. 3a.

## Topic 2: Background subtraction and sliding-window FFT

**What the paper does.** Subtracts a smooth curve, FFTs within a window B_win, normalizes each column to its maximum (Methods; Fig. 5 caption).

**What standard practice requires.** Stated window, window function and background; unnormalized amplitude or a noise floor; robustness to window and background choices.

**Assessment.** Sound at the fundamental: the H1 spacing is reproduced by my independent analysis of Fig. 2. Gap: B_win, window function and background form are not given; normalization hides amplitude; the window reach implied by Fig. 5b (centres to −2.15 T on a trace ending near 2.56 T) suggests B_win of about 0.8 T if the same sweep was used, which would give Δf ≈ 1.2 T^-1, coarser than the Fig. 5a error bars imply (ΔB^2/B_win with ±17 mT at 75 nm requires about 2 T).

**Claims affected.** C-03, C-07, C-08, C-10.

**What would close it.** Raw traces, parameters, amplitude spectra with noise floor.

## Topic 3: Test of the Brown-Zak identification (re-analysis of Figs. 2 and 3c)

**What the paper does.** Shows density-independent period (Fig. 5a).

**What standard practice requires.** Density-independent positions of maxima at rational flux [C-004, C-005], and exclusion of periodic-orbit oscillations [C-006].

**Assessment.** Gap. Method of my re-analysis: the vector paths of Figs. 2 and 3c were converted with pdftocairo to SVG and calibrated to the axes. Fig. 3c (axis ticks −2 to 2 T used as calibration): each trace was band-passed with Gaussians (0.008 and 0.06 T widths), maxima located within ±0.3 T of H1, the ±B symmetry centre found by maximizing correlation, and adjacent densities correlated over ±0.25 T; the result was stable under 12 other filter and window choices. Results are in claim C-05. Fig. 2: Fourier band-pass at 3–8, 10–15, 22–27, 45–52 T^-1 and ±B correlation. Limits: digitized plot data; densities of individual Fig. 3c curves are not labelled (only their order, from line colour); sweep direction unknown; Fig. 3c is Sample B.

**Claims affected.** C-05, C-07, C-09, E-02.

**What would close it.** A dense Rxx(B, n) map of the fine structure.

## Topic 4: Simulations

**What the paper does.** Scaled tight-binding with Kwant, 15 disorder realizations (Methods p.21).

**What standard practice requires.** Stated scaling factor, convergence, and comparison over the same windows and periods as experiment.

**Assessment.** Sound: disorder averaging and stated Hamiltonian. Gap: scaling factor s_f unstated; lead chemical potential fixed; only one density in the sliding FFT; no 2a/3a.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** s_f, code, longer windows.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** Error bars on Fig. 5a; no uncertainty on a, µ, n*; two devices; no data or code statement; "Extended Data" cited but absent.

**What standard practice requires.** Stated uncertainties and accessible data.

**Assessment.** Gap.

**Claims affected.** C-04, C-07, A-02.

**What would close it.** Deposit of raw sweeps and analysis code; supply of Extended Data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Reproducible analysis | departs | Topic 2 |
| P-3 | Uncertainties stated | departs | Topic 5; C-04 |
| P-4 | Uncertainties consistent | departs | Topic 2 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Control without effect | not enough detail to tell | B-11 (pristine-region traces not shown) |
| P-7 | Alternatives tested | departs | C-05 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Raw data shown | departs | C-07 |
| P-10 | Processing robustness | departs | Topic 2 |
| P-11 | Evidence for tier-3 | departs | C-07, B-09 |
| P-12 | Independent evidence | departs | E-02 |
| P-13 | Conclusions match results | departs | B-10, E-01 |
| P-14 | Established limits | complies | B-09 (no limit exceeded) |
| P-15 | Consistent samples and values | departs | B-06; 300 nm not shown |
| P-16 | Numbers recomputable | departs | A-03, B-09 |
| P-17 | Figures match text | departs | B-02, B-06, D-03 |
| P-18 | Separate data | complies | Fig. 3b traces differ |
| P-19 | Independent units stated | complies | two devices named |
| P-20 | Effects above noise | departs | C-07 |
| P-21 | Analysis choices | departs | Topic 2 |
| P-22 | Scatter | not enough detail to tell | C-03 |
| P-23 | Fixed positions | departs | C-05 |
| P-24 | Orbit oscillations excluded | departs | C-05 |
| P-25 | Field symmetry | not enough detail to tell | C-02, C-07 |
| P-26 | FFT resolution | not enough detail to tell | Topic 2 |
| P-27 | Criterion as source states it | departs | B-09 |

## Effect on verdicts

No verdict changed.
