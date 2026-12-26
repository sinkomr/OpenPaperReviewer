# Checklist and reference triage

Techniques: PLD growth, XRD, TEM, AFM, Raman, XPS, UV-Vis, PL, MSM photodetector characterisation. Ad hoc items are written for XRD/Raman phase identification, photodetector metrology and optical spectroscopy.

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Table 1, XRD, AFM, Raman, XPS |
| P-3 | Is the optical power calibration described? | C-UNCERTAINTY | Fig. 6 |
| P-4 | Is there a control (bare sapphire, repeat film, repeat device) for each main effect? | C-CONTROLS | growth, devices |
| P-5 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | gain, onset, PL |
| P-6 | Are processing steps (Tauc, peak fits, PL normalisation) described? | C-PROCESSING | Figs. 4, 5 |
| P-7 | Does each conclusion match a shown result? | C-EVIDENCE | abstract, conclusions |
| P-8 | Is each headline claim backed by independent measurements? | C-EVIDENCE | phase, mechanism |
| P-9 | Are values consistent across text, table and figures, and recomputable? | C-CONSISTENCY | Table 1, Fig. 6 |
| P-10 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4, 6 |
| P-11 | Is the number of independent films and devices stated? | C-STATISTICS | whole paper |
| P-12 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 5, 6 |
| P-13 | Is absence of amorphous GeO2 shown by a probe sensitive to it where the substrate does not overlap? | ad hoc (benchmark: C-013, C-002) | phase purity |
| P-14 | Are in-plane epitaxial relations shown (phi scans or indexed diffraction)? | ad hoc (unverified judgement) | heteroepitaxy |
| P-15 | Are responsivity and D* quoted with irradiance, and is noise measured rather than inferred from dark current? | ad hoc (unverified judgement; the field guideline cited by the paper as [36] could not be opened) | Table 1 |
| P-16 | Are rise and fall times taken from a signal that reaches steady state and returns to baseline? | ad hoc (unverified judgement) | Fig. 6g-i |
| P-17 | Is PL excitation above the gap when absence of band-edge emission is concluded? | ad hoc (benchmark: C-001) | Fig. 5b |

No core card was dropped.

## B. Reference triage

All 46 records were checked by DOI (DOIs taken from the Crossref reference list of the published version) with `verify_citations.py`: 46 match by first author and year, and by title for 44; the titles of [18] and [40] contain markup and were not matched automatically. Notices: a correction is registered on [10] (10.1002/adom.202202138) and on [19] (10.1063/5.0088164); neither carries a key claim.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [13] Mengle 2019 | theoretical basis: gap and selection rules | Results, optical | matches | high |
| [21] Deng 2021 | prior PLD on m-plane; growth temperature | Intro, p. 8 | matches | high |
| [22] Suzuki 2025 | prior PLD on c-plane; absorption | Intro, p. 8, 14 | matches | high |
| [20] Deng 2022 | prior phase-pure c-plane film; 5.12 eV, strain | Intro, p. 14 | matches | high |
| [9] Wei 2025 | prior 213 nm detector | Intro | matches | medium |
| [43] Qin 2021 | analogy for PL-gain link; gain mechanism | p. 21 | matches | high |
| [29] Galazka 2025 | anisotropic onsets; bulk PL | p. 15-17 | matches | medium |
| [37]-[40] | rejection-ratio benchmark | p. 18 | matches | medium |
| [3], [44]-[46] | responsivity benchmark | p. 21 | matches | medium |
| [4]-[7] | material properties | Intro | matches | medium |
| [10]-[12] | state of commercial detectors | Intro | matches ([10] has a correction) | medium |

Background, low priority: [1], [2], [8], [14]-[19] ([19] has a correction), [23]-[28], [30]-[36], [41], [42].

Incomplete citations: none found. Relevant uncited work: the UV-C photodetector roadmap (C-012), which states that AlGaN and SiC photodiodes are sold commercially; and literature on the amorphous GeO2 Raman band (C-013).
