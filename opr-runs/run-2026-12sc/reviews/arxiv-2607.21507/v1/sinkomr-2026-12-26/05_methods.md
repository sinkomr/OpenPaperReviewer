# Methods deep-dive

## Topic 1: Fourier peak intensity as the observable

**What the paper does.** Compares CDW peaks by eye in 3D renderings (Figs. 2, 3); no definition, number or uncertainty (pp. 4–8).

**What standard practice requires.** A stated integration procedure, background treatment and scatter.

**Assessment.** Gap. The choice matters: in the deposited arrays [C-006], Fig. 3e and 3f show the described pattern in 5×5-pixel sums and smoothed heights but not in raw brightest-pixel values, and zero-field "equality" holds to about ±20% in sums but not in brightest pixels.

**Claims affected.** A-02, C-01, C-04, C-05.

**What would close it.** Tabulated integrated intensities for all maps, with window and background, and repeat scatter.

## Topic 2: CDW against lattice reference

**What the paper does.** Notes that Bragg peaks behave like CDW peaks and reads this as further evidence (p. 7).

**What standard practice requires.** A reference periodicity is the usual check for imaging or tip anisotropy [C-003].

**Assessment.** Gap. Weights relative to the mean of three pairs, 5×5 sums, CDW | Bragg:

| Map | CDW | Bragg |
|---|---|---|
| 2d, 0 T, 0.6 mV (30/90/150°) | 0.89 0.94 1.17 | 0.85 1.25 0.90 |
| 2i, 0.1 T, 0.2 mV | 1.97 0.69 0.34 | 1.90 0.60 0.50 |
| 2j, 0.1 T, 0.5 mV | 1.53 0.81 0.66 | 2.19 0.50 0.31 |
| 2k, 0.1 T, 0.6 mV | 1.41 0.77 0.82 | 1.71 0.66 0.62 |
| 2l, 0.1 T, 0.8 mV | 0.81 1.00 1.19 | 0.64 1.23 1.13 |
| 2m, 0.1 T, 1.2 mV | 0.84 0.93 1.23 | 0.50 1.21 1.29 |
| 2n, 0.1 T, 3.0 mV | 1.19 0.82 0.99 | 0.62 1.37 1.01 |
| 2g, 0 T, 3.0 mV | 1.13 0.79 1.09 | 0.95 1.05 1.01 |
| 3a (22/80/140°) | 1.80 0.56 0.64 | 1.40 0.69 0.92 |
| 3b | 0.94 0.71 1.34 | 0.79 0.65 1.56 |
| 3c | 0.86 1.22 0.93 | 0.69 1.26 1.04 |
| 3d | 0.65 1.18 1.17 | 0.68 0.95 1.37 |
| 3e | 1.05 1.12 0.83 | 0.97 1.19 0.84 |
| 3f | 1.30 0.57 1.13 | 1.07 0.39 1.55 |

Method (from [C-006]): arrays plotted with row index upward. One peak of each ±pair is the brightest pixel near the expected wavevector and the other its exact antipode (the arrays are antipodally symmetric). Pixels (column, row), pairs in the order above: Fig. 2, from 2k, CDW (93,86) (75,96) (57,85), Bragg (131,111) (72,141) (16,105); Fig. 3, CDW near (112,99) (94,112) (73,103), Bragg (153,116) (99,158) (36,131). Background is the median of an annulus of half-width 3 pixels at the same radius, excluding 6 pixels round the peak. Sum windows of 3, 5 and 7 pixels, other backgrounds and smoothed heights change the numbers (3d's first CDW value is 0.42–0.65 with window centre; the zero-field Bragg 7×7 sum is unstable).

Favoured direction over the others, CDW divided by Bragg weight, 5×5: 2i 1.0, 2j 0.4, 2k 0.7, 3a 1.3, 3b 0.7, 3c 0.95, 3d 1.1, 3e 1.0, 3f 0.6. Bragg and CDW anisotropies are comparable in size under field, and no consistent CDW excess follows the field. The Bragg anisotropy at 100 mT persists at 0.8–3.0 mV.

**Claims affected.** C-01, C-06, D-03, D-04.

**What would close it.** Show a CDW-specific quantity, and a sub-gap reference that stays isotropic.

## Topic 3: Tip, drift and strain

**What the paper does.** Ag-decorated W tips; topographic FFTs as control (Supp. Fig. 12).

**What standard practice requires.** Tip anisotropy can act in dI/dV while topography looks symmetric [C-003]; strain can make the NbSe2 CDW unidirectional [C-004].

**Assessment.** Gap for tips and drift. Strain is static and topography shows the usual triple-Q CDW, so it cannot explain a field-rotating axis; that part is sound. Rotation of the axis over six field directions is the best evidence against a fixed tip artefact.

**Claims affected.** C-01, D-02.

**What would close it.** Second tip; repeated and reversed field orientations; drift correction stated.

## Topic 4: Field, vortices and controls

**What the paper does.** Vector magnet; in-plane vortex located at 100 mT (Supp. Fig. 11); vortex caveat on p. 10. The Meissner-to-vortex question is discussed openly.

**Assessment.** Partly sound. Missing: ±B comparison (a Doppler effect on intensities should survive reversal), vortex map at 400 mT, out-of-plane alignment, zero-field map of the Fig. 3 area.

**Claims affected.** B-02, C-06, D-01, F-01.

**What would close it.** Those four measurements.

## Topic 5: Simulation

**What the paper does.** Single-orbital Γ-pocket model, Peierls phase, kernel polynomial LDOS (pp. 11–13).

**Assessment.** Gap. μ, ε_d, A0, Δsc, λ_L, d and a are not given. The deposited bands imply Δ ≈ 18–20 meV against a measured 1.28 meV (inference: maximum band energy 82.8 Δ; electronic edge about 1.5–1.6 eV from Supp. Fig. 2b). With 2700 Chebyshev moments over a bandwidth of order 2 eV the energy resolution is of order 1 meV, so the measured Δ could not have been used (estimate). Peak anisotropy is 11–19%. Supp. Eq. S21 writes the Peierls phase as cos(kx/2 − φ) and cos(3kx/2 − φ); Eq. (6), with phase proportional to bond length along x, requires cos((kx − φ)/2) and cos(3(kx − φ)/2), and the sin(kx/2) term also lacks its phase (checked on the page image, p. 29). Whether the code follows Eq. (6) or S21 cannot be told; code is on request only. Sound: the zero-field symmetry and the sign reversal between Γ-M and Γ-K are reproducible in the deposited output. The deposited Γ-K line cut is 10–14% above the deposited FFT array it is said to cut.

**Claims affected.** E-01, E-03, E-05, E-06, F-02, F-06.

**What would close it.** Full parameter table, code, a run at the measured Δ, corrected S21.

## Topic 6: Replication and availability

**What the paper does.** Deposits main-figure data [C-006]; raw data and code on request. No count of crystals, cleaves, tips or repeats.

**Assessment.** Sound for the figure data, which made this reanalysis possible; gap for replication and for unprocessed maps behind the FFTs of Fig. 2.

**Claims affected.** C-01, C-06, F-05.

**What would close it.** Raw maps and drift-correction steps in the deposit; a sample and tip table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs (code on request) | Topic 6 |
| P-2 | uncertainties and measure | departs | Topic 1 |
| P-3 | null comparison | complies for Fig. 2, departs for Fig. 3 | Topic 4 |
| P-4 | order and protection from expectation | departs | C-05, C-06 |
| P-5 | FFT processing described | not enough detail to tell | Topic 6 |
| P-6 | alternatives excluded | departs | D-03, E-06 |
| P-7 | internal consistency | departs | E-01, Topic 5 |
| P-8 | replication | departs | Topic 6 |
| P-9 | tip anisotropy | departs | Topic 3 |
| P-10 | strain | complies (topography) | Topic 3 |
| P-11 | field direction, vortices, reversal | departs in part | Topic 4 |
| P-12 | simulation parameters and size | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
