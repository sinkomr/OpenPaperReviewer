# Checklist and reference triage

## Part A: Checklist

Techniques: photocurrent spectroscopy (one- and two-photon), zero-bias photovoltaic measurement, PL, differential reflectance, Raman. Ad hoc items were written for two-photon photocurrent and for the bulk photovoltaic measurement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do the quoted quantities carry uncertainties and is their origin stated? | C-UNCERTAINTY 1-2 | Tables I, II; 2.35 eV; 3.41 eV |
| P-2 | Do the figures show what the text says, with readable axes? | C-CONSISTENCY 3 | all figures |
| P-3 | Are wavelength, linewidth, power and polarization calibrated? | C-UNCERTAINTY 3 | Figs. A4-A6 |
| P-4 | Is there a control in which the effect should vanish (light off, bare substrate, off-device)? | C-CONTROLS 1 | Figs. 2a, 3 |
| P-5 | Is the processing from raw current to responsivity described, and do features survive in the raw current? | C-PROCESSING 1-3 | Fig. 2a, Fig. 3a |
| P-6 | Are fit functions, component numbers, residuals and ranges given? | C-PROCESSING 1, 3 | Fig. 1a, Fig. 3d |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | Secs. III.B-D |
| P-8 | Are tier-3 claims supported by evidence that excludes ordinary explanations, and are conclusions no stronger than the results? | C-EVIDENCE 1-4 | Abstract, Sec. IV |
| P-9 | Do samples, values and labels agree across the paper, and can numbers be recomputed? | C-CONSISTENCY 1-2 | throughout |
| P-10 | Do the cited works say what they are cited for, in the same material and regime? | method, Phase 3 check 2 | refs. [3], [4], [37]-[43] |
| P-11 | Is two-photon photocurrent identified by a quadratic dependence on power, separated from linear defect absorption? | ad hoc; benchmark C-011 | Fig. 2a |
| P-12 | Is the polar space group established for the crystals measured? | ad hoc; benchmark: C-001 and C-002 show the disagreement | Sec. I, III.C |
| P-13 | How many devices were measured, and how were those shown chosen? | C-STATISTICS 1, 3 | both devices |
| P-14 | Is the scatter in keeping with the measurement? | C-STATISTICS 4 | Figs. 2a, 3 |
| P-15 | In a vertical device, are bulk and interface photocurrents separated (absorption anisotropy, thickness, illumination side)? | ad hoc; benchmark C-005 | Fig. 3 |
| P-16 | Are data and analysis code available? | C-AVAILABILITY 1-2 | Sec. VI |

Dropped: C-CONTROLS 2 (randomization and blinding) and C-STATISTICS 2 (significance thresholds); no allocation or hypothesis test is involved. C-CONSISTENCY 4 (repeated data) was checked with P-2: no panel repeats another except where stated.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Oliveira 2023 | computed gap and bands | pp. 3, 4, 7, 10 | matches | none in the registry record | high |
| [2] Ghosh 2026 | PL and Raman comparison, traps | pp. 1, 3 | matches | none | high |
| [3] Siebenaller 2024 (CLEO) | non-centrosymmetry, SHG symmetry | pp. 1, 4, 6 | matches | none | high |
| [4] Siebenaller 2025 (dissertation) | non-centrosymmetry (Cc) | pp. 1, 2, 4, 6 | not found by title search | not checked | high |
| [37] Abdelsamie 2022 | polarization dependence in other materials | p. 6 | matches | none | high |
| [38] Liang 2023 | polarization and power-law transition | p. 6 | matches | none | high |
| [40] Zhang 2022 | power-law transition | p. 6 | matches | none | medium |
| [41] Zhou 2024 | power-law transition | p. 6 | matches | none | medium |
| [34] Cook 2017, [36] Young 2012 | sign change with energy | p. 6 | match | none | medium |
| [35] Koch 1975 | sign change with energy | p. 6 | not checked (no identifier printed; one guessed identifier has no record) | not checked | medium |
| [22] Zhou 2017 | excitonic 2PA | p. 5 | matches | none | low |

Background, low priority: [5]-[11], [13]-[21], [23]-[33], [39], [42]-[44], records checked by identifier and all match on first author and year as printed. [12] is a product page, not checked.

Incomplete or placeholder citations: none. Reference [4] has "PHD Disseration", a typing error.

Relevant work not cited:

- C-006 (2023), a self-powered device in which two opposed junctions reverse the photocurrent with wavelength. A reader would expect this explanation to be addressed.
- C-010 (2024), photocurrent reversal in CuInP2S6 caused by Cu relocation, in a close structural relative.
- C-004 (posted 30 Nov 2026, after this paper, so it could not have been cited) reports a Tauc gap of about 2.7 eV for CuScP2S6.
