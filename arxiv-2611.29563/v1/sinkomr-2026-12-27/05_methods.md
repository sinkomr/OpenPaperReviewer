# Phase 5: Methods deep-dive

## Topic 1: Identifying hydrogen columns

**What the paper does.** Circles weak maxima (Figs. 2e, 4c,d, 5a-c) and builds histograms and dynamics from them.

**What standard practice requires.** A stated detection criterion, a false-positive rate from H-free data and from noisy simulations, and comparison with crystallographic sites (judgement; no single outside benchmark verified).

**Assessment.** Gap. No criterion, no null, no counts of images or columns. Everything about H rests on this step.

**Claims affected.** B-03, B-04, B-06, D-05, D-06, E-02 to E-05.

**What would close it.** Blind, automated picking applied identically to Ti, TiHx, LaAlO3, H-LaAlO3 and H-free noisy simulations, with detection-rate curves.

## Topic 2: Image formation and simulation

**What the paper does.** Lens multislice for the host lattice (with fitted parameters and MTF); a separate in-specimen STEM-mode intensity for H, added to the image (pp. 20-21).

**What standard practice requires.** One forward model (specimen, lens, detector, noise) for all atoms.

**Assessment.** Gap for H. Sound for the host lattice: parameter search against experiment with MTF included. The paper's own wave simulations give H widths of 84-112 pm (at Cs = df = 0 in S3; forward model not stated for S9), and no lens-inclusive simulation is shown to give narrow H.

**Claims affected.** C-02, C-03, C-05, C-07, D-07, D-08, F-05.

**What would close it.** Full multislice of the H-containing cell, including thermal and zero-point displacements, plus noise at the experimental dose, processed as the data.

## Topic 3: Resolution and precision

**What the paper does.** Quotes information limits from outermost diffractogram spots (45-66 pm) and features at 14-33 pm; Table 1 location accuracy ~3 pm.

**What standard practice requires.** Resolution demonstrated within the transferred frequency band; sub-band positions reported as model-fit estimates with uncertainty [C-001 for the point that the information limit needs a proper measurement].

**Assessment.** Gap. Calculation: two equal Gaussians need separation above 0.849 FWHM for two maxima (33 pm at 39 pm FWHM). Zero-point motion alone gives each H a width of about 24-38 pm FWHM for assumed vibration energies of 80-200 meV (12 pm rms and 29 pm FWHM at 140 meV). Pixel size is not stated.

**Claims affected.** A-03, A-04, B-06, B-07, B-08, D-05, D-06, F-04.

**What would close it.** Power spectra with noise floor, pixel size, and a separability test.

## Topic 4: Data processing

**What the paper does.** Images are shown smooth and in false colour; Methods describe no filter or background subtraction for TEM, while STEM profiles are shown "nonlinear filtered" and Fig. S15b uses background subtraction.

**What standard practice requires.** Every filter stated, with raw frames available.

**Assessment.** Cannot tell whether TEM images are filtered. Filtering changes noise grain, which sets the apparent width of noise maxima.

**Claims affected.** B-03, B-06, D-06.

**What would close it.** Release raw frames and the processing script.

## Topic 5: Specimens and hydrogen provenance

**What the paper does.** FIB lamellae; Ti annealed in H2/Ar; oxide gated with an ionic liquid; EELS, SAED, TOF-SIMS.

**What standard practice requires.** Controls for hydrogen picked up in preparation; room-temperature FIB is reported to form hydrides in pure Ti [C-007].

**Assessment.** Partly sound: independent evidence of uptake (plasmon shift, TOF-SIMS). Gap: no H content of the "H-free" controls, no specimen thickness, and the identity of the imaged oxide is unclear.

**Claims affected.** B-02, B-03, D-01.

**What would close it.** Plasmon spectra and thickness at each imaged area; description of the gated stack.

## Topic 6: Time series and beam effects

**What the paper does.** 0.6 s frames at 8.8×10^4 e Å^-2 s^-1, sampled every 12 s.

**What standard practice requires.** Knock-on and radiolysis estimate, dose-rate dependence, beam-on history [C-006].

**Assessment.** Gap. Estimated 0.11-2.4 knock-on displacements per H per 12 s for thresholds of 20-1 eV (static nucleus). The cited dose-rate study concerns bulk atoms of MgO, Ge and Au [C-009], not hydrogen.

**Claims affected.** E-02, E-03, E-05, E-06, E-07.

**What would close it.** Dose-rate and temperature series; H/D comparison.

## Topic 7: Comparison with STEM methods

**What the paper does.** Table 1 and S14.

**What standard practice requires.** Same area and dose, defined metrics, null detection rate.

**Assessment.** Gap: undefined SNR, self-assigned star ratings, unmatched dose, mixed literature and own values. The side-by-side acquisition of four modes on one material is useful.

**Claims affected.** B-05, F-01, F-02, F-03.

**What would close it.** Matched-dose benchmark.

## Topic 8: Data availability

**What the paper does.** States all data are in the paper or SI (p. 22); no raw frames or code.

**What standard practice requires.** Raw image series and analysis code for claims that rest on per-pixel features.

**Assessment.** Gap.

**Claims affected.** All H claims.

**What would close it.** Deposit raw frames, picked coordinates and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data and code | departs | Topic 8 |
| P-2 | Uncertainties and definitions | departs | Topic 3; B-04, E-06 |
| P-3 | Null tests for hydrogen | departs | Topic 1 |
| P-4 | Processing and selection stated | departs | Topic 4 |
| P-5 | Evidence matches extraordinary claims | departs | C-02 to C-05, E-03 |
| P-6 | Internal consistency | departs | A-05, B-01, E-06, F-01 |
| P-7 | Sample sizes and spreads | departs | B-04, D-06, E-05 |
| P-8 | Resolution within information limit | departs | Topic 3 |
| P-9 | Whole imaging chain simulated | departs for H | Topic 2 |
| P-10 | Beam damage estimated and separated | departs | Topic 6 |
| P-11 | Preparation as hydrogen source | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
