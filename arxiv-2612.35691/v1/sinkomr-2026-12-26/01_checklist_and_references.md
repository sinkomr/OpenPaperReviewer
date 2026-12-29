# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: scanning light-sheet volumetric imaging, 3D particle tracking with local F estimation, capacitive force and LVDT sensing. Ad hoc items are written for the first two; force sensing is covered by the core cards. No core card is dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties? | C-UNCERTAINTY | Figs. 5-8 |
| P-3 | Are calibrations described with their references? | C-UNCERTAINTY | App. B, C |
| P-4 | Are uncertainties carried into W? | C-UNCERTAINTY | Eq. 8, Fig. 8 |
| P-5 | Is there a null or control for each headline effect? | C-CONTROLS | Secs. 3.1-3.2 |
| P-6 | Is each processing step described and its robustness shown? | C-PROCESSING | App. D-G |
| P-7 | Does each conclusion match a specific result? | C-EVIDENCE | Abstract, Sec. 4 |
| P-8 | Is more than one independent line of evidence offered? | C-EVIDENCE | headline claims |
| P-9 | Do values and descriptions agree across sections? | C-CONSISTENCY | whole paper |
| P-10 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 5-8, 11 |
| P-11 | Is the number of independent samples stated? | C-STATISTICS | Figs. 5-8 |
| P-12 | Is the local-F error characterized with particle spacing and neighbour number, not det(F) alone? (benchmark: Benkley et al. [51], doi:10.1007/s11340-023-00981-8) | ad hoc | Sec. 3.2, App. D |
| P-13 | Is the shear modulus consistent with published values for this recipe, or the difference explained? (benchmark: Livne et al. [42], arXiv:0807.4866) | ad hoc | Fig. 6, Eq. 8 |
| P-14 | Is the sequential-scan time-skew correction validated on a known motion? (unverified judgement) | ad hoc | App. F, G |
| P-15 | Is the achieved volume rate related to the speed of the event imaged? (unverified judgement) | ad hoc | Secs. 2.4, 3.3 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references that have a DOI or arXiv identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] | basis of optics, segmentation, linking, reference mapping | pp. 2, 3, 5, 11, 15, 16 | matches as arXiv:2507.19406 (cited as PRL 2026; arXiv record is 2025) | none seen | high |
| [51] | basis of F estimation | p. 10 | matches (doi:10.1007/s11340-023-00981-8) | none seen | high |
| [28] | volumetric measurement in transparent materials | p. 2 | matches | none seen | medium |
| [30] | hydrogel used in brittle fracture; 3D crack fronts | pp. 2, 3 | matches | none seen | medium |
| [42] | hydrogel used in brittle fracture | p. 3 | matches | none seen | medium (reports the modulus of this recipe) |
| [46] | hydrogel used in brittle fracture | p. 3 | matches | none seen | medium |
| [48] | hydrogel used in brittle fracture | p. 3 | matches | none seen | medium |

Background, low priority: [1]-[27], [29], [31]-[33], [35]-[41], [43]-[45], [47], [49], [50], [52]. Of those looked up, [7] differs only in that the list prints the first author as "Doorn" for "van Doorn"; the others matched. Those without a DOI or arXiv identifier in the list and not looked up are not checked.

Placeholders: [4] and [17] print "???". No "[ref]" placeholders in the text. No uncited work is named.
