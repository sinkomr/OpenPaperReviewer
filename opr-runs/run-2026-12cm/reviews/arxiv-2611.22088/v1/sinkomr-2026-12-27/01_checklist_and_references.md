# Checklist and reference triage

## Part A: Checklist

Core cards all apply. Techniques: dynamic cantilever bending with charge measurement and harmonic analysis (ad hoc P-17 to P-20); Landau/electrostatic modelling (P-21); SS-PFM under tip load (P-22); DFT flexoelectric calculation (P-23).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY | whole paper |
| P-2 | Analysis (w, µ extraction) described well enough to repeat? | C-AVAILABILITY | Methods VII, S10, S11 |
| P-3 | Uncertainty stated on µ, w, A, G'? | C-UNCERTAINTY | Fig. 3, Table S1 |
| P-4 | Uncertainty carried into A (theory) and G'? | C-UNCERTAINTY | p.9 |
| P-5 | Gradient, charge and displacement calibration described? | C-UNCERTAINTY | Methods VII |
| P-6 | Is there a control where the effect should vanish (unpoled, paraelectric, dummy)? | C-CONTROLS | S12, S16 |
| P-7 | Blinding or fixed analysis? | C-CONTROLS | whole paper |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Fig. 3, 4 |
| P-9 | Every processing step described? | C-PROCESSING | S10, S11 |
| P-10 | Features robust to processing and fit choices? | C-PROCESSING | Fig. 3D, E |
| P-11 | Evidence in proportion for tier-3 claims? | C-EVIDENCE | abstract |
| P-12 | Do conclusions match results? | C-EVIDENCE | p.10-12 |
| P-13 | Same values across figures, tables, text? | C-CONSISTENCY | Fig. 1C, 3, S11, Table S1 |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY | p.6, p.9, Eq. 4 |
| P-15 | Number of specimens per condition? | C-STATISTICS | Methods II |
| P-16 | Scatter compatible with measurement? | C-STATISTICS | Fig. 3E |
| P-17 | Is the piezoelectric (asymmetric d) contribution to bending charge separated from flexoelectricity, given that sample flipping cannot do it? | ad hoc [C-001] | Fig. 3 |
| P-18 | Is surface/asymmetric piezoelectricity considered as a source of thickness scaling? | ad hoc [C-005] | p.5-6 |
| P-19 | Are clamp-induced axial stretch and its 2f piezoelectric charge excluded? | ad hoc; unverified judgement | S8 |
| P-20 | Is the harmonic amplitude tested against the expected power law over a decade of drive? | ad hoc; unverified judgement | S11 |
| P-21 | Does the thickness-resolved model satisfy the electrostatic boundary condition (D continuity, short circuit)? | ad hoc [C-004] | Eq. 1, Methods I |
| P-22 | Are tip-load effects on coercive voltage other than flexoelectricity excluded, with repeats? | ad hoc; unverified judgement | Fig. 2F |
| P-23 | Are DFT strain amplitudes above the numerical noise of the relaxation and are boundary conditions for the flexoelectric coefficient stated (fixed E or D)? | ad hoc [C-003] | Fig. 2C |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs found in Crossref in this run.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 Abdollahi 2018 | basis of the bimorph mechanism | p.5 | matches | none found | high |
| 12 Chu 2017 | support for 1e7 m-1 threshold; prior theory | p.3, 5 | matches | none found | high |
| 19 Hong 2013 | DFT benchmark | p.8 | matches | none found | high |
| 22 Narvaez 2015 | support for "unpoled" linearity and film sign | p.8, 11 | matches | none found | high |
| 20 Ma 2006 | source of f ~1-10 V; unpoled linearity | p.11, 16 | matches | none found | high |
| 13 Wang 2019 | support for high-gradient threshold | p.3, 5 | matches | none found | medium |
| 8 Wen 2025 | background | p.3 | volume/pages mismatch: cited Nat. Phys. 494, 3935; found 21, 1587-1593 | none found | low |
| 9 Wen 2025 | background | p.3 | volume/pages mismatch: cited Nat. Mater. 137, 1830; found 24, 1533-1537 | none found | low |

Background, low priority (record matches where checked: 1, 11, 15, 16, 23, 29; others not checked): 1-7, 10, 11, 15-18, 21, 23-32. Ref 1 has a published erratum (PRL 100, 199906) found in the Crossref search; only the universality background sentence leans on it.

- Citations in the text without an entry: none. Entries 15 and 25 are not cited in the text. Supplementary "[S1]", "[S2]" are listed as 31, 32.
- Relevant work not cited: Tagantsev and Yurkov, J. Appl. Phys. 112, 044103 (2012) [C-004], which treats the surface-piezoelectric contribution to bending with D continuity and short circuit, exactly the electrostatics missing from Eq. 1.
