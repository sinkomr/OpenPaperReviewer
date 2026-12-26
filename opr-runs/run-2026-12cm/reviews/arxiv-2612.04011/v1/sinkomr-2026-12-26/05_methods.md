# Methods

## Topic 1: Source filtering, substrate control and detection
**What the paper does.** Two bandpass filters before and two after the sample; electro-optic sampling; bare mica reference (p.2, Fig. 2a,b).
**What standard practice requires.** A reference in which the effect should be absent.
**Assessment.** Sound. The mica control is direct and the 2f peak stands well above it.
**Claims affected.** B-01.
**What would close it.** Nothing needed.

## Topic 2: Symmetry tests (rotation, ellipticity, fluence)
**What the paper does.** Fig. 2c-f.
**What standard practice requires.** Power, polarization and azimuth dependence, as in the infrared emission study [C-001].
**Assessment.** Sound as a set of measurements, with gaps: two polarization states only; no beam-position scan; no uniform-film control; no stated temperature.
**Claims affected.** B-09, F-01, F-02.
**What would close it.** Ellipticity to circular; uniform film; beam scanned across the thickness map.

## Topic 3: Reduction of the field data
**What the paper does.** Fig. 3a plots "Fourier amplitudes ... after phase unwrapping"; fits "according to Eqs. 8a and 8b".
**What standard practice requires.** A stated rule for signed amplitudes and a fit function equal to the one printed.
**Assessment.** Gap. No rule or script for the signed values is given. The curves carry offsets absent from the equations [C-009]. Traces show amplitudes well above the plotted values where these are near zero, and phases that are not only 0° or 180°. Fig. 3c amplitudes do not scale with Fig. 3a.
**Claims affected.** E-01, E-03, E-04, E-05, F-03, F-04.
**What would close it.** Plot complex (or both quadrature) amplitudes, publish the reduction script, refit without free offsets.

## Topic 4: Identifiability and uncertainty of the fit
**What the paper does.** Fits both components; quotes µ and B0 without uncertainty.
**What standard practice requires.** All parameters, uncertainties and degeneracies.
**Assessment.** Gap. The deposited function has J0 multiplying S, N and S^a, so only products are fixed; with free offsets N drops out, while the anomalous term improves the fit without being uniquely identified (F-03). The deposited field table also has one −8 T entry twice (identical rows), which gives it double weight.
**Claims affected.** E-06, F-03.
**What would close it.** Report independent combinations with a covariance matrix.

## Topic 5: Drift and run order in the field sweep
**What the paper does.** n = 2 per field; order, pump power and temperature not stated.
**What standard practice requires.** Power monitoring and normalization, alternated field order.
**Assessment.** Gap. In the deposit [C-009] run numbers go from +10 T to −10 T with few exceptions, pump power falls from 122 to 95 mW (x) and 128 to 96 mW (y), and the run notes give 130 to 140 K. Field sign is therefore confounded with drift, at about the 10% level in amplitude.
**Claims affected.** E-03, E-05.
**What would close it.** Randomized or bipolar ordering with power normalization.

## Topic 6: Thickness map
**What the paper does.** 473 nm absorption microscopy (Fig. 1b).
**What standard practice requires.** A calibrated thickness, or relative values stated as such.
**Assessment.** Sound for the relative trend; absolute values assume a 90 nm baseline and an absorption coefficient [C-009].
**Claims affected.** A-03, F-05.
**What would close it.** Point profilometry.

## Topic 7: Availability
**What the paper does.** Zenodo deposit [57].
**What standard practice requires.** Data and code sufficient to regenerate results.
**Assessment.** Sound for plotting, which is how the findings of Topics 3 to 5 could be made; gap for the raw-to-Fig. 3a step. Supplementary text is not supplied with the preprint.
**Claims affected.** C-04, D-01.
**What would close it.** Post the supplement and the reduction script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainties stated | departs | B-05, E-06 |
| P-4 | Uncertainties propagated | departs | E-06, C-05 |
| P-5 | Null control | complies | Topic 1 |
| P-6 | Alternatives measured | departs | F-01, F-02 |
| P-7 | Processing described | departs | Topic 3 |
| P-8 | Robust, raw visible | departs | E-03 |
| P-9 | Conclusions match results | departs | D-02 |
| P-10 | Independent evidence | departs | F-01, F-02 |
| P-11 | Values consistent | departs | B-05, D-02 |
| P-12 | Separate panels, separate data | complies | Fig. 3b,c show distinct fields |
| P-13 | Sample size stated | complies | captions; one film |
| P-14 | Drift and run order | departs | Topic 5 |
| P-15 | Intensity and polarization follow mechanism | departs | F-02, C-05 |
| P-16 | Rotates as fixed vector | departs | B-09, F-01 |
| P-17 | Fit equals equations | departs | E-04, F-03 |
| P-18 | Field parity | departs | E-05 |

## Effect on verdicts

No verdict changed.
