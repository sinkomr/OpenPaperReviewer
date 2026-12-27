# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: WAXS/SAXS with radiation dose estimation, and XPCS two-time analysis. Ad hoc items are written for both. No core card was dropped; the animal-study items of C-CONTROLS (randomization, blinding) are of little weight here.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p9 |
| P-2 | Are calibrations and uncertainties given and propagated? | C-UNCERTAINTY | Table 1, Figs. 3, 5 |
| P-3 | Is there a control where the effect is absent, and is it shown to be? | C-CONTROLS | 24/98 Gy/s; empty cell |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS, C-EVIDENCE | p5-7 |
| P-5 | Are processing and fitting choices stated? | C-PROCESSING | Figs. 2-5 |
| P-6 | Do values and samples agree everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Do figures show what the text says, with separate data for separate conditions? | C-CONSISTENCY | Figs. 2-5 |
| P-8 | Are conclusions no stronger than the results, with independent support? | C-EVIDENCE | Abstract, Summary |
| P-9 | Are replicates and scatter reported? | C-STATISTICS | all |
| P-10 | Is the absorbed dose computed with the illuminated area and energy absorption, and checked against flux measurement? | ad hoc; benchmark Jeffries et al. 2015 (unverified: not opened) | Eq. 2 |
| P-11 | Are radiolysis effects of the solvent (radicals, gas) considered for aqueous samples? | ad hoc; unverified judgement | p5-6 |
| P-12 | Are time-dependent static intensity and gas/flow artefacts excluded before XPCS dynamics are read as material dynamics? | ad hoc; unverified judgement | Fig. 4 |
| P-13 | Are fitted relaxation times within the accessible delay window, with baseline and contrast stated? | ad hoc; unverified judgement | Fig. 5 |
| P-14 | Is a heterodyne interpretation tested (q dependence of the oscillation frequency)? | ad hoc; benchmark Li et al. 2023 (C-002) | Fig. 4 |

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 Thavayogarajah 2026 | sole support: synthesis, initial stability | p2, p8 | matches | none found | high |
| 16 Jeffries 2015 | basis of dose formula | p3 | matches | none found | high |
| 17 XCOM | source of μ/ρ | p3 | database, cited with 2010 date; not checked | none | high |
| 24 Golitsyn 2019; 25 Takahashi 1973 | PEG peak positions and indices | p5 | matches | none found | medium |
| 26 Li 2023 | heterodyne; γ > 1 and stress | p6-7 | matches | none found | high |
| 15 Karina 2025; 27 He 2024; 28 He 2025 | heterodyne | p6 | 27, 28 match; 15 found only as preprint 10.21203/rs.3.rs-4619225/v1 (published record not looked up further) | 27 has a correction (10.1073/pnas.2415902121), content not read | medium |
| 20 Lehmkühler 2021 | XPCS basis | p3-4 | matches | none found | low |

Background, low priority (record matched or confirmed by Crossref search unless noted): 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 18, 19, 21, 22, 23, 29.

Incomplete or placeholder citations: the data link "[INSERT ZENODO LINK]"; the truncated "Supporting information" sentence. Ref. 11 as titled concerns radiation-assisted oxidation of gold nanoparticles.

Relevant uncited work: none named (none was opened in this run that a reader would require).
