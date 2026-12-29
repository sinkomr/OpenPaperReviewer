# Methods deep-dive

## Topic 1: Polarization-resolved Raman and the observed rotation

**What the paper does.** Half-wave plates in both paths; XX and XY; four lasers; bulk at 5 K and 300 K, one flake at 5 K (pp. 8, 16–19).

**What standard practice requires.** Polar data at several energies with crystal axes identified independently, as in the CrSBr study [C-001].

**Assessment.** Sound for the rotation itself: all three modes are recorded, so A2g is an internal reference against sample rotation and instrument polarization response. Gap: the laboratory angles are not tied to the a or b axis, so "switching" is between two unidentified orthogonal directions.

**Claims affected.** C-01 to C-04 (none weakened).

**What would close it.** Orientation by diffraction or an independently calibrated optical method.

## Topic 2: Intensity comparison between lasers

**What the paper does.** Compares integrated intensities across 405–633 nm lasers at about 500 µW (Fig. 2, Fig. S3).

**What standard practice requires.** Correction for system response, power and time, or a reference crystal; optical interference considered [C-003].

**Assessment.** Gap: none of these is described.

**Claims affected.** B-01, B-02, B-05, B-08.

**What would close it.** A reference-crystal measurement at each laser.

## Topic 3: Tensor fitting

**What the paper does.** Diagonal complex tensor, common parameters for XX and XY, common θ0 (S8, Table S2).

**What standard practice requires.** Tabulated parameters that regenerate the plotted curves; fitted offset and residuals reported.

**Assessment.** Sound at 1.96, 2.21 and 2.41 eV: squared magnitudes and XY maxima recomputed from Table S2 match the plots, and the diagonal approximation in the monoclinic phase is stated. Gaps: the 3.06 eV A1g and A2g rows do not reproduce the XY curves; θ0 is not given; only cos Δφ enters, so the sign of Δφ is undetermined (349.1 ± 28.1° is the same as 10.9°).

**Claims affected.** C-06 (holds), C-07, C-08.

**What would close it.** Publish data, fit code, θ0 and residuals.

## Topic 4: Optical absorption

**What the paper does.** Transmission through a 300 µm crystal over a 1 mm aperture, empty-aperture reference (p. 9).

**What standard practice requires.** For statements about anisotropic resonances, spectra for light along each in-plane axis, within the instrument's absorbance range.

**Assessment.** VOCl is reported to absorb anisotropically in-plane (abstract only) [C-010]. Gap: no polarizer is described; the curve is flat at its maximum above 2.38 eV; the units are normalized, so the absorbance ceiling cannot be judged from a number.

**Claims affected.** B-05, C-09, C-10.

**What would close it.** Polarized reflectance or ellipsometry, or thinner crystals.

## Topic 5: Temperature and samples

**What the paper does.** Bulk crystal at 5 and 300 K; one 80 nm flake.

**What standard practice requires.** A bound on laser heating; the number of spots and flakes.

**Assessment.** Sound for the 300 K test of magnetic order. Gap: local temperature, number of spots, crystals and flakes not stated.

**Claims affected.** D-01, D-02.

**What would close it.** Power dependence; a second flake.

## Topic 6: Availability and internal consistency

**What the paper does.** Data link is "XXX" (p. 6); Table S1 lists two frequencies with no spectrum; S6 states all modes are seen in the flake.

**What standard practice requires.** Accessible data; text matching figures.

**Assessment.** Gap.

**Claims affected.** A-06, D-03, E-04.

**What would close it.** Repository link and corrected text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | E-04 |
| P-2 | uncertainties on quantities | departs | B-02; C-06; Topic 3 |
| P-3 | calibration across lasers | departs | B-01; Topic 2 |
| P-4 | reference measurements | departs | B-08; Topic 2 |
| P-5 | alternatives tested | departs | C-09; B-05 |
| P-6 | processing described | not enough detail to tell | Lorentzian fits named; baseline not described |
| P-7 | conclusions match results | departs | C-09 |
| P-8 | same samples everywhere | departs | D-02; D-03 |
| P-9 | numbers recompute | departs | C-07; C-08 |
| P-10 | figures match text | departs | D-03; A-06 |
| P-11 | number of samples | departs | D-02; Topic 5 |
| P-12 | scatter fits measurement | complies | C-01; Figs. 3, S6 show ordinary scatter |
| P-13 | interference and optics | departs | B-01; C-09 |
| P-14 | independent crystal axes | departs | Topic 1 |
| P-15 | parameters regenerate both channels | departs | C-07 |
| P-16 | laser heating bounded | departs | D-01 |
| P-17 | polarized, in-range absorption | departs | C-09; Topic 4 |

## Effect on verdicts

No verdict changed.
