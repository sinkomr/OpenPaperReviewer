# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: AFM topography, AM-KPFM, XPS, STXM, STM, DFT. Ad hoc items were written for all six. No core card was dropped. There are no user concerns.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Do heights, SP, oxide thickness carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2-4, S3, S7, Table S1 |
| P-3 | Are instruments calibrated (tip work function, height scale, STM z, XPS energy)? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where each effect should be absent? | C-CONTROLS | graphene far from flakes; 1L on another substrate; inert-atmosphere ageing |
| P-5 | Were analysis choices protected from expectation (region choice)? | C-CONTROLS | RMS, SP regions |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | 1L SP front, STXM O map, STM 1L rows, graphene pits |
| P-7 | Is every processing step described and are raw data shown (FFT, smoothing, levelling, normalization)? | C-PROCESSING | Figs. 2d, 4c-e, S7 |
| P-8 | Is the evidence proportionate for the new pathway and new distortion? | C-EVIDENCE | Fig. 5, Fig. 4 |
| P-9 | Do two independent methods support each headline? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results in strength? | C-EVIDENCE | abstract, conclusions |
| P-11 | Do values agree with established limits (interlayer spacing)? | C-EVIDENCE | Fig. 4b |
| P-12 | Are the same samples and values used everywhere; can derived numbers be recomputed; do figures show what the text says? | C-CONSISTENCY | Fig. 3 vs Table S1; Fig. S7; XPS thickness |
| P-13 | How many flakes and monolayers were followed? | C-STATISTICS | all ageing data |
| P-14 | Is the AFM height reference stable and are tapping-mode height offsets controlled (amplitude, setpoint, tip)? Benchmark: tapping-mode thickness can shift by up to about 1 nm with free amplitude [C-007] | ad hoc (AFM) | Figs. S7a, Table S1 |
| P-15 | Is the KPFM mode quantitative at the feature sizes used, or does cantilever averaging mix neighbouring potentials? Benchmark: FM is preferable to AM for quantitative SP [C-008] | ad hoc (KPFM) | Figs. 1, 3, S4-S7 |
| P-16 | Is the SP reference stable, and are changes separable from reference drift? Unverified judgement | ad hoc (KPFM) | S7b, Table S1 |
| P-17 | Are XPS oxide thicknesses given with formula, emission angle and densities? Unverified judgement | ad hoc (XPS) | p. 14 |
| P-18 | Is the STXM O map an edge-jump quantity that removes non-oxygen absorption? Unverified judgement | ad hoc (STXM) | Fig. 2d, S8 |
| P-19 | Is an STM image compared with a simulated LDOS image, not with atomic positions? Benchmark: tunnelling current follows the surface LDOS at the tip [C-009] | ad hoc (STM/DFT) | Fig. 4f, g |
| P-20 | Are compared STM images taken at the same temperature and bias? Unverified judgement | ad hoc (STM) | Fig. 4c-e |
| P-21 | Do the calculated phases correspond to the system measured (substrate, CDW, energetics of formation)? Unverified judgement | ad hoc (DFT) | Fig. 5 |

## Part B: Reference triage

The paper prints no DOIs. Records below were looked up by title in OpenAlex or Zenodo on 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 39 Martincova 2020 | theory basis for S-to-O substitution and SO2 release | p. 25; SI p. 57 | matches (10.1088/2053-1583/ab9dd4) | none seen | high |
| 37 Altvater 2021 | KPFM contrast of pristine vs oxidized; tip removal of oxide; proximity | pp. 9, 16, 17, 23 | matches (10.1021/acs.nanolett.1c01655) | none seen | high |
| 50 Tilak 2024 | prior proximity coupling | p. 23 | matches (10.1038/s41467-024-51608-y) | none seen | high |
| 38 Chamlagain 2017 | Ta2O5 high-k gate, XPS assignment | pp. 3, 13 | matches (10.1088/2053-1583/aa780e) | none seen | high |
| 9 Yu 2015 | degradation of thin flakes | pp. 3, 4, 24 | matches (10.1038/nnano.2014.323) | none seen | medium |
| 10 Tsen 2015 | degradation by oxidation | pp. 3, 4, 24 | matches (10.1073/pnas.1512092112) | none seen | medium |
| 46 Gao 2016 | comparison: MoS2/WS2 monolayer aging | pp. 9, 24 | matches (10.1021/acsnano.5b07677) | none seen | medium (abstract) |
| 43 Zhao 2018 | oxidation as main mechanism | pp. 4, 24 | matches (10.1088/2053-1583/aaa104) | none seen | low |
| 44 Femi-Oyetoro 2021 | edges and wrinkles degrade first; TMD degradation | pp. 7, 8 | matches (10.1002/admi.202101188) | none seen | low |
| 47 Lutsyk 2023 | Star-of-David cluster | p. 13; SI | matches (10.1007/s12274-023-5876-7) | an erratum exists (10.1007/s12274-023-6018-y) [C-013], record only, text not opened; no verdict rests on ref. 47 | low |

Other references (1-8, 11-36, 40-42, 45, 48, 49, 51-65, SI-only references): background or method, low priority; records not checked (no DOI printed).

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** Bekaert et al., "Enhanced superconductivity in few-layer TaS2 due to healing by oxygenation", Nano Lett. 20, 3808 (2020) [C-010]: reports O incorporation on S sites in few-layer 2H-TaS2 with a thickness-dependent rate, directly relevant to the S-to-O pathway (different polytype).
