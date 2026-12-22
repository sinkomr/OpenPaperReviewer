# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped: blinding/randomisation (C-CONTROLS 2, not meaningful for this instrument study; selection of data is covered by P-11), image duplication has no second image set to compare beyond Figs. 2, 3 and S8 (kept as P-9).

Techniques: temperature-dependent Raman spectroscopy; multi-Lorentzian peak fitting; thermomechanical (strain + Klemens) decomposition. Ad hoc items were written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code deposited and described? | C-AVAILABILITY | p.10 |
| P-2 | Do quoted quantities carry uncertainties with stated origin? | C-UNCERTAINTY | Tables S1-S4, 3.2 |
| P-3 | Are uncertainties of TEC, reference frequency and calibration carried into derived values? | C-UNCERTAINTY | 2.5, S10, S12 |
| P-4 | Is wavenumber calibration described and stable enough for ~1 cm^-1 comparisons between samples? | C-UNCERTAINTY | 2.3 |
| P-5 | Is there a control in which the effect should be absent (transfer of the same film)? | C-CONTROLS | 3.2 |
| P-6 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | 3.2, 3.4 |
| P-7 | Is every processing step described and are features robust to the choices? | C-PROCESSING | 2.4, S1-S3 |
| P-8 | Does strength of evidence match the size of each claim, with conclusions matched to results? | C-EVIDENCE | abstract, 4 |
| P-9 | Do values agree between text, tables and figures, and do separate measurements show separate data? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables S1-S4, S14 |
| P-11 | Are sample numbers, units of replication and exclusion rules stated? | C-STATISTICS | 2.3, S3 |
| P-12 | Is the laser-heating contribution to sample temperature checked? | ad hoc (temperature-dependent Raman); unverified judgement | 2.3 |
| P-13 | Is the substrate expansion used the one that sets the in-plane strain of the surface the ribbons touch? | ad hoc (thermal-mismatch analysis); benchmark C-008 | 2.5, S5 |
| P-14 | Does the intrinsic anharmonic model cover the processes known to shift the G mode? | ad hoc (thermomechanical decomposition); benchmark C-004 | 2.5 |
| P-15 | Is each parameter of the decomposition constrained by the data rather than by the fixed inputs? | ad hoc (thermomechanical decomposition); unverified judgement | 2.5, S10 |
| P-16 | Are linewidth trends tested against line-shape changes (unresolved components)? | ad hoc (peak fitting); unverified judgement | 3.4 |

## Part B: Reference triage

Record checks for 16 references with DOIs were run with `verify_citations.py`: 15 match; Guo 2022 lookup returned HTTP 429 and was confirmed through Crossref. No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| Guo 2022 [12] | benchmark comparison, linewidth precedent | 1, 3.4 | matches (Crossref) | high |
| Jiang 2009 [15] | source of the ribbon (CNT) TEC | 2.5, S5 | matches | high |
| Darawish 2025 [6] | coverage and row geometry | 1, 3.2 | matches | high |
| Darawish 2024 [7] | step-edge interaction; 1241/1235/1285 cm^-1 | 3.2 | matches | high |
| Klemens 1966/1975 [16,17] | theoretical basis | 2.5 | 1966 matches; 1975 not checked | medium |
| Talirz 2017 [33] | 1.4 eV gap | 3.4 | matches | medium |
| Yoon 2011 [35], Bonini 2007 [2] | linear Grüneisen relation | 2.5 | match | medium |
| NIST sapphire database [24] | source of substrate TEC | 2.5, S5 | not checked (no identifier) | medium |
| Pamato 2018 [26] | Au TEC | 2.5 | matches | medium |
| Overbeck 2019 [25] | RO substrate design | 2.2 | matches | medium |
| Liu 2019 [22] | graphite linewidth minimum | 3.4 | matches | medium |
| Linas 2015 [19] | strain/linewidth background | 1 | matches | low |
| Borin Barin 2019 [3], Cai 2010 [4], Chang 2014 [5] | method, background, analogy | 2, 3.2 | match | low |

Background, low priority (not individually checked, no DOI check run): Balkanski, Di Giovannantonio, Eilers, Geim, Gillen, Houtsma, Huang, Lee, Linden, Liu D., Raravikar, Rousset, Saito, Sheremetyeva, Son, Storn, Wilson, Zhang.

Incomplete citations: none found.

Relevant work not cited: none that a finding depends on. Linas et al. (cited) and Yoon et al. (cited) both treat graphene's own expansion as negative, which bears on the choice of a positive CNT surrogate (methods Topic 3).
