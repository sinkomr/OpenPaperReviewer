# Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. From C-CONTROLS, randomization and blinding are kept only as selection of shown spots; none other dropped.

Techniques: SERS spectroscopy (ad hoc items written), FEM electromagnetic simulation (written), reflectance spectroscopy (written), thin-film deposition and plasma etching (none; covered by core cards).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities (EF, peak areas, field integrals, thicknesses) carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1, 3, 6 |
| P-3 | Is there a blank or solvent-only substrate through the same procedure? | C-CONTROLS | Figs. 4, 5, S2, S3 |
| P-4 | Are ordinary alternatives (contamination, carry-over, carbonaceous bands, photochemistry) tested by measurement? | C-CONTROLS | Sec. Results |
| P-5 | Are baseline removal, peak-area and averaging steps described; is raw data shown? | C-PROCESSING | Figs. 3-6 |
| P-6 | Is the evidence for the exceptional (zM, single-molecule) claims strong enough? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values lie beyond established limits (molecules available at a given dose)? | C-EVIDENCE | Table 1, Figs. 4-6 |
| P-8 | Do numbers, samples, conditions and captions agree across the paper, and can they be recomputed? | C-CONSISTENCY | Methods, Table 1, captions, Figs. 3, 6 |
| P-9 | How many substrates and spots per condition, and how were shown spectra chosen? | C-STATISTICS | all spectra |
| P-10 | Is single-molecule detection tested statistically, for example with two analytes or isotopologues (benchmark: C-001)? | ad hoc (SERS) | Results, conclusion |
| P-11 | Is the enhancement factor defined, with the peak named and the basis (same dose, same acquisition) stated (benchmark: C-004)? | ad hoc (SERS) | Fig. 3 |
| P-12 | With p-aminothiophenol, is laser-driven conversion to DMAB considered in quantification (benchmark: C-002)? | ad hoc (SERS) | Figs. 3, 5, 6 |
| P-13 | Is the FEM model specified (materials data, thicknesses, boundaries, mesh convergence)? (unverified judgement) | ad hoc (FEM) | Figs. 1, 2 |
| P-14 | Is reflectance referenced to a stated standard, with a scale on the axis? (unverified judgement) | ad hoc (reflectance) | Fig. 1b |

## Part B: Reference triage

Records were looked up through Crossref (identifiers found by bibliographic search) and checked with `verify_citations.py`: all match; refs. 26 and 28 resolved first to supplement records, their titles agreeing.

| Ref. | Role | Where cited | Record / notices | Priority |
|---|---|---|---|---|
| 11 Le Ru 2006 | basis of the single-molecule test the paper mentions | intro | matches | high |
| 38 Huang 2010 | sole support for DMAB assignment | Results, p. 12 | matches | high |
| 23 Kwon 2023 | basis of the fabrication method | intro | matches | medium |
| 25 Zou 2026 | basis of the FEM procedure; stability and biocompatibility statement | Methods, conclusion | matches | medium |
| 39 Yaseen 2019 | support for sigmoidal response | Results, p. 14 | matches | medium |
| 40 Liu 2024 | support for sigmoidal response | Results, p. 14 | matches; publisher correction on record (doi:10.1039/d5en90005k, not opened) | medium |
| 10 Chirumamilla 2026 | prior zM detection (background benchmark) | intro | matches | medium |
| 9 Kaja 2021 | background on single-molecule substrates | intro | matches | low |

Background, low priority, records match, no notices found: 1-8, 12-22, 24, 26-37, 41, 42, and SI refs 1-2.

Incomplete citations: none found. The acknowledgment's "match statement to author names with a symbol" is leftover template text.

Relevant work not cited that a reader would expect: Bell et al., Angew. Chem. Int. Ed. 2020 (C-004), a consensus guide on SERS enhancement factors and good practice.
