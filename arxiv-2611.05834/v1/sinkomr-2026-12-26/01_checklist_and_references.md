# Checklist and reference triage

## Part A: checklist

Techniques the headline rests on: microwave emission spectroscopy with linewidth extraction; Josephson noise thermometry; DC transport of a gated, shunted junction. Ad hoc items are written for the first two. No core card dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (linewidth, R_d, model) described well enough to redo? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Same conditions and values wherever they appear? | C-CONSISTENCY | Figs. 2, 3, 4 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 2-4 |
| P-5 | Do figures show what the text says, with correct units? | C-CONSISTENCY | Figs. 1-4 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | harmonics, linewidth |
| P-8 | Were analysis choices protected against expectation? | C-CONTROLS | FWHM |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | linewidth, saturation |
| P-10 | Do tier-3 claims exclude ordinary explanations? | C-EVIDENCE | none tier 3 |
| P-11 | Independent lines of evidence for headline claims? | C-EVIDENCE | T_el |
| P-12 | Conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-13 | Values beyond established limits? | C-EVIDENCE | linewidth, PSD |
| P-14 | Every processing step described? | C-PROCESSING | spectra |
| P-15 | Unprocessed data shown? | C-PROCESSING | spectra |
| P-16 | Robust to processing choices? | C-PROCESSING | FWHM |
| P-17 | Number of devices and samples per point? | C-STATISTICS | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | T_el, P |
| P-19 | All analysis choices disclosed? | C-STATISTICS | frequency window |
| P-20 | Scatter consistent with the measurement? | C-STATISTICS | Figs. 3, 4 |
| P-21 | Uncertainty stated and obtained how? | C-UNCERTAINTY | P, FWHM, T_el |
| P-22 | Uncertainty propagated? | C-UNCERTAINTY | T_el |
| P-23 | Calibration described? | C-UNCERTAINTY | gain, voltage, R_d |
| P-24 | Is the instrument resolution removed from the linewidth by a lineshape fit or deconvolution? | ad hoc (unverified judgement: convolution of line and filter) | Figs. 2-4 |
| P-25 | Does the linewidth formula include down-conversion of noise at the Josephson frequency, (1 + I_c^2/2I^2)? | ad hoc [C-002, C-003] | p. 6 |
| P-26 | Is T_el checked against an independent temperature over the range where it is used? | ad hoc (unverified judgement: standard noise-thermometry validation) | Figs. 3, 4 |
| P-27 | Are R_d and R_total at each bias shown, and consistent with the I-V curves? | ad hoc [C-002] | Fig. 3c |
| P-28 | Is the electron-phonon constant and volume used in the heat balance stated and taken from a comparable film? | ad hoc [C-001, C-005] | Fig. 3d |

## Part B: reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 23 Karvonen 2004 | basis of heat-balance model (disordered limit in Au) | p. 6 | matches | none seen | high |
| 24 Giazotto 2006 | heat-balance framework | pp. 2, 6, 7 | matches | none seen | high |
| 33 Likharev & Semenov 1972 | theoretical basis of linewidth formula | p. 6 | not checked (no DOI) | - | high |
| 36 Dahm 1969 | linewidth formula, shot-noise limit | pp. 6, 7 | matches | none seen | high |
| 13 Vervoort 2025 | comparison: prior on-chip tunable emission | pp. 2, 8 | matches | none seen | medium |
| 38 Spietz 2003 | probe of heating (shot-noise thermometry) | p. 7 | matches | none seen | medium |
| 31 Likharev 1986 (book) | power scaling, thermal origin | pp. 4, 7 | not checked | - | medium |
| 32 Stephen 1969 | phase diffusion | p. 6 | matches | none seen | medium |

Background, low priority: 1-12, 14-22, 25-30, 34, 35, 37. Records of 1-4, 6-12, 14-22, 25-30, 34, 35, 37 match by DOI lookup, using DOIs supplied by this review (refs 6 and 11 confirmed by a Crossref title search: 10.1109/proc.1966.4776, 10.1088/0953-2048/12/11/309); no notice seen. Ref 5 (no DOI) not checked.

Incomplete or placeholder citations: "Supplementary material available at https://doi.org./" (p. 10). Uncited relevant work: none that can be named with a verified source; the down-conversion form of the linewidth formula is attributed by the paper to refs 33 and 36.
