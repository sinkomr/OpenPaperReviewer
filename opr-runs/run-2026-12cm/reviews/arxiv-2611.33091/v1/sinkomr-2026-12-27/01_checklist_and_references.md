# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: 3D confocal particle tracking; solvatochromic contact imaging with a Princen force law; index and density matching; AO-to-Morse mapping with Langevin dynamics; Irving-Kirkwood local stress; topological cluster classification (TCC). Ad hoc items are written for contact-force imaging, sedimentation measurement and coarse-grained mapping.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Figs. 1–13, Table I |
| P-3 | Is the force measurement calibrated against a known load, or a null (touching but unloaded droplets)? | C-UNCERTAINTY, C-CONTROLS | Sec. II D, II G |
| P-4 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | stress and structure claims |
| P-5 | Are image-processing steps and parameters stated, and do results survive changes to them? | C-PROCESSING | contacts, v_c |
| P-6 | Does each quoted or plotted value fit established limits? | C-EVIDENCE | contacts, forces, Table I |
| P-7 | Does each conclusion match a result in the body? | C-EVIDENCE | Abstract, Sec. IV |
| P-8 | Do the same samples and values appear everywhere, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 6, 7, 8, 10, 11 |
| P-10 | How many independent samples, images and contacts stand behind each result? | C-STATISTICS | Figs. 4–13 |
| P-11 | Are contacts to be force-resolved larger than the imaging resolution? | ad hoc; benchmark: Brujić et al., Phys. Rev. Lett. 98, 248001 (2007), which states a minimum pressure for detection | Sec. II D, II G |
| P-12 | Is the contact-area signal checked against the geometric overlap or a force balance? | ad hoc; benchmark: Jorjadze et al., Phys. Rev. Lett. 110, 048302 (2013) | Sec. II G |
| P-13 | Does the density difference follow from the fitted gravitational length, and are the solvent and equilibration stated? | ad hoc; benchmark: the definition l_g = k_BT/(Δm g) as given in the paper (unverified judgement beyond that) | Sec. II C |
| P-14 | Are the mapped simulation and experiment matched in state point, age and observable, with absolute as well as normalised comparison? | ad hoc; benchmark: Noro and Frenkel, J. Chem. Phys. 113, 2941 (2000) | Sec. II E–G |

C-AVAILABILITY and the other core cards all apply in part; randomisation and blinding items were dropped.

## Part B: Reference triage

The paper gives no DOIs. Records below were looked up by DOI in this run.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 53 Dong 2022 | basis of the method; comparison | Abstract, II C, II D, III D | matches | high |
| 85 Jorjadze 2013 | source of γ = 9.2 mN/m | II G | matches | high |
| 62 Brujić 2007 | force–fluorescence link | Intro, App. | matches | high |
| 92 Brujić 2003 | contact size–force correlation | III B, App. | matches | medium (no open copy) |
| 84 Princen 1983 | force law | II G, III B | matches | medium (no open copy) |
| 34 Teece 2011 | R_g of xanthan | II A | not checked (no verified DOI) | medium |
| 42 Bartlett 2012 | comparison for q | II E | matches | medium |
| 75 Noro–Frenkel 2000 | mapping | II E | matches | high |
| 77 Taffs 2010 | AO–Morse mapping | II E | matches | medium |
| 48 Thijssen 2023 | IK stress accuracy; exponential stress distributions | II F, III C, IV | matches | medium |
| 93 O'Hern 2001 | force peak and yield stress | III C | matches | medium |
| 95 Malins 2013 | TCC | III D | matches | low |
| 13, 70 Royall | TCC, aging | III D | 70 matches; 13 matches title and year (author string differs in form) | low |

Background, low priority: all other references; 66 (Elbers) not checked (no verified DOI); none seen to carry a notice among those looked up.

Incomplete citations: the reference list has small typographical errors (Ref. 16 "Hsaio", "un depletion"; Ref. 40 author names garbled; Ref. 49 "in press"). No placeholder citations. "Previous studies in a have demonstrated" (p. 10) is a broken sentence.

Uncited work a reader would expect: none named.
