# Phase 5: Methods deep-dive

## Topic 1: Raman acquisition and disclosure

**What the paper does.** Four excitation energies, spectra normalised to SiC, maps with Lorentzian fits (p. 2–6). No methods section.

**What standard practice requires.** Laser power, spot, objective, spectrometer resolution, filters, integration time and calibration for each line (reviewer's judgement).

**Assessment.** Gap: none of these is given, so linewidths, non-destructiveness, speed and the 2.71 eV comparison cannot be checked.

**Claims affected.** C-06, E-05, E-12, E-13, F-02.

**What would close it.** A methods section with a table per excitation.

## Topic 2: Resonance analysis and normalisation

**What the paper does.** Normalises to the non-resonant SiC line and offsets the spectra (Fig. 3a); gives no fitted intensities.

**What standard practice requires.** Integrated intensity ratios against the reference at each energy (reviewer's judgement).

**Assessment.** Sound choice of reference, which also cancels ω^4 and instrument response near one frequency. Gap: the ratios are not extracted, and when extracted they do not show the B-mode increase the text states (B/SiC lower at 1.58 than at 2.33 eV in every fit variant; Lorentzian areas 0.82 and 1.47).

**Claims affected.** E-01, E-02, E-06, E-13, E-14.

**What would close it.** Table of fitted areas and a finer excitation profile.

## Topic 3: Controls

**What the paper does.** Bare-SiC reference at every excitation, from edges of the same sample.

**What standard practice requires.** A comparison in which the effect should be absent.

**Assessment.** Sound for SiC and gas lines. Gap: no graphene/buffer-layer reference without Bi is shown, and no polarisation test of S1 or S3.

**Claims affected.** B-07, E-07, E-10.

**What would close it.** Graphene/SiC spectra and crossed/parallel spectra at 1.58 eV.

## Topic 4: Phonon calculations

**What the paper does.** DFPT of Bi/SiC without graphene (Fig. 1e); a second cell with graphene (model details in the missing Supporting Information).

**What standard practice requires.** Stated functional, meshes, slab thickness and the effect of imposed strain (reviewer's judgement).

**Assessment.** The E-mode frequency agrees well with experiment. Gaps: no parameters; the graphene cell keeps graphene unstrained, which with the measured 13:6 registry [C-001] compresses Bi/SiC by about 7.7% (2×6/13 = 0.923); interface modes are not shown to be independent of slab thickness. Reviewer's order-of-magnitude check, with an assumed graphite-like interlayer force constant of 1×10^20 N m^-3 and areal reduced mass 6×10^-7 kg m^-2: a breathing mode near 70 cm−1, so the region 60–90 cm−1 is physically reasonable but does not discriminate assignments.

**Claims affected.** B-03, E-07, E-09, E-10.

**What would close it.** A commensurate or low-strain cell, Raman tensors, slab convergence.

## Topic 5: Spatial mapping and replication

**What the paper does.** Maps of one area (Fig. 2); other maps referred to the Supporting Information.

**What standard practice requires.** State the number of samples and areas.

**Assessment.** The shown correlation is clear. Gap: number of samples not stated; position and width maps unavailable.

**Claims affected.** C-04, C-05, C-06, C-07, F-04.

**What would close it.** Sample count and the missing maps.

## Topic 6: Availability and consistency

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and stated processing (reviewer's judgement).

**Assessment.** Gap: the Supporting Information is cited often but is not with the preprint. Inconsistencies: SiC line "around 210 cm−1" against 203 cm−1 plotted; 82 cm−1 in the text against a peak at 78; 1.23/1.63 eV against plotted 1.18/1.59; STEM/STM "carried out" against a caption saying reproduced from [7]; the arXiv listing abstract says "E2g" and "unambiguous assignment", the PDF does not.

**Claims affected.** A-01, D-03, E-07.

**What would close it.** Post the Supporting Information and data; correct the values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis described | departs | Topic 1 |
| P-3 | Uncertainties stated | departs | Topic 1 |
| P-4 | Model uncertainty carried | departs | Topic 4 |
| P-5 | Calibration, resolution | departs | Topic 1 |
| P-6 | Control measurement | complies | Topic 3 |
| P-7 | Alternatives tested | departs | Topic 3 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Raw data | not enough detail to tell | Topic 6 |
| P-10 | Robustness of weak features | not enough detail to tell | claim E-05 |
| P-11 | Evidence in proportion | departs | claims E-07, E-10 |
| P-12 | Independent evidence | complies | claim B-01 |
| P-13 | Conclusions match results | departs | claims E-02, F-03 |
| P-14 | Values beyond limits | complies | claim C-01 |
| P-15 | Same samples and values | departs | Topic 6 |
| P-16 | Numbers recomputable | departs | claim D-03 |
| P-17 | Figures show what text says | departs | claim E-01 |
| P-18 | Separate panels, separate data | complies | claim A-01 |
| P-19 | Sample size | departs | Topic 5 |
| P-20 | Effect sizes | departs | Topic 2 |
| P-21 | Selection disclosed | departs | Topic 5 |
| P-22 | Scatter against noise | not enough detail to tell | claim B-06 |
| P-23 | Resonance from normalised profile | departs | Topic 2 |
| P-24 | Symmetry from polarisation | departs | Topic 3; complies for B |
| P-25 | Resolution against linewidths | departs | Topic 1 |
| P-26 | Model strain | departs | Topic 4 |
| P-27 | Slab convergence | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
