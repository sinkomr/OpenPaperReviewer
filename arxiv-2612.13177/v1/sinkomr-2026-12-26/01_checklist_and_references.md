# Checklist and reference triage

## Part A: Checklist

Techniques: scanning X-ray nanodiffraction (twist, lattice parameters); 2D Bragg coherent diffraction imaging (BCDI) with symmetry completion of the strain tensor; X-ray phase tomography; coarse-grained lattice elasticity and growth model. Ad hoc items are written for the first two and the last two; tomography only supplies cross-section shapes.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data and analysis code available? | C-AVAILABILITY | Data availability |
| P-2 | Do quantities carry uncertainties, propagated, with calibration described? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control in which the twist-induced strain should be absent (untwisted or differently processed filament)? | C-CONTROLS | BCDI |
| P-4 | Are ordinary alternatives to the headline interpretation tested by measurement? | C-CONTROLS | Results, Discussion |
| P-5 | Is every processing step described, and do features survive changes to it? | C-PROCESSING | Phase retrieval, symmetrisation |
| P-6 | Is evidence in proportion to each tier-3 claim, with independent lines? | C-EVIDENCE | Abstract, Conclusions |
| P-7 | Are conclusions no stronger than results? | C-EVIDENCE | Conclusions |
| P-8 | Are values, samples and counts consistent everywhere; do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of independent samples stated, and is scatter in keeping with it? | C-STATISTICS | Fig. 2c, BCDI |
| P-10 | BCDI: is the resolution and reconstruction reproducibility quantified (e.g. PRTF, spread over solutions)? | ad hoc (unverified judgement) | Sup. 1.4 |
| P-11 | BCDI: is each tensor component constrained by a measured reflection (two non-collinear in-plane reflections for the in-plane tensor)? | ad hoc (unverified judgement; follows from one reflection giving one projection) | Sup. 5 |
| P-12 | BCDI: does the 2D (summed) geometry hold, given the twist and shape change within the illuminated length? | ad hoc (unverified judgement) | Sup. 1.4.2 |
| P-13 | Radiation-sensitive sample: is damage tested on the property claimed (the protein), not only on diffraction from the composite? | ad hoc (C-013) | Sup. 4 |
| P-14 | Model: are coupling constants constrained independently of the data they are compared with, and allowed by the material's symmetry? | ad hoc (unverified judgement; symmetry is a matter of logic) | Sup. 11, 13 |
| P-15 | Model-data comparison: is it quantitative (amplitude and spatial correlation per component)? | ad hoc (unverified judgement) | Fig. 4 |

No core card dropped. P-9 applies to counts of spicules; there are no hypothesis tests other than S3.

## Part B: Reference triage

Records of the listed works were checked with verify_citations.py (Crossref, arXiv). DOIs were supplied by this review (the reference list gives almost none), so a failed lookup with a guessed DOI was re-searched by title. Notices: none found in the records returned.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 26 (Gorlich 2020) | space group, silica/protein composite | pp. 4-6 | matches | high |
| 27 (Schoeppler 2017) | lattice parameters, branching, habit | pp. 4, 6 | matches | high |
| 47 (Grason 2020) | quadratic tilt-stretch comparison | p. 8, Sup. 10.2 | mismatch: title printed as "Soft Matter assembly of twisted bundles"; record is "Chiral and achiral mechanisms of self-limiting assembly of twisted bundles" (Sup. ref. 15 is correct) | high |
| 48 (Meiri & Efrati, arXiv:2512.11562) | basis for soft longitudinal shear | p. 9 | matches | high |
| 7 (Burbery 2017) | one of refs 7-12 for twisted molecular crystals | p. 3 | matches | medium |
| 13 (Hall & Grason 2017), 3 (Meiri & Efrati 2021) | width limitation and bifurcation, frustration scaling | pp. 3-4, 12 | matches | medium |
| 41 (Boutet & Robinson 2008), 42 (Coughlan 2017) | novelty of strain mapping in protein crystals | p. 7 | matches | medium |
| 32, 33, 43, 46 | technique and method | pp. 6-8 | match | medium |
| 1, 2, 4, 5, 6, 8-12, 14, 15, 22, 23, 34, 44, 45 | background | | match (10 matched after its DOI was found by title) | low |
| 16-21, 24, 25, 28-31, 35-40 | background | | not checked (no identifier in the list) | low |

Incomplete or placeholder citations: none. 

Relevant work not cited: I. Zlotnikov, P. Werner, P. Fratzl, E. Zolotoyabko, Small (2015), doi:10.1002/smll.201502244 [C-006], which reports a rotation of the mesoscopic lattice of a sponge protein/silica axial filament (Monorhaphis chuni) and attributes it to dislocation-mediated spiral growth (abstract). A reader would expect it where lattice twist in sponge axial filaments is introduced.
