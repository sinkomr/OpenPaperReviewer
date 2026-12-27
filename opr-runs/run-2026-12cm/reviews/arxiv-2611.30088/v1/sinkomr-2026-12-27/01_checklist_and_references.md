# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (C-STATISTICS items 2 and part of 3 on significance tests dropped: no statistical test is used; C-CONTROLS item 2 dropped as a separate item, no randomisation applies to single spectra).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available or re-creatable? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties (peak positions, U, FWHM)? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is the energy calibration (EF) and its temperature dependence described? | C-UNCERTAINTY | p.3, Fig. 3 |
| P-4 | Is there a control for T dependence not intrinsic to the electronic structure? | C-CONTROLS | Fig. 3 |
| P-5 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | Results |
| P-6 | Are normalisation, FD division, broadening and model DOS described and robust? | C-PROCESSING | Figs. 1, 3, 4 |
| P-7 | Is evidence in proportion, with independent support? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, summary |
| P-9 | Are values and sample names the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-11 | Number of samples and reproducibility stated? | C-STATISTICS | p.3 |
| P-12 | Are sample identity, phase purity and air exposure established for the measured material? | ad hoc (PES of powders/scraped surfaces) | p.3 |
| P-13 | Is the chemical potential / charging / surface photovoltage controlled in a non-metal (reference metal in contact, photon-flux dependence)? | ad hoc (PES of semiconductors) | Fig. 3 |
| P-14 | Are photoionisation cross sections of all contributing shells, including semicore-derived weight of the heavy cation, included (especially HAXPES)? | ad hoc (HAXPES) | Fig. 1 |
| P-15 | Is the U estimate accompanied by a quantitative fit metric, alignment treatment and magnetic state? | ad hoc (DFT+U comparison) | Fig. 1b |

Benchmarks for ad hoc items: P-13, the paper's own ref. [29] gives only context; no source was opened that states the control, so P-13 is unverified judgement. P-14: Takegami et al., Phys. Rev. B 99, 165101 (2019), abstract (C-006). P-12: Yamane et al., arXiv:2412.09093, which reports the compound as highly air-sensitive (C-001). P-15: unverified judgement.

## Part B: Reference triage

Record checks by `verify_citations.py` and Crossref.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 12 Yamane | sample, structure, transport (sole support) | pp.2, 3, 7 | matches (doi:10.1107/S2053229625002281) | none found | high |
| 9 Ochi | theoretical basis; U = 3 eV; prediction | pp.2, 5, 6 | matches; year printed 2024, record 2025 | none found | high |
| 22 Yang | U = 3.5 eV for La3Ni2O7 | p.4–5 | matches; venue printed "Nature", record Nature Communications | none found | high |
| 28 Yokoya | plausibility of 150 meV broadening | p.7 | matches | none found | high |
| 24 Takegami | La3Ni2O7 comparison | p.5 | matches | none found | medium |
| 20 Takegami | HAXPES cross sections | p.4 | matches | none found | medium |
| 25 Matthew & Devey | method basis | p.6 | authors printed "Matthews"; record doi:10.1088/0022-3719/7/17/004 | none found | medium |
| 26, 27 Wertheim | method basis (valence bands) | p.6 | matches | none found | medium |
| 29 Liu | La3Ni2O7 resistivity anomaly | p.7 | matches | none found | medium |
| 21 Yeh & Lindau | cross sections | p.4 | matches; printed "Lidau" | none found | medium |

Background, low priority: [1]–[8], [10], [11], [13]–[19]. [1]–[7], [9]–[11] with DOIs match their records; [8] arXiv:2403.11713 exists (no year printed). [13]–[19] not checked. [7] is printed "Narure". [23] duplicates [10] and is not cited in the text.

Incomplete citations: the La3Ni2O7 value "around 50 meV" (p.5) has no citation.

Uncited relevant work: none named.
