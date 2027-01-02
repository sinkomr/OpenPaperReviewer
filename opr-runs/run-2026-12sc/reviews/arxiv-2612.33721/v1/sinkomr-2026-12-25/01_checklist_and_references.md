# Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure resistance (DAC), magnetometry, Raman, X-ray diffraction and equation of state. Ad hoc items were written for the first three and for XRD.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Data statement |
| P-2 | Do Tc, pressures and lattice values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 3-5 |
| P-3 | Is there a control in which superconductivity is absent? | C-CONTROLS | Transport |
| P-4 | Are alternatives (other phase, filament, contact artefact) tested by measurement? | C-CONTROLS | Superconductivity |
| P-5 | Are onset and zero criteria defined and stable to choice? | C-PROCESSING | Figs. 3, 5 |
| P-6 | Is exceptional-claim evidence more than one method? | C-EVIDENCE | 96 K |
| P-7 | Do conclusions match results? | C-EVIDENCE | Abstract, Conclusion |
| P-8 | Do values and samples agree across text and figures, and do derived numbers recompute? | C-CONSISTENCY | All |
| P-9 | Are independent samples counted and selection disclosed? | C-STATISTICS | Crystals #1-#7 |
| P-10 | Are zero resistance, field suppression and diamagnetic response all shown? | ad hoc (transport); benchmark Eremets et al., arXiv:2201.05137 | Figs. 3, Ext. 3-4 |
| P-11 | Is zero resistance stable against excitation current? | ad hoc (transport); unverified judgement | Ext. Fig. 4 |
| P-12 | Are Raman bands consistent with the space group's selection rules? | ad hoc (Raman); benchmark Burns et al. 1989, doi:10.1103/PhysRevB.40.6717 | Fig. 1e |
| P-13 | Is the ferromagnetic impurity quantified before intrinsic magnetism is read? | ad hoc (magnetometry); benchmark Puphal et al. 2023, doi:10.1103/PhysRevMaterials.7.014804 | Fig. 2b,c |
| P-14 | Is the structure known in the pressure and temperature range of the superconductivity? | ad hoc (XRD); unverified judgement | Fig. 4 |

No core card was dropped. Randomization and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage

Records of refs 1-3, 7-9, 13, 14, 23-29, 32, 44-46, 48-50 were looked up with verify_citations.py: all resolve and agree with the cited author and title or journal; refs 29 and 50 were flagged only for a year lost in text extraction. No retraction or correction was reported.

| Ref | Role | Where | Record | Notice | Priority |
|---|---|---|---|---|---|
| 8 | single-crystal precedent: no superconductivity; transport comparison | Intro, p. 3-4 | matches | none found | high |
| 46 | lattice constants; Ni impurities | p. 3, 4 | matches | none found | high |
| 45 | Ni impurities; spin glass | p. 4 | matches | none found | high |
| 9 | record comparison, 96 K | Abstract, Conclusion, Fig. 5 | matches | none found | high |
| 24 | membrane values and compression | p. 2, 5, 6, Fig. 5 | matches | none found | high |
| 25 | membrane values | p. 2, Fig. 5 | matches | none found | medium |
| 50 | Hg-1223 comparison | Fig. 5 | matches | none found | medium |
| 6, 7 | no superconductivity in powders | Intro | 7 matches; 6 has no DOI in the paper | none found | medium |
| 1, 2, 23 | background values and rate | Intro, p. 6 | matches | none found | medium |
| 32, 49 | bulk-modulus comparison | p. 5 | matches | none found | medium |
| 14 | prior high-pressure growth | p. 2 | matches | none found | low |

Other references (3-5, 10-13, 15-22, 26-31, 33-44, 47, 48, 51-53): background, low priority; none found to mismatch among those checked; those without identifiers not checked.

Incomplete citations: the supplementary-information sentence has a placeholder link. Ref. 25 is listed with a name order that differs in form from the others (cosmetic).

Relevant work not cited: Hayashida et al., arXiv:2509.03750 (states no zone-centre Raman modes in P4/mmm RNiO2); Di Cataldo et al., arXiv:2311.06195 (predicts pressure-induced superconductivity in an undoped infinite-layer nickelate); Parzyck et al., arXiv:2410.02007 (superconductivity in undoped NdNiO2 films).
