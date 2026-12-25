# Phase 1: Checklist and reference triage

Techniques that matter: high-pressure single-crystal XRD, Raman spectroscopy, photoluminescence, DFT/DFPT. Ad hoc items written for: XRD symmetry assignment, Raman selection rules, pressure medium at cryogenic temperature, gap character from PL.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | methods |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | transition pressures, PL, Raman |
| P-4 | Are uncertainties propagated to derived values? | C-UNCERTAINTY 2 | EoS, AFM-PM pressure |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | pressure, spectrometer |
| P-6 | Is there a comparison where the effect should be absent (background, decompression, medium)? | C-CONTROLS 1 | Raman new modes |
| P-7 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | XRD, Raman, PL |
| P-8 | Is every processing step described? | C-PROCESSING 1 | peak fits, refinements |
| P-9 | Are raw data shown for headline results? | C-PROCESSING 2 | XRD frames, spectra |
| P-10 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | polarity, indirect gap |
| P-11 | Do independent measurements support each headline claim? | C-EVIDENCE 2 | polarity, indirect gap |
| P-12 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Do any values conflict with established limits or prior values? | C-EVIDENCE 4 | TN, Raman |
| P-14 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | transition pressures |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 8.3 GPa, mode counts |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-3 |
| P-17 | Do separate panels show separate data, and agree where they overlap? | C-CONSISTENCY 4 | Fig. 2a/2b |
| P-18 | Are independent units (crystals, loadings) stated? | C-STATISTICS 1 | methods |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | refinement model selection |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS 4 | Fig. 1, 3b |
| P-21 | Is a lower-symmetry or acentric model justified by a significance test on R factors, forbidden reflections and a symmetry check, not by a lower R alone? | ad hoc (XRD); benchmark W. C. Hamilton, Acta Cryst. 18, 502 (1965) | Table 1 |
| P-22 | Is the number of observed Raman lines allowed by the space group in the scattering geometry used? | ad hoc (Raman); benchmark R. Loudon, Adv. Phys. 13, 423 (1964) | Fig. 2 |
| P-23 | Are the effects of a solid, non-hydrostatic pressure medium at 5 K considered? | ad hoc (high pressure); benchmark N. Tateiwa and Y. Haga, Rev. Sci. Instrum. 80, 123901 (2009) | optics |
| P-24 | Is indirect-gap character shown by more than the loss of a PL line (absorption, PL efficiency, lifetime)? | ad hoc (PL); benchmark K. F. Mak et al., Phys. Rev. Lett. 105, 136805 (2010) | Fig. 3 |

Dropped core items: C-CONTROLS 2 (blinding, randomization) and C-STATISTICS 2 (significance thresholds): no sample allocation or hypothesis tests.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOI lookups); no correction or retraction was reported on those checked.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 5 (Telford 2023) | source of dTN/dp; basis for AFM-PM crossing; low-T XRD consistency; background | p. 2, 4, 7, 13 | matches | high |
| 7 (Pawbake 2023, Nano Lett.) | sole support for AFM ground state up to 6.5 GPa; prior work | p. 2, 3, 12 | matches | high |
| 21 (Langston 2025) | the stated room-temperature prior work; novelty comparison | p. 3 | matches | high |
| 15 (Pawbake 2023, PRB) | ambient Raman assignment; DFT approach | p. 3, 7, 16 | matches | medium |
| 14 (López-Paz 2022) | low-T XRD consistency; ambient Raman | p. 4, 7 | matches | medium |
| 28 (Hill 2000) | why polar order is unexpected | p. 7 | matches | low |
| 33 (Shen 2020) | pressure scale | p. 15 | matches | low |
| 6 (Badola 2026) | DFT approach, background | p. 2, 13, 16 | not checked (no identifier given) | low |

Background, low priority, not checked (no identifier given): 1-4, 8-13, 16-20, 22-27, 29-32, 34-37.

**Incomplete citations:** ref. 6 has no final page or full stop; ref. 35 is a program manual without a year.

**Relevant work not cited:** Kozlenko et al., Phys. Rev. B 114, 194107 (2026), doi:10.1103/q4f9-4bvz (online 14 October 2026, before this preprint): XRD and Raman on CrSBr under pressure and neutron diffraction of TN under pressure. A reader would expect it because it bears directly on the transition pressures and on the AFM-PM estimate. It appeared about three weeks before the preprint.
