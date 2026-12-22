# Methods deep-dive

## Topic 1: Josephson spectroscopy and its scaling

**What the paper does.** Pb tip, 1.6 K, set point 30 mV and 10-150 nA at one position; zero-bias dI/dV against 1/R_J² (Fig. 1c,d).

**What standard practice requires.** Phase-diffusive scaling of the pair signal with junction conductance [C-001].

**Assessment.** Sound for identification; gap in that no background term is fitted and only one site is shown. Digitized exponent 1.79 ± 0.04; the fit g0 = 1.25/R² + 1.29/R (nS, µS) leaves a linear part of about 3-4 nS at 85 nA, comparable with the Cu-site signal. Fig. 1d's y unit should be nS.

**Claims affected.** B-02, C-03, C-06.

**What would close it.** Fit with a linear term at O and Cu sites; I(V) fits.

## Topic 2: Spatial mapping, normalization and calibration

**What the paper does.** Zero-bias dI/dV with the loop opened at 30 mV, 85 nA; Cu/O positions overlaid (Fig. 2).

**What standard practice requires.** Normalization by a junction resistance, or a statement why it is unnecessary [C-004].

**Assessment.** Gap: no normalization; map modulation amplitude, pixel size, filtering, drift correction and lattice registration not given; one field of view; "2 Å" bar (≈ 3.15 Å lattice constant) disagrees with distance axes (3.5-4.0 Å) and the 3.83 Å of Fig. 4. Sound: topography, map, profiles and independent line spectra agree on a sub-cell pattern.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** R_N(r) or I(r) normalization; calibrated scale; acquisition parameters; further regions and a second tip.

## Topic 3: Sublattice symmetry

**What the paper does.** Treats "O sites" as one class.

**What standard practice requires.** Intra-cell analysis that separates the two O sublattices where symmetry matters [C-009].

**Assessment.** Gap. Digitizing the embedded map (142 × 139 pixels, inverted through its colour bar; disc radius 3 pixels at overlay positions): Ox 8.2 ± 2.4 nS (n = 12), Oy 4.45 ± 1.4 nS (n = 12), Cu 2.6 ± 0.6 (n = 16), plaquette 3.05 ± 0.6 (n = 9); s.d. between sites. Ratio 1.76-1.86 for radius 1.5-5 pixels; an independent verification digitization gave 1.8-2.1 (radius 1.5-5, shifts of 2 pixels) and 1.75 from local peak maxima. Ratio of profile maxima in Fig. 2c: 1.5. Topography: Ox 0.56, Oy 0.58 on the colour scale, so the asymmetry does not follow tip height in any obvious way. Falsifier of a real electronic origin: the ratio inverts or vanishes when the scan is rotated or the tip changed.

**Claims affected.** D-04, D-05.

**What would close it.** Ox/Oy averages over large maps, two tips, two scan angles.

## Topic 4: Model and its discriminating power

**What the paper does.** Bilayer tight binding, Cu d_x²-y² Wannier functions, d-wave gap only (Eq. 1, Fig. 4).

**What standard practice requires.** The established prediction [C-002] and a comparison with the gap structures to be excluded.

**Assessment.** Sound symmetry analysis; gap: no alternative gap, broadening or tight-binding row stated. Reviewer's toy check (not the paper's model): tight binding with the OD91 row of [C-008], both bilayer bands; Wannier function w = (x² - y²) exp(-r²/2σ²) in lattice units, σ = 0.45, 0.6, 0.8; 200 × 200 k points; Matsubara sum at 1.6 K with tip gap 1.4 meV, sample amplitude 19 meV. Results for |I_c(Cu)/I_c(O)|, both bands summed: d-wave 0; isotropic s 0.94-1.74; |d| 0.99-1.76; extended s (cos+cos) 0.54-1.46. With equal coherent coupling to both layers only the bonding band contributes: s 0.85-1.71; |d| 0.91-1.73; extended s 0.17-0.92 (plaquette/O 0.01, 1.42, 1.08 at the three widths). Plaquette/O: d-wave 0; isotropic s 0.00-0.72, so plaquette suppression alone does not discriminate at narrow widths. The model is crude: the true Wannier function has other weights.

**Claims affected.** D-03, D-05, D-06.

**What would close it.** The same run with the DFT Wannier function for several gaps.

## Topic 5: Availability and replication

**What the paper does.** No data or code statement; numbers of samples, tips and regions not given.

**What standard practice requires.** Deposited maps and spectra, and stated replication.

**Assessment.** Gap.

**Claims affected.** C-01, C-09.

**What would close it.** Deposit the grid data and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties and length calibration | departs | C-01; Topic 2 |
| P-3 | Null control | departs | B-03 |
| P-4 | Alternatives tested | departs | D-05 |
| P-5 | Processing described | departs | Topics 1, 2 |
| P-6 | Conclusions matched to results | departs | D-04, D-05 |
| P-7 | Independent lines of evidence | complies | maps, spectra and scaling; model |
| P-8 | Units, scales and values agree | departs | B-02; C-01 |
| P-9 | Separate panels, separate data | complies | Figs. 2, 3 show no evident duplication |
| P-10 | Replication stated | departs | C-09; Topic 5 |
| P-11 | Josephson scaling and regime | complies | B-02, B-03 |
| P-12 | Junction-resistance normalization | departs | Topic 2 |
| P-13 | O sublattices separated | departs | D-04; Topic 3 |
| P-14 | Quantitative model comparison | departs | D-04 |
| P-15 | Model discriminates gap symmetry | departs | D-05; Topic 4 |

## Effect on verdicts

No verdict changed.
