# Phase 5: Methods deep-dive

## Topic 1: Excitation-wavelength spectroscopy

**What the paper does.** Tunable CW Ti:sapphire with angle-tuned clean-up and notch filters; six nanocavities; in-coupling scaling; exponential plus Gaussian fit (Figs. 2b,c, p. 3).

**What standard practice requires.** Stated correction, error definition, per-particle curves and a model comparison (judgement).

**Assessment.** Sound: constant pump intensity and a wide wavelength range with spectra shown. Gap: error bars undefined and wide, one point far off the fit, no background-only comparison.

**Claims affected.** C-03, C-04

**What would close it.** Per-particle data, scan order, error definition, fit comparison.

## Topic 2: Time-resolved PL, FLID and dwell times

**What the paper does.** TCSPC, bi-exponential tail fits, 10 ms bins, thresholding and truncated power-law maximum-likelihood fits (Figs. 4a–d, pp. 5, 9).

**What standard practice requires.** Source and filters for each excitation; response-aware fitting; robustness of dwell statistics to bin and threshold [C-007].

**Assessment.** Sound: maximum-likelihood fits on unbinned dwell times with survival functions shown. Gaps: 780 nm source and pump rejection not described (the only long-pass listed is 550 nm); 0.9 ns near the 0.67 ns response; Fig. 4b and 4c count-rate scales disagree; one nanocavity; minimum dwell not stated.

**Claims affected.** D-04 to D-09

**What would close it.** Methods for 780 nm, reconvolution fits, corrected FLID, several particles.

## Topic 3: Controls and alternative explanations

**What the paper does.** Bare monolayer on Au (SI S1a), temperature (SI S13), shells and ligands (SI S14).

**What standard practice requires.** Controls shown with detection limits; a measurement for each alternative.

**Assessment.** Cannot be judged for controls in the supplement. Gap in the main text: nothing separates a QD surface state from phonon-assisted absorption [C-003], vibrational assistance or cavity fluctuations.

**Claims affected.** B-06, E-01, E-02, E-03, E-05, F-03

**What would close it.** A cavity without QDs, matched-detection bare-film control, charge control, temperature series shown.

## Topic 4: Fluctuation analysis

**What the paper does.** Baseline subtraction, F traces and histograms, σF against power (Fig. 3, SI S10).

**What standard practice requires.** Matched detected rates, normalised fluctuations, noise floor (judgement).

**Assessment.** Sound: the same nanocavity is measured under both pumps (Figs. 3a–c), and Fig. 3d compares seven nanocavities at matched pump intensity. Gap: the intensities in Figs. 3a–c differ about 100-fold; detected rates and noise floor are not given; units on Figs. 3a,d,e and 2a do not agree (µW, µW/µm², mW/µm²); "quadratic fit" label against a slope near 1.25.

**Claims affected.** D-01, D-02, D-10

**What would close it.** Matched rates and consistent units.

## Topic 5: Sample and cavity characterisation

**What the paper does.** TEM/EDX of single dots, 176 dark-field spectra, solution absorbance (Fig. 1).

**What standard practice requires.** Size statistics; linewidths with any splitting [C-010].

**Assessment.** Sound: large dark-field statistics. Gaps: no size histogram; EDX sizes differ from quoted ones; absorbance near 785 nm sits on an apparent baseline; linewidths for the coupling criterion are only in the supplement.

**Claims affected.** A-01, B-05, F-01

**What would close it.** Size histogram, baseline-corrected absorbance, linewidth table.

## Topic 6: Availability

**What the paper does.** Data to be deposited in the Cambridge Apollo repository, DOI "assigned upon publication"; no code statement; SI not attached to the preprint.

**What standard practice requires.** A deposit readers can open.

**Assessment.** Gap: neither data nor supplement is available with this version.

**Claims affected.** A-04, B-04, B-05, B-06, C-06, D-10, E-02, E-05, F-02

**What would close it.** Post the supplement and data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Are data behind the main results | departs | Topic 6 |
| P-2 | Is the analysis described well enough | departs | Topics 1, 2 |
| P-3 | Is there a control where asPL | not enough detail to tell | B-06; Topic 3 |
| P-4 | Is each ordinary alternative for the | departs | E-01, D-07; Topic 3 |
| P-5 | Do headline quantities carry uncertainties with | departs | C-01, C-03; Topic 1 |
| P-6 | Are power, wavelength, collection and timing | not enough detail to tell | Topics 1, 2 |
| P-7 | Is the number of independent nanocavities | complies | Topic 5; single-particle results noted in D-06, F-03 |
| P-8 | Is the choice of representative particles | not enough detail to tell | D-06, F-03 |
| P-9 | Does the scatter fit the stated | departs | C-03; Topic 1 |
| P-10 | Is every processing step from raw | departs | D-04; Topic 2 |
| P-11 | Do features survive reasonable changes of | not enough detail to tell | D-08, C-03 |
| P-12 | Does each quantity have one value | departs | B-08, A-01, D-01; Topic 4 |
| P-13 | Do figures show what the text | departs | D-06, D-02 |
| P-14 | Do separately presented measurements show separate | complies | no repeated traces seen on visual comparison |
| P-15 | Is evidence strong enough for tier-3 | departs | E-06, E-01 |
| P-16 | Are abstract, title and conclusions no | departs | E-06 |
| P-17 | Does any value lie beyond established | complies | B-03 comments on the shift; B-04, B-05 unverifiable |
| P-18 | Up-conversion: is emission separated from pump | complies | B-01 for CW spectra; departs for 780 nm timing, D-04 |
| P-19 | Up-conversion: do power and temperature dependences | not enough detail to tell | E-02 |
| P-20 | Time-resolved PL: source, filters, instrument response | departs | D-04 |
| P-21 | Blinking: are dwell statistics robust to | departs | D-08 |
| P-22 | Strong coupling: is the splitting compared | not enough detail to tell | F-01 |

## Effect on verdicts

No verdict changed.
