# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulsed-beam bright-field UEM (items written), geometric phase analysis (items written), Fourier demodulation of low-dose images (items written), phase-field and elasticity comparisons (covered by GPA items).

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available now? | C-AVAILABILITY | p. 17 |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Are there laser-off, unpumped and post-run controls? | C-CONTROLS | Figs. 3–5 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 5; ED 3 |
| P-5 | Is every processing step described and results shown from raw data? | C-PROCESSING | Methods, SI |
| P-6 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusions |
| P-7 | Is more than one independent line of evidence offered? | C-EVIDENCE | headline claims |
| P-8 | Do samples, numbers and figures agree across sections, and recompute? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of independent regions and repeats stated? | C-STATISTICS | all results |
| P-10 | UEM: is image resolution or distortion at positive delays checked for pump-induced fields (photoemission, lensing)? Benchmark: Zandi et al., Nat. Commun. 11, 3001 (2020). | ad hoc | Fig. 3 |
| P-11 | UEM: is the specimen temperature at the repetition rate and fluence used estimated or measured? Benchmark: unverified judgement. | ad hoc | Figs. 3–5 |
| P-12 | GPA: is the filter resolution stated and are features compared with models processed identically? Benchmark: Hÿtch et al., Ultramicroscopy 74, 131 (1998) (record only; unverified judgement). | ad hoc | Fig. 2, ED 3 |
| P-13 | Stroboscopic recovery: is the recovered state compared position by position with an unpumped reference? Benchmark: unverified judgement. | ad hoc | Figs. 3–5 |

No core card was dropped.

## Part B: Reference triage

Record checks by scripts/verify_citations.py, 18 references with DOIs; all "matches". Notices: ref 1 carries a corrigendum (doi:10.1038/nature17420) and ref 11 a correction (doi:10.1038/s41563-024-02044-2); neither text was obtained.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 | theoretical basis of the mechanism; magnetic-skyrmion comparison | p. 1, 5, 6 | matches | high |
| 14 | theoretical basis (non-Volterra) | p. 1, 5, 6 | checked through OpenAlex and Crossref | high |
| 23 | fluence thresholds and optical constants | p. 10, 13 | matches | high |
| 11 | labyrinthine state excluded; supercrystal fluence | p. 2, 8, 10 | matches | medium |
| 6 | supercrystal conversion | p. 2, 9, 10 | matches | medium |
| 12 | dislocations seed switching | p. 1, 6 | matches | medium |
| 13 | switching from phase boundaries | p. 1, 6 | checked through OpenAlex | medium |
| 1 | vortex structure and period | p. 1, 2 | matches; corrigendum | medium |
| 19 | photo-assisted fatigue | p. 2, 12 | matches | low |
| 16 | collective vortex dynamics | p. 2 | matches | low |
| 57 | plasma-lensing timing | p. 13 | matches | low |

Background, low priority (record matches where a DOI was checked: 17, 18, 21, 32, 33, 41, 43, 45, 47; others not checked): refs 2–5, 7–10, 17, 18, 20–22, 24–46, 47–56, 58–73.

Incomplete or placeholder citations: none seen.

Relevant work not cited: Zandi et al., Nat. Commun. 11, 3001 (2020), on transient lensing by photoemitted electrons in ultrafast electron microscopy, bears on the +20 ps contrast measurement.
