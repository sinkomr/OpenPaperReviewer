# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; "Protection against expectation" is dropped as not informative for this kind of measurement). Techniques: resonant magnetic X-ray diffraction and critical-exponent analysis; resonant XPCS; powder diffraction with Rietveld refinement. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is replication (samples, runs, spots) stated? | C-STATISTICS 1 | all |
| P-2 | Are effect sizes compared with uncertainties? | C-STATISTICS 2 | fits |
| P-3 | Are fit ranges, exclusions and analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-4 | Does scatter match the quoted uncertainties? | C-STATISTICS 4 | Figs. 2-4 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | XPCS, XPD |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | headline interpretations |
| P-7 | Is evidence proportionate to the tier-3 claims? | C-EVIDENCE 1 | H7, H8 |
| P-8 | Is there a second independent line of evidence? | C-EVIDENCE 2 | headlines |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-10 | Are values within established limits and literature? | C-EVIDENCE 4 | exponents, angles |
| P-11 | Is every processing step described? | C-PROCESSING 1 | XPCS, XPD |
| P-12 | Are raw data shown for headline results? | C-PROCESSING 2 | g2 |
| P-13 | Do results survive reasonable processing choices? | C-PROCESSING 3 | baseline, ROI |
| P-14 | Do values carry uncertainties? | C-UNCERTAINTY 1 | tables |
| P-15 | Are uncertainties propagated? | C-UNCERTAINTY 2 | exponent ratios |
| P-16 | Is calibration described? | C-UNCERTAINTY 3 | energy, Q scale |
| P-17 | Are values consistent everywhere? | C-CONSISTENCY 1 | TN, T3D, tables |
| P-18 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | SM Table I, SM Fig. 9 |
| P-19 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2b, 3c |
| P-20 | Do separate measurements show separate data? | C-CONSISTENCY 4 | g2 panels |
| P-21 | Are data available? | C-AVAILABILITY 1 | all |
| P-22 | Is code or analysis detail available? | C-AVAILABILITY 2 | all |
| P-23 | XPCS: is instrumental stability shown with a static reference speckle pattern? | ad hoc; benchmark Shpyrko et al. 2007 (checked lattice Bragg speckle over 5 h) | XPCS |
| P-24 | XPCS: does g2 reach a measured or justified baseline before tau and the exponent are quoted? | ad hoc; unverified judgement (follows from the Siegert relation the paper states, p. 6) | XPCS |
| P-25 | XPCS: is the speckle size compatible with the pixel size and the contrast observed? | ad hoc; unverified judgement (coherent-optics estimate lambda*D/d) | XPCS |
| P-26 | Is the exponent fit restricted to a critical window and tested against range and TN? | ad hoc; benchmark Vale et al. 2015 (chi^2 and beta against TN) | RXD |
| P-27 | Is the 2D universal window used correctly? | ad hoc; benchmark Taroni, Bramwell, Holdsworth 2008 | RXD, XPD |
| P-28 | Rietveld: are oxygen positions reliable and reported with uncertainties? | ad hoc; unverified judgement | XPD |

## Part B: Reference triage

The reference list gives no DOI or arXiv identifiers. Records of 12 load-bearing references were looked up by DOI with verify_citations.py: [14, 18, 20, 24, 25, 32, 37, 39, 47, 48, 50, 51] all match, with no notice reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Fujiyama 2012 | support for XY anisotropy and 2D XY class | Sec. I, IV.A | matches | high |
| [25] Vale 2015 | basis of composite analysis; defect interpretation; 2D XYh4 | Sec. IV | matches | high |
| [50] Dean 2016 | comparison supporting fast=2D, slow=3D | Sec. IV.C | matches | high |
| [48] Shpyrko 2007 | basis of the double-exponential form and jamming reading | Sec. IV.C, V | matches | high |
| [18] Ye 2013 | (1 2 0) periodicity; structure | Sec. I, IV.A | matches | medium |
| [46, 47] | g2 relation; jamming interpretation | Sec. IV.C | [47] matches | medium |
| [14, 20, 40] | canting-rotation locking | Sec. IV.B | [14], [20] match | medium |
| [30, 32, 33] | universality values | Sec. IV.A | [32] matches | medium |
| [37] | baseline subtraction precedent | Fig. 3c | matches | low |
| [39, 38] | c-axis anomaly | Sec. IV.B | [39] matches | low |
| [51, 59-63] | compressed exponential | Sec. V | [51] matches | low |

Background, low priority, not checked (no identifier in the paper): [1-13, 15-17, 19, 21-23, 26-29, 31, 34-36, 38, 40-46, 49, 52-64] where not listed above.

Incomplete citations: none in the main text; SM Fig. 9 caption has "Fig. ??".

Relevant work not cited: Taroni, Bramwell and Holdsworth (arXiv:0802.0480) on the window of 2D exponents, expected where a 2D XYh4 class is assigned from beta.
