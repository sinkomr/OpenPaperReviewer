# Phase 5: Methods deep-dive

## Topic 1: s-SNOM acquisition and the field

**What the paper does.** S3 maps at 0-4 T with Si-based cantilevers; AFM consistency is referred to the supplement (p. 8-9).

**What standard practice requires.** Approach curves and tapping amplitude at each field. The instrument paper reports that fields damp the tip resonance (2 to more than 10 times at 5 T) and steepen approach curves, which it attributes to eddy currents [C-008].

**Assessment.** Gap. The Si cantilevers are a sensible measure, but no tapping amplitude, approach curve or coating is reported.

**Claims affected.** B-03, B-04, B-09, D-02, A-06.

**What would close it.** Approach curves and amplitude logs at each field.

## Topic 2: topography and illumination artefacts

**What the paper does.** Shows AFM, Sobel gradients and an Au-coated control.

**What standard practice requires.** Separation of edge contrast from geometry-related and indirect-illumination signals, which can persist despite harmonic demodulation [C-009].

**Assessment.** Partly sound: the Au control is a good idea. It is qualitative, at one field, without line cuts.

**Claims affected.** A-05, B-08, C-04, D-02.

**What would close it.** Non-topological steps of matched height, several harmonics, sample rotation.

## Topic 3: data processing

**What the paper does.** Line cuts divided by their mean (Fig. 3); min-max normalisation (Fig. 4d, inferred from the traces); "maximum deviation from the local mean" (Fig. 4a).

**What standard practice requires.** Each step and parameter stated, raw values available.

**Assessment.** Gap. Smoothing, line-cut averaging, the local mean and the baseline are undefined, and there is no Methods section although "(Methods)" is cited. Normalisation in Fig. 4d removes amplitude-versus-field information and sets the layer ratio.

**Claims affected.** B-08, B-09, C-03, C-05.

**What would close it.** A Methods section and raw data.

## Topic 4: sampling and uncertainty

**What the paper does.** One region per experiment, one line cut per panel, no uncertainties, no field cycling or reversal.

**What standard practice requires.** Repeats and stated uncertainties.

**Assessment.** Gap. The 0 T against high-field contrast is visible in the raw maps, which is a strength; finer statements (scaling, narrowing, STM agreement) need statistics.

**Claims affected.** B-04, B-08, B-09, C-05.

**What would close it.** Several steps and regions, ±B, many line cuts.

## Topic 5: temperature and sample consistency

**What the paper does.** Steps at 1.8 K; ridge at 60 K; Fig. 4a (ridge) is compared with STM at about 4 K, then used as evidence about step edges.

**What standard practice requires.** Matched conditions, or an argument why they need not be.

**Assessment.** Gap. No reason is given for 60 K; samples, Fermi level and growth are not described.

**Claims affected.** C-05, C-06.

**What would close it.** The ridge series at 1.8 K, or a temperature series.

## Topic 6: calculations

**What the paper does.** Zero-field edge spectra for one and two layers (Fig. 5).

**What standard practice requires.** Stated settings, and inclusion of the effect argued about.

**Assessment.** Gap for the field argument; the zero-field edge states agree with earlier work [C-006].

**Claims affected.** E-04, E-05, E-06, D-03.

**What would close it.** Settings, a field-dependent edge model and an optical-conductivity estimate at 116 meV.

## Topic 7: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the figures.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** A repository with raw maps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described | departs | Topic 3 |
| P-3 | Uncertainties carried through | departs | Topic 4; B-08 |
| P-4 | Calibration, field behaviour | departs | Topic 1 |
| P-5 | Quantitative null control | departs | A-05 |
| P-6 | Alternatives tested | departs | Topics 1, 2; D-02 |
| P-7 | Selection of regions, cuts | not enough detail to tell | Topic 4 |
| P-8 | Consistency of labels, values | departs | B-02, C-03 |
| P-9 | Derived numbers recompute | departs | A-02, B-02 |
| P-10 | Figures match text | departs | B-10, C-05 |
| P-11 | Strength for tier-3 claims | departs | D-02, C-06 |
| P-12 | Conclusions match results | departs | E-06 |
| P-13 | Independent regions stated | departs | Topic 4 |
| P-14 | Raw signals shown | departs | Topic 3 |
| P-15 | Tip dynamics per field | departs | Topic 1 |
| P-16 | Topography artefacts separated | departs | Topic 2 |
| P-17 | Phase, reference, model | departs | A-03 |
| P-18 | B reversal, edge orientation | departs | C-04 |
| P-19 | DFT settings and field | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
