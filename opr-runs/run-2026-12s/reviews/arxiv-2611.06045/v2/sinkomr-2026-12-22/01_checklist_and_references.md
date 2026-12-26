# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply; dropped: protection against expectation as a randomization/blinding question for samples (kept only as analysis-choice disclosure, P-7). Techniques: laser-driven decaying-shock compression with VISAR; in situ XRD on image plates; orientation indexing of single-crystal spots. Ad hoc items are written for the last two and VISAR.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis inputs available (spot positions, indices, code)? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry uncertainties with a stated model? | C-UNCERTAINTY | Fig. 3 |
| P-3 | Is calibration (geometry, wavelength) described? | C-UNCERTAINTY | p.3 |
| P-4 | Is there a null measurement (undriven or below-threshold shot, target without diamond)? | C-CONTROLS | Fig. 2 |
| P-5 | Are ordinary alternatives for the spots tested (Ta, Au, diamond, other carbon, background)? | C-CONTROLS | Fig. 2 |
| P-6 | Is each processing step (caking, spot picking) described, with raw data shown? | C-PROCESSING | Figs. 1C, 2 |
| P-7 | Are spot-selection and index-selection rules disclosed, with all unused spots accounted for? | C-STATISTICS | p.3 |
| P-8 | Is the fit tested against the rate of chance agreement? | C-STATISTICS | p.3 |
| P-9 | How many shots, and how many showed the signal? | C-STATISTICS | p.3 |
| P-10 | Is the evidence proportional to a tier-3 identification? | C-EVIDENCE | abstract |
| P-11 | Is there a second independent line of evidence? | C-EVIDENCE | abstract |
| P-12 | Do values, labels and figures agree with each other? | C-CONSISTENCY | pp.3–4, figures |
| P-13 | Are all indexed reflections allowed by the stated space group? Benchmark: symmetry of Ia-3 (Fig. 3A), computed in this review | ad hoc (indexing) | Figs. 1–3 |
| P-14 | Is one orientation matrix consistent with all spots attributed to one crystal? Benchmark: geometry (no source needed) | ad hoc (indexing) | p.3 |
| P-15 | Is each reflection's diffraction condition reachable with the stated beam bandwidth and divergence (excitation error reported)? Benchmark: unverified judgement | ad hoc (indexing) | p.3 |
| P-16 | Is the VISAR velocity record and the velocity-to-pressure conversion shown? Benchmark: unverified judgement | ad hoc (VISAR) | p.3 |
| P-17 | Are predicted patterns of the candidate and competing structures compared with the data? Benchmark: Millot et al. 2026, which overlays ambient and compressed phases | ad hoc (shock XRD) | Figs. 1–2 |

## Part B: Reference triage

Record checks: Crossref records looked up in this run with verify_citations.py.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 Sun et al. 2026, Innovation | P-T history, BC8 region, 6.95 g/cm³, Hugoniot references | pp.2, 4, 12 | matches | none | high |
| 5 Knudson et al. 2008 | Hugoniot used to map pressure; BC8 triple point | p.3 | matches | none | high |
| 15 Correa et al. 2006 | phase boundaries | pp.2, 3, 12 | matches | none | high |
| 25 González-Cataldo et al. 2021 | pressure window 830–1000 GPa | p.4 | matches | none | high |
| 26 Millot et al. 2026 | prior shock XRD without BC8 | p.2 | matches | none | medium |
| 3 Lazicki et al. 2021 | diamond to 2 TPa | p.2 | matches | correction (10.1038/s41586-022-04751-9): a melting curve in Fig. 1 was mis-scaled; does not touch the cited statement | medium |
| 17 Oganov and Glass 2006 | structure search finds BC8 | p.2 | matches | none | medium |
| 24 Shi et al. 2023 | Hugoniot references, pathway | pp.2, 12 | matches | none | medium |

Background, low priority: 1, 2, 4, 6, 7, 9–14, 16, 18–23, 29–32 (record found and matching). Reference 4's first automated search returned a wrong DOI; the correct record (10.1038/s41586-025-09035-6) matches. Reference 28 matches and carries a correction notice (10.1063/5.0311870); it is cited only for background. Reference 8 (a book chapter given by URL) not checked. References 33–42 belong to the missing supplement and were not checked.

Placeholders: "Funding: Examples:" (p.9). No "[ref]" placeholders. The caption citation "(27)" beside this work's density (p.12) appears misplaced.

Relevant uncited work: none identified.
