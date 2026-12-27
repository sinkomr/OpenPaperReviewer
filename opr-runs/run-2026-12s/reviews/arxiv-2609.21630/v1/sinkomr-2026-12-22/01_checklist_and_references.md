# Checklist and reference triage

## Part A: Checklist

Techniques: VB- ODMR mapping and field inversion (ad hoc items); MFM of vortex disks (ad hoc item); magnetostatic edge-charge modelling (ad hoc item); PL and AFM (no items).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis accessible? | C-AVAILABILITY | data statement |
| P-2 | Do headline numbers carry uncertainties and calibration? | C-UNCERTAINTY | 11.2 mT, 0.9 mT, Meff |
| P-3 | Is there a null where the effect should be absent? | C-CONTROLS | zero-field map |
| P-4 | Are alternatives tested, not only argued? | C-CONTROLS, C-EVIDENCE | model comparison, sign |
| P-5 | Are processing steps described and robust? | C-PROCESSING | filtering, registration, profile |
| P-6 | Do text, captions and figures agree? | C-CONSISTENCY | Figs. 3, 4 |
| P-7 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Is the number of devices stated and do statistics support comparisons? | C-STATISTICS | one disk, RMS comparison |
| P-9 | Is the effect of field components transverse to the c-axis on the splitting treated? | ad hoc; spin Hamiltonian, C-004 | Eqs. 4-7 |
| P-10 | Is the sensor-sample standoff determined before field amplitudes are turned into magnetization? | ad hoc; C-002, C-003 | Meff |
| P-11 | Is the sign of the field measured, or taken from a model and said to be so? | ad hoc; C-002 | Fig. 4b |
| P-12 | Is the vortex state identified by a positive signature, separated from topography? | ad hoc; C-007 | Fig. 3b |

Dropped from core cards: protection against expectation (no allocation or blinding is meaningful for a single-device mapping).

## Part B: Reference triage

Record check of all 26 references by DOI (verify_citations.py): 26 match; no notices reported.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 25 Guslienko 2001 | theoretical basis (surface charge, vortex) | pp. 7, 13 | high |
| 16 Healey 2023 | basis of splitting formula | pp. 9-10 | high |
| 10 Vaidya, 11 Liu | basis of splitting formula (reviews) | pp. 6, 9-10 | medium |
| 22 Healey 2024, 23 Stern 2022 | basis of fit function | p. 6 | medium |
| 26 Hug 1998 | support for vortex reading of MFM | p. 8 | medium |

Background, low priority (all records match): 1-9, 12-15, 17-21.

Incomplete citations: none as placeholders; reference 24 (Kumar 2022) is listed and never cited in the text.

Relevant work not cited: Tetienne et al., quantitative NV stray-field imaging of a permalloy vortex disk (arXiv:1309.2171) [C-005]; a reader would expect it as the established quantitative benchmark for this sample type. Shinjo et al. 2000, MFM observation of permalloy vortex cores [C-007].
