# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure single-crystal and powder XRD, Raman, PL and absorption in a diamond anvil cell, DFT on crystal geometries, periodic and pair DFT. Ad hoc items are written for the first five. Their benchmarks were not opened as standards documents, so they are marked as unverified judgement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the supplementary material available? | C-AVAILABILITY | S1-S18, S1-S11 |
| P-3 | Are controls and alternatives tested? | C-CONTROLS | PL, Raman, mechanism |
| P-4 | Do conclusions match results? | C-EVIDENCE | abstract, Sec. 3 |
| P-5 | Do text, figures and tables agree? | C-CONSISTENCY | all |
| P-6 | Can derived numbers be recomputed? | C-CONSISTENCY | EoS, percentages |
| P-7 | Are sample numbers and repeats stated? | C-STATISTICS | all |
| P-8 | Are refinement quality, restraints and H treatment reported? | ad hoc (unverified judgement) | SC-XRD |
| P-9 | Are pressure medium, gauge and gradients stated? | ad hoc (unverified judgement) | all high-pressure data |
| P-10 | Are Raman intensities normalised? | ad hoc (unverified judgement) | 850 cm-1 band |
| P-11 | Is absorbance below saturation and the Tauc exponent stated? | ad hoc (unverified judgement) | Fig. 4c, d |
| P-12 | Is self-absorption of PL addressed? | ad hoc (unverified judgement) | FE, PLQY |
| P-13 | Are PL intensities repeated, with uncertainty and excitation settings? | ad hoc (unverified judgement) | Fig. 4e, f |
| P-14 | Is structural uncertainty carried into single-point properties? | ad hoc (unverified judgement) | Fig. 5c-f |
| P-15 | Is the level of theory able to describe the claimed excited state? | ad hoc (unverified judgement) | Fig. 5f |
| P-16 | Is a pair scan done at the relevant separations? | ad hoc (unverified judgement) | Fig. 6c |
| P-17 | Are pressure-correlated variables separated? | C-CONTROLS | mechanism |
| P-18 | Is an excimer assignment supported by time-resolved or excitation data? | ad hoc (unverified judgement) | abstract, Sec. 2.3 |

The other core cards (processing, uncertainty) are covered by P-6, P-10, P-11 and P-13. None dropped.

## Part B: Reference triage

Records were looked up with verify_citations.py on all 52 entries.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 6 | β-coronene identification | p. 4 | matches | none | medium |
| 28 | comparison values K0 | p. 5 | matches | none | medium |
| 29 | comparison value K0 | p. 5 | mismatch: cited article number 2300586 (that of ref. 19); record gives 98 | none | medium |
| 31 | β assignment from Raman | p. 6 | matches | none | medium |
| 32 | β assignment from Raman | p. 6 | matches | none | low |
| 33 | basis for the 850 cm-1 marker | p. 6 | matches | none | high |
| 34 | solution quantum yield; FE/STE | p. 9 | matches | none | high |
| 35 | FE/STE assignment | p. 9 | matches | none | high |
| 51 | earlier high-pressure coronene; in list, not discussed in the main text | list | matches | none | high |

Background, low priority: 1-5, 7-27, 30, 36-50, 52. Records match except: 1 carries a correction (doi:10.1002/adma.73379) and 3 carries a correction (doi:10.1038/s41557-020-00622-w), both background uses; 36 differs only in a diacritic of the first author's name; 52 is cited under a title ("Vibrational Spectra and Normal Coordinate Calculations of Coronene") and the DOI record gives another ("Vibrational Analysis of Electronic Transition Bands of Coronene").

Incomplete citations: none found as placeholders. Ref. 41-50, 52 are not cited in the main text (presumably for the absent methods section and supplement), and ref. 51 likewise.

Uncited relevant work: none named beyond ref. 51, which is listed but not discussed.
