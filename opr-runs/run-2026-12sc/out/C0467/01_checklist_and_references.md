# Checklist and reference triage

## Part A: Checklist

Techniques used: KID fixed-tone phase readout, planet (Jupiter) flux calibration, extended-source (Moon) calibration, atmospheric opacity correction from radiometer PWV. Ad hoc items were written for the first three. No core card was dropped.

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-UNCERTAINTY | Do reported quantities carry uncertainties with their origin? | Sects. 3–4 |
| P-2 | C-UNCERTAINTY | Are calibration, model and PWV uncertainties carried into the calibration precision? | Sect. 3.3, Fig. 3 |
| P-3 | C-UNCERTAINTY | Is each calibration input (T_B, beam, bandpass, PWV, lunar model) described? | Sects. 3, 4 |
| P-4 | C-CONSISTENCY | Are the same data and values shown consistently across figures and text? | Figs. 3, 5, 6 |
| P-5 | C-CONSISTENCY | Do quoted statistics and fits follow from the plotted values? | Figs. 2, 3, 5, 6; Table 1 |
| P-6 | C-CONTROLS | Is the calibration tested on data not used to derive it? | Sect. 3.3, 5 |
| P-7 | C-CONTROLS | Are ordinary alternatives tested for the PWV trend and the Jupiter–Moon offset? | Sects. 3.4, 4 |
| P-8 | C-STATISTICS | Is the number of independent observations adequate and stated? | Sect. 3 |
| P-9 | C-STATISTICS | Were cuts (4.4 mm, KID and array selection) fixed in advance or disclosed? | Sects. 3.1, 3.3 |
| P-10 | C-PROCESSING | Is each processing step from time stream to responsivity described? | Sect. 3.1, 4.1 |
| P-11 | C-EVIDENCE | Do abstract and conclusions match specific results at the same strength? | Abstract, Sect. 5 |
| P-12 | C-EVIDENCE | Does any value exceed a physical limit? | Sect. 4 |
| P-13 | C-AVAILABILITY | Are data and code available? | whole paper |
| P-14 | ad hoc (KID readout) | Is the fixed-tone phase response linear over the signal amplitude used (benchmark: Fasano et al. 2021, arXiv:2109.03145)? | Sects. 2, 4 |
| P-15 | ad hoc (Moon calibration) | Are lunar phase-dependent brightness and disk–beam coupling physically consistent (benchmark: Hafez et al. 2014 Table 2, arXiv:1312.5956)? | Sect. 4 |
| P-16 | ad hoc (planet calibration) | Is the planet brightness temperature the published one for the band (benchmark: Planck LII, arXiv:1612.07151)? | Sect. 3.1 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 16 Jo et al. 2026 (arXiv:2509.20285) | source of 4.3 mm, 0.7 mm; thermal effects | Sects. 2, 3.3, 4.2 | matches (arXiv copy); published version not opened | none found | high |
| 28 Tanaka thesis 2024 | sole source of all Moon responsivities | Sect. 4.1 | not checked (no copy found) | none found | high |
| 30 Hafez et al. 2014 (arXiv:1312.5956) | lunar temperature model for Fig. 6 | Sect. 4.2 | matches (arXiv copy) | none found | high |
| 29 Nakai et al. 2020 (book) | lunar phase model for Fig. 5 | Sect. 4.1 | not checked (no identifier) | none found | medium |
| 18 Planck LII (arXiv:1612.07151) | Jupiter T_B | Sects. 3.1, 3.3 | matches | none found | high |
| 14 Fasano et al. 2021 (arXiv:2109.03145) | KID nonlinearity off resonance | Sects. 2, 3.3 | matches | none found | medium |
| 10 Monfardini et al. 2014 (arXiv:1310.1230) | intrinsic KID linearity | Sect. 2 | matches | none found | medium |
| 7 Tsujii et al. 2024 (arXiv:2407.17019) | instrument, array description | Sect. 1 | matches | none found | medium |
| 4 Lee et al. 2021 (arXiv:2102.03210) | site, forecast | Sect. 1 | matches | none found | low |

Background, low priority, not checked (no DOI or arXiv identifier in the reference list and not opened): 1, 2, 3, 5, 6, 8, 9, 11, 12, 13, 15, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 31, 32.

- **Incomplete citations:** Ref. 29 title is printed with a garbled "¡2¿"; Ref. 17 is printed as "36, TASC.2026" without page or article number.
- **Uncited relevant work:** none named.
