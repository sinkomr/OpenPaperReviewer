# Phase 5: Methods deep-dive

## Topic 1: Positioning, calibration and drift

**What the paper does.** Nano-positioners for x, y, z, tip, tilt and rotation (p.3-4); simulations use nominal cavity length (p.7).

**What standard practice requires.** Stated resolution, repeatability, drift and independent calibration of each degree of freedom (unverified judgement, P-18).

**Assessment.** Gap. No numbers. Tens of meV offsets between experiment and simulation are left to "drift". The hardware itself, with independent control of two lattices, is a real capability and works well enough to change the spectra systematically.

**Claims affected.** A-01, A-06, C-05, C-06.

**What would close it.** Swept maps, return-to-setting tests, a drift trace, and fitted length per spectrum.

## Topic 2: Reflectivity band structures and RCWA

**What the paper does.** Momentum-resolved reflectivity with kx=0 slit; own RCWA with AFM-measured surfaces (p.4, p.6-7).

**What standard practice requires.** Momentum calibration, quoted gap widths and linewidths, residuals between data and model (P-2, P-20).

**Assessment.** Sound in part: raw-looking spectra with clear branches, and simulations that reproduce topology and the sequence of changes with displacement. Gap: no gap widths, linewidths or residuals anywhere. Gap "closure" and the 0.4 gap are read by eye.

**Claims affected.** B-01, B-02, B-04, B-08.

**What would close it.** Line-cut fits of each gap against Δ and a folded-band overlay.

## Topic 3: Two-grating geometry (what the device can and cannot do)

**What the paper does.** Two 1D gratings, depths 85 and 170 nm, displaced or rotated.

**What standard practice requires.** The Fourier content of the summed potential determines gaps; periodic potentials have Bloch states (C-001, C-005).

**Assessment.** Gap. In a weak-modulation model the first harmonic is |d_b + d_t exp(-2πiΔ/Λ)|: it ranges from 255 to 85 (nm) and never vanishes, so no closure or inversion. Rotated gratings give an exactly periodic lattice at every non-zero angle. Sensitivity: the minimum is |d_b − d_t|/(d_b + d_t) of the maximum (0.33 for 85/170; 0.17 for 120/170; zero only for equal depths). The model assumes equal profile shapes and first-order coupling.

**Claims affected.** B-02, B-03, B-06, C-01, C-04, D-07.

**What would close it.** AFM first-harmonic amplitudes of both mirrors; for inversion, a matched pair.

## Topic 4: Real-space imaging and tomography

**What the paper does.** Isosurface tomography (Fig. 3D,H,L) and PL images (Fig. 4C-E).

**What standard practice requires.** Stated threshold, resolution and a quantitative size or periodicity measure (P-6, P-15).

**Assessment.** Gap. The threshold is not stated; no participation ratio, decay length or spatial Fourier transform. The stripe-to-spot-array change is visible without them.

**Claims affected.** C-01, C-03, D-05, D-06.

**What would close it.** Spatial Fourier transforms and fitted decay lengths.

## Topic 5: Polariton evidence

**What the paper does.** n=3 perovskite flake; PL (Fig. 4B-E); anticrossing said to be in Fig. S8C.

**What standard practice requires.** Anticrossing with exciton energy and coupling strength (C-003 does this in a planar cavity).

**Assessment.** Gap in the main text. No exciton energy, coupling, detuning, pump wavelength or power.

**Claims affected.** D-02 to D-05, D-07, E-03.

**What would close it.** Length-dependent PL and reflectivity of the loaded moiré cavity with a coupled-mode fit.

## Topic 6: Transport comparison, statistics and availability

**What the paper does.** One image per twist angle. No data or code statement.

**What standard practice requires.** Matched conditions, repeats and reversibility; data availability (P-12, P-17, P-1).

**Assessment.** Gap.

**Claims affected.** D-06, D-08, C-08, C-09.

**What would close it.** Angle series at several positions with return to 0°, and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on measured values | departs | Topic 2; only masses carry ± |
| P-3 | Calibration of axes and positioners | not enough detail to tell | Topic 1 |
| P-4 | Control without moiré | not enough detail to tell | claim C-07 |
| P-5 | Alternatives tested | departs | C-01, D-08 |
| P-6 | Processing steps described | departs | Topic 4 |
| P-7 | Evidence matched to conclusions | departs | B-01, C-01, D-03 |
| P-8 | Consistent samples and values | departs | A-02; a/2 vs Λ; 45° vs 0/45/90 |
| P-9 | Recomputable numbers | complies | A-04; B-04, D-01 differ |
| P-10 | Figures match text | departs | D-04, D-05, B-04 |
| P-11 | Panels show separate data | complies | none found |
| P-12 | Number of devices and repeats | departs | A-02 |
| P-13 | Representative images disclosed | departs | D-06 |
| P-14 | Gaps follow Fourier amplitudes | departs | Topic 3 |
| P-15 | Localisation supported | departs | C-01 |
| P-16 | Strong coupling shown | not enough detail to tell | D-02, D-03 |
| P-17 | Matched transport conditions | not enough detail to tell | D-08 |
| P-18 | Tunability quantified | departs | Topic 1 |
| P-19 | Mass fits documented | not enough detail to tell | C-08 |
| P-20 | Simulation offsets quantified | departs | C-05 |

## Effect on verdicts

No verdict changed.
