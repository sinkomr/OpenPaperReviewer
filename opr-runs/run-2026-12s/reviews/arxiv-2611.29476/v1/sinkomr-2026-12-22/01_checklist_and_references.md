# Checklist and reference triage

## Part A: Checklist
Core cards (all seven apply). Dropped: the randomization/blinding item of C-CONTROLS (no allocation to groups).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis details available? | C-AVAILABILITY | data statement, SI |
| P-2 | Do headline quantities carry uncertainties and calibration? | C-UNCERTAINTY | Fig. 2h, 3 |
| P-3 | Is there a control without the VMT electrolyte and is it null? | C-CONTROLS | Fig. S22 |
| P-4 | Are ordinary alternatives for the capacitance and degradation tested? | C-CONTROLS | Fig. 3, 4a |
| P-5 | Are processing steps and optical-model steps described? | C-PROCESSING | Fig. 2h, 4a, SI |
| P-6 | Is the evidence proportional to each claim and are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-7 | Does more than one method support each headline claim? | C-EVIDENCE | 28 nm, conductivity |
| P-8 | Are values the same everywhere and recomputable? | C-CONSISTENCY | abstract, text, SI |
| P-9 | Do figures show what the text says, and distinct data? | C-CONSISTENCY | all figures |
| P-10 | How many devices, and how were shown devices chosen? | C-STATISTICS | Figs. 3, S19, S20, S23 |
| P-11 | Is Coulombic efficiency physical (≤100 % in steady cycling) wherever capacitance is taken from discharge? | ad hoc (GCD), benchmark Noori et al. [C-014] | Fig. 3d, S19 |
| P-12 | Are normalisations (area, volume, one or two electrodes) stated and consistent with compared work? | ad hoc (MSC metrics), benchmark Noori et al. [C-014], Kyeremateng et al. [C-015] | Eqs. 1-7, Table S1 |
| P-13 | Are device metrics reported on the footprint and complete active volume as well as electrode volume? | ad hoc (MSC metrics), benchmark [C-015] | Table S1 |
| P-14 | Are humidity and temperature controlled for a hydrated-clay electrolyte? | ad hoc (solid ionics), unverified judgement | Figs. 3, S24, S25 |
| P-15 | Is an optically derived conductivity checked against an electrical measurement? | ad hoc (ellipsometry), unverified judgement | Fig. 2h, 4a |

Techniques with ad hoc items: galvanostatic charge-discharge, micro-supercapacitor metrics, solid-state ionics, imaging ellipsometry.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 11 | basis of etching method | p.4, 9, 11 | matches | none seen | high |
| 32 | basis of deposition; 6.5 nm | p.4, 9, 11 | matches | none seen | high |
| 38 | basis of the ellipsometry method | p.5, 9, 12 | matches | none seen | high |
| 18 | basis of VMT synthesis; lateral transport | p.2, 3, 7, 11 | matches | none seen | high |
| 43 | comparison (Table S1) | p.6, SI | matches | none seen | high |
| 44 | comparison (Table S1) | p.6, SI | matches | none seen | high |
| 3 | comparison (Table S1) | p.6, SI | matches | none seen | high |
| 12 | comparison (Table S1) | p.2, 6, SI | matches | none seen | high |
| 35 | wet etching preserves fidelity | p.4 | matches | none seen | medium |
| 15 | encapsulation increases volume | p.2 | matches | none seen | medium |
| 51, 52 | thermally activated 2D-channel transport | p.7 | matches | none seen | medium |
| 27 | hydration and temperature | p.3, 7 | matches | none seen | medium |

Records were looked up with Crossref and `verify_citations.py`; 61 references have a DOI match. No DOI was retrieved for ref. 23 (HTTP 429). The notice check failed with HTTP 429 for refs. 16, 25, 29, 50 and 57 (background). No mismatch or notice was reported for the others: 1, 2, 4-10, 13, 14, 17, 19-22, 24, 26, 28, 30, 31, 33, 34, 36, 37, 39-42, 45-49, 53-56, 58-62 (background, low).

- Incomplete citations: none. Refs. 39 and 40 duplicate refs. 1 and 2.
- Relevant work not used in the comparison: all-solid-state LiPON on-chip supercapacitors (ref. 15, cited in the introduction only) [C-006]; a 75 mWh/cm3 MXene MSC (ref. 35, cited for patterning only) [C-010].
