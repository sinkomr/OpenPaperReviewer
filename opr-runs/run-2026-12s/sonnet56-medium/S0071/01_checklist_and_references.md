# Checklist and references

## Part A: Checklist

Techniques: transient XUV reflection-absorption, BSE core-level modelling, SVD, coherent-phonon analysis (ad hoc items written for all four). Dropped: the C-CONTROLS item on randomization and blinding (does not plainly apply).

| Id | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the data behind Figs. 2-4 available? | whole paper |
| P-2 | C-AVAILABILITY | Are SVD, fit and FFT steps reproducible from the text or code? | SI Note 3; Figs. 2d, 3d, 4 |
| P-3 | C-UNCERTAINTY | Do reported values carry uncertainties with a stated basis? | time constants, 0.4 eV, 3.6 THz |
| P-4 | C-UNCERTAINTY | Are uncertainties carried into the derived statements? | 0.6 eV cutoff difference |
| P-5 | C-UNCERTAINTY | Are energy axis, time zero and time resolution calibrated and described? | SI Note 2 |
| P-6 | C-CONTROLS | Is there a null comparison (negative delay, fluence, off-resonance)? | Figs. 2-4 |
| P-7 | C-CONTROLS | Are ordinary alternatives to each headline interpretation tested? | p.6-11 |
| P-8 | C-PROCESSING | Is every processing step described? | SVD, smoothing of maps, offsets |
| P-9 | C-PROCESSING | Is unprocessed data shown for headline results? | Figs. 2-4 |
| P-10 | C-PROCESSING | Do features survive reasonable processing choices? | SVD, FFT |
| P-11 | C-EVIDENCE | Is the evidence strong enough for the claim? | headline claims |
| P-12 | C-EVIDENCE | Does more than one independent line support each headline claim? | p.11 |
| P-13 | C-EVIDENCE | Do conclusions match the results? | abstract, summary |
| P-14 | C-EVIDENCE | Is any value beyond established limits? | excitation density |
| P-15 | C-CONSISTENCY | Are values the same everywhere? | text vs captions vs SI |
| P-16 | C-CONSISTENCY | Can quoted numbers be recomputed? | period, density, cutoffs |
| P-17 | C-CONSISTENCY | Do figures show what the text says? | Figs. 2-4, S2, S3 |
| P-18 | C-CONSISTENCY | Do panels shown as separate data differ? | Figs. 2-3, S2 |
| P-19 | C-STATISTICS | Are numbers of samples, scans and repeats stated? | methods |
| P-20 | C-STATISTICS | Are effect sizes given against noise? | Fig. 4 |
| P-21 | C-STATISTICS | Are analysis choices disclosed? | energy windows of traces |
| P-22 | C-STATISTICS | Does the scatter fit the stated measurement? | Figs. 2d, 3d, 4a |
| P-23 | ad hoc | Do spin-orbit partner transitions behave consistently (same final states; 3:2 weight)? | Fig. 3; benchmark: unverified judgement |
| P-24 | ad hoc | Does the core-level theory reproduce the ground state before being used for excited states? | Fig. S3; benchmark: unverified judgement |
| P-25 | ad hoc | Are pump heating, damage and lattice contributions assessed at the fluence used? | SI Note 2; benchmark: unverified judgement |
| P-26 | ad hoc | Are SVD components treated as mathematical, not physical species, unless a model fixes the rotation? | SI Note 3; benchmark: van Stokkum et al. 2004 (C-013, unverified judgement) |
| P-27 | ad hoc | Is a coherent-phonon peak tested against noise and FFT resolution? | Fig. 4; benchmark: unverified judgement |
| P-28 | ad hoc | Is time zero fixed independently before a cosine/sine phase is used? | p.10; benchmark: Zeiger et al. 1992 (C-007) |

## Part B: Reference triage

Record checks were made by bibliographic search in Crossref. Reference 19 carries a publisher correction (2023-09-13); no claim here depends on the corrected content as far as the preprint shows.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 18 Lee 2019 | sole support for phonon assignment and frequency range | p.10 | matches | none found | high |
| 17 Tulyagankhodjaev 2023 | exciton mobility, motivation | p.2, 4 | matches | none found | medium |
| 36 Clancy 2012 | sole citation for Se 3d splitting | p.8 | matches | none found | high |
| 19 Xing 2022 | one of several, charge density waves in Re6Se8Cl2 | p.2 | matches | correction | medium |
| 5 Zhong 2018 | gap, structure | p.4 | matches | none found | medium |
| 24 Shih 2024 | CBM position | p.4 | matches | none found | medium |
| 37, 38 Zeiger; Stevens | DECP theory | p.10 | matches | none found | medium |
| 35 Rossi 2025 | basis of band-gap renormalization | p.6 | matches | none found | medium |
| 39 Adelman 2025 | hole-mediated phonons analogy | p.10 | matches | none found | medium |
| 40 Li 2020 | listed, never cited in the text | list | matches | none found | high (relevant to VB dispersion) |
| 6 Kim 2020 | listed with charge-density-wave sentence | p.2 | matches | none found | low |

Background, low priority (records match or not checked): 1, 4, 7-9, 11-13, 15, 16, 20, 22-26, 28, 29, 31-34, 41; not checked (lookup rate-limited): 2, 3, 10, 14, 21, 27, 30.

**Incomplete or placeholder citations:** none with placeholder text. Entries 40 and 41 are not cited in the text. In the SI, reference 6 is cited for the carrier density.

**Uncited relevant work:** Li et al. 2020 (ARPES of the Re6Se8Cl2 valence band), which is in the list but not used (C-001).
