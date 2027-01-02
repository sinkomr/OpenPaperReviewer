# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Spatially multiplexed atom interferometry for mapping structured forces and fields
- **Authors (as printed):** Vigneshwaran Chandrasekaran, Annesh Mukhopadhyay, Grant David Meadors, Kevin C. Henderson, Changhyun Ryu
- **Server / identifier:** arXiv:2612.22814v1 [cond-mat.quant-gas], dated 14 Dec 2026. Publicly available. 16 pages.
- **Notices:** none shown on the arXiv abstract page (https://arxiv.org/abs/2612.22814v1), which lists one version (v1), no journal reference and no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"Atom interferometers can probe spatially varying forces by comparing measurements across an array while rejecting shared phase noise. However, compact force mapping requires dense sampling within a limited span and enough interrogation time for weak signals to accumulate. Here we demonstrate spatially multiplexed atom interferometry with rubidium-87 Bose–Einstein condensates interrogated by common light pulses. By varying coil currents, we probe a spatially varying magnetic force with three interferometers in a line. A joint fit recovers the phase slope from the outer sites and estimates curvature using the middle site. Next, we use five interferometers over the same 2 mm span and find that the two additional interior measurements improve the precision of the curvature fit. Furthermore, we use an optical waveguide to support the atoms against gravity, extending three-site interrogation from 20 to 150 ms without requiring a longer free-fall distance and preserving spatial phase readout. Together, denser sampling and longer interrogation offer a route to distinguishing weak, localized forces from spatially varying backgrounds within a compact sensor."

The listing abstract was returned by the fetch helper only as a summary with short quotes; those quotes agree with the PDF. A character-level comparison was not made.

## 3. Figures, tables and equations

- **Fig. 1 (p. 3):** schematic of the pulse sequence and of 3- and 5-site sampling. No data.
- **Fig. 2 (p. 4), three sites, 2T = 20 ms, 1838 shots:** (a) images; (b) populations against fitted common phase (offsets 1.4, 0.7, 0); (c) D = −21.7 ± 3.2 mrad; (d) adjacent-block deviations for 10 to 450 shots: midpoint ≈ 37, 26, 20, 11, 9.5, 9, 8 mrad (±1, read from the log plot), endpoint ≈ 64, 40, 31, 23, 20, 20, 11 mrad; full-record jackknife errors 3.17 (midpoint) and 7.05 mrad (endpoint). The β of this record is not stated.
- **Eq. (1) (p. 4):** shared-phase fringe model.
- **Eq. (2), (3) (p. 5):** quadratic Zeeman potential; force for a linear field.
- **Fig. 3 (p. 6), three sites, coil scan β = 1.44 to 4.32 G/cm:** (b) site phases; (c) phase slope ≈ 0.16, 0.36, 0.61, 0.92, 1.43 rad/mm (±0.01) against coil model with x_c = −1.23 mm; (d) curvature change relative to 1.44 G/cm: 0, 0.020 ± 0.053, 0.033 ± 0.070, 0.090 ± 0.117, 0.150 ± 0.089 rad/mm²; model 0, 0.033, 0.065, 0.095, 0.121 (±0.002, read from a 600 dpi crop). Shot numbers per setting not stated.
- **Fig. 4 (p. 7), five sites, 2T = 6 ms, 28 shots, β = 18.36 G/cm:** (b) five fringes; (c) endpoint-subtracted residuals (about 23 ± 81, 92 ± 73, 65 ± 118 mrad) and quadratic fit (77 mrad at centre; curvature −0.15 ± 0.09 rad/mm², p. 7); (d) standard error of fitted midpoint 90 mrad (sites 1, 3, 5) and 43 mrad (all five).
- **Fig. 5 (p. 8), guided, three sites, 2T = 150 ms, 30 shots:** (a) images; (b) fringes; (c) |D| = 0.606 rad, 68 % interval 0.48 to 0.72 rad. Source setting not stated.
- **Eq. (4), (5) (p. 10), Eq. (6) (p. 11):** linearised fringe model; magnetic action integral.

## 4. Methods

Stated (pp. 9–12):
- 87Rb BECs in a 1064 nm dipole trap, sites set by multi-tone AOM waveform; F = 1, mF = 0.
- Samples: three sites over 2.0 mm (1.0 mm spacing), about 10⁴ atoms per site; five sites over 2.0 mm (0.5 mm spacing), about 6 × 10³ per site; guided three-site, order 10³ per site. The abstract and Results name three-site (20 ms), five-site (6 ms) and guided three-site (150 ms) arrays; data are shown for all three.
- Standing-wave pulses near 780 nm, Keff = 4k ≈ 3.22 × 10⁷ m⁻¹; T = 10, 3, 75 ms.
- Guide: waist ≈ 64 µm; 0.5 ms delta kick.
- Detection: site-specific regions of interest for the −2ħk, 0, +2ħk classes; normalised zero-order fraction.
- Phase estimation: marginal likelihood over a uniform common phase with per-site Gaussian noise and a floor (2 % for display, adjacent blocks and guided; 1 % for full-record phases); least squares as comparison.
- Uncertainties: 20-block delete-block jackknife (full record), whole-shot resampling elsewhere.
- α = −287.575 Hz/G². Coil field by Biot–Savart; x_c fitted from slopes only.

Not stated: time of flight and ROI sizes; how ROIs are assigned where outputs of neighbouring sites lie close; coil dimensions and currents (deferred to the Supplementary Information); β for the Fig. 2 and Fig. 5 records; shots per coil setting; how the 28-shot and 30-shot records and the 18.36 G/cm setting were chosen; exclusion rules; guide power and frequencies; position-calibration uncertainty.

## 5. Supplementary material

None supplied; none in arXiv ancillary files (the listing shows none); no published version was found to take it from. The text refers to Supplementary Information for: pairwise discrepancies and estimator comparison; likelihood; current settings and coil dimensions; expansion and interaction scales; comparison of all four five-site drive settings and simulations; the five-site slope against the three-site calibration. No headline claim rests only on these items, but the generality of the five-site gain does.

## 6. Data and code availability

"Source data are provided with this paper." No data files accompany the arXiv posting; no code statement.

## 7. Headline claims

1. Spatially multiplexed atom interferometry with 87Rb BECs and common pulses is demonstrated (Abstract). Tier 2.
2. Shared phase noise is rejected in the spatial readout (Abstract; p. 5). Tier 1.
3. A spatially varying magnetic force is probed with three interferometers by varying coil currents (Abstract). Tier 2.
4. A joint fit gives slope from outer sites and curvature from the middle site (Abstract). Tier 1.
5. Two more interior sites over the same span improve curvature-fit precision (Abstract; p. 7). Tier 2.
6. A waveguide extends three-site interrogation from 20 to 150 ms with spatial phase readout preserved (Abstract; p. 8). Tier 2.

## 8. Open questions

- Q-1: Do the output clouds of neighbouring sites overlap in the five-site detection (p. 7, Fig. 4a)?
- Q-2: What does the sites-1,3,5 fit give for the midpoint departure itself, not only its error (p. 7)?
- Q-3: Is the 90 → 43 mrad gain specific to this record and drive setting (p. 7)?
- Q-4: Can the curvature data distinguish the coil model from no change (p. 6, Fig. 3d)?
- Q-5: Why does the model curvature change in Fig. 3d rise about linearly with β when Eq. (2) suggests β² for a field that scales with β (p. 6)?
- Q-6: Is the fit-and-display of Fig. 5b informative, given one free common phase per shot (p. 8)?
- Q-7: Which β were used for the Fig. 2 and Fig. 5 records (pp. 4, 8)?
- Q-8: Does the five-site curvature sign (D = +77 mrad) agree with the coil model at 18.36 G/cm (p. 7)? No model value is given.
- Q-9: Does the 1.7 µGal projection (p. 9) fit with the guided record's scatter and atom number?
