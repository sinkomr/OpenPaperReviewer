# Methods deep-dive

## Topic 1: SPEM imaging and the inhomogeneity statistic

**What the paper does.** Integrates intensity in an energy window at one momentum, and quotes std/mean over a selected Cs region (p. 3).

**What standard practice requires.** A statistic that separates counting noise from real variation, a stated region, pixel size, counts and uncertainty. This is reviewer judgement; the instrument paper (C-014, abstract) describes the technique only.

**Assessment.** Gap. Reviewer's analysis of the grey-level rasters embedded in the PDF (grey level assumed linear in counts with offset near zero; the ratio of noise to total variance does not depend on that scaling):

- Box = panel region marked in Fig. 2, grid pixels rows 28-44, columns 20-36 of 78 × 73 at 120 K. The 60 K maps are displaced by about +1 row and +2 columns (cross-correlation; the drawn box moves likewise), and the box is moved with them. std/mean: 0.107 (120 K), 0.109 (60 K) for the -0.5 eV window; 0.089, 0.082 for -1.5 eV. Paper: 0.105, 0.107; 0.087, 0.080.
- Noise variance estimated as var_noise = (<Δx²> + <Δy²>)/4, the mean squared nearest-neighbour differences. It includes any real variation at the single-pixel scale, so it is an upper estimate of noise.
- Over 75 boxes (shifts of ±4 pixels, sides 15, 17, 20): std/mean 0.091-0.129 (-0.5 eV, 120 K) and 0.091-0.121 (60 K); noise fraction median 0.66 and 0.64 (range 0.46-0.84). For -1.5 eV: noise fraction about 0.35.
- 60 K minus 120 K, registered boxes: -0.009 to +0.007 (median -0.002) at -0.5 eV; -0.019 to -0.004 (all negative) at -1.5 eV.
- Noise-subtracted std/mean, sqrt(var - var_noise)/mean, in the Fig. 2 box: 0.059 and 0.063 (-0.5 eV); 0.067 and 0.065 (-1.5 eV). So after noise subtraction the Sb 5p window is not more structured than the V 3d window in this box.

**Claims affected.** C-02, C-03, C-04, C-07, C-08, C-10.

**What would close it.** Raw counts, Poisson-subtracted variance, registered repeat maps.

## Topic 2: Termination identification

**What the paper does.** Assigns bright regions with more -0.5 eV weight to Cs (p. 3).

**What standard practice requires.** Cs 4d and Sb 4d core levels, as in C-001.

**Assessment.** Gap for the labels; sound for the existence of two distinct regions.

**Claims affected.** A-04, B-02, B-09, C-05, C-10.

**What would close it.** Core-level maps of the same field.

## Topic 3: Normalisation, topography and time

**What the paper does.** Shows window intensities and spectra without stating a normalisation.

**What standard practice requires.** Normalisation to a reference window or flux, and a check of reversibility.

**Assessment.** Gap. Some protection exists: the two windows are anticorrelated in the fine scan (r about -0.3) and A1/A2 spectra agree at high binding energy, so not all structure is flux or slope. Cooling was done once; no return to 120 K.

**Claims affected.** C-01, C-05, B-10.

**What would close it.** Ratio maps, a thermal cycle.

## Topic 4: Sample preparation and replication

**What the paper does.** One field of view from a cleaved crystal; growth per [26], whose preprint describes doped crystals only (C-007); HAXPES per [45].

**What standard practice requires.** Stated composition, Tc and T_CDW, number of cleaves.

**Assessment.** Gap. No replication is reported.

**Claims affected.** A-01, all temperature and termination comparisons.

**What would close it.** Characterisation data and a second cleave.

## Topic 5: ARPES maps and DFT

**What the paper does.** Fermi-surface and band maps from a submicron spot at both regions, with bulk DFT at kz = 0 and π overlaid.

**Assessment.** Sound as a qualitative identification of the bands; it shows that both regions give resolved, similar dispersions. Gap: no extracted dispersions, no slab calculation or orbital projections, kz inner potential unstated, "cubic" cell.

**Claims affected.** A-03, A-05, B-01, B-02, B-07, C-12.

**What would close it.** Slab DFT with projections; fitted peak positions.

## Topic 6: Availability

**What the paper does.** No data or code statement. **Assessment.** Gap: the numbers in Topic 1 had to be estimated from rendered images. **What would close it.** Deposit the image stacks.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | resolution, uncertainties | departs | Topic 1; C-02 |
| P-2 | controls | departs | Topics 3, 4; C-05, D-01 |
| P-3 | noise in statistics | departs | Topic 1; C-02, C-03 |
| P-4 | normalisation and processing | departs | Topic 3 |
| P-5 | quantitative bands, kz | departs | Topic 5; A-03 |
| P-6 | sample characterisation | departs | Topic 4; A-01 |
| P-7 | core-level termination ID | departs | Topic 2; A-04 |
| P-8 | topography and ageing | not enough detail to tell | Topic 3 |
| P-9 | orbital assignments | departs | Topic 5; C-12 |
| P-10 | citations | departs | B-04, B-06, B-13, B-14, D-04 |
| P-11 | availability | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
