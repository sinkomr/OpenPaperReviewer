# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2–4 |
| P-3 | Are samples, values and conditions consistent across sections? | C-CONSISTENCY | abstract, pp. 5–11 |
| P-4 | Do quoted ratios and derived numbers follow from the figures? | C-CONSISTENCY | Figs. 2, 3 |
| P-5 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 2–4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2e, 4b, 4d |
| P-7 | Is the effect absent in a control where it should be? | C-CONTROLS | Fig. 2c, S3, S11 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 9 |
| P-9 | Was anything done against expectation bias (counting, selection)? | C-CONTROLS | Figs. 3c, 4b |
| P-10 | Is the evidence for tier-3 claims strong enough? | C-EVIDENCE | mechanism, manipulation |
| P-11 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | whole paper |
| P-12 | Are abstract and conclusion statements matched to results? | C-EVIDENCE | abstract, p. 11 |
| P-13 | Is any plotted value beyond physical limits or unexplained? | C-EVIDENCE | Fig. 3a |
| P-14 | Is every processing step (symmetrization, offsets, smoothing, fitting) described? | C-PROCESSING | Figs. 2, 3 |
| P-15 | Are raw data shown for headline results? | C-PROCESSING | Figs. 2–4 |
| P-16 | Do features survive reasonable processing choices (fit range)? | C-PROCESSING | Fig. 3a |
| P-17 | Are numbers of devices and independent samples stated? | C-STATISTICS | Figs. 2–4 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS, C-UNCERTAINTY | Figs. 3c, 4b |
| P-19 | Are analysis choices (which images, which counts) disclosed? | C-STATISTICS | Figs. 3c, 4b |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 2–4 |
| P-21 | Are calibration and uncertainty stated and propagated? | C-UNCERTAINTY | transport, MFM |
| P-22 | Is the transverse signal compared with ∂Rxx/∂H and ∂Rxx/∂T (inhomogeneity test)? | ad hoc (mixed-state transport); benchmark Segal et al., arXiv:1103.1847 | Figs. 2d, 3 |
| P-23 | Do several devices per geometry agree in sign and size of the even signal? | ad hoc (mixed-state transport); benchmark Segal et al., arXiv:1103.1847 | Fig. 3b |
| P-24 | Are current reversal, current-density dependence and lead exchange (reciprocity) reported? | ad hoc (mixed-state transport); unverified judgement | pp. 6–9 |
| P-25 | Is the magnetic state imaged at the same T and H as each transport feature? | ad hoc (MFM); unverified judgement | Figs. 2e, 3b, 3c |
| P-26 | Is tip influence on vortices and domains considered, and is writing reversed or erased? | ad hoc (MFM manipulation); benchmark Straver et al., arXiv:0810.0790 (tip moves vortices in Nb) | Fig. 4 |

No core card was dropped. Ad hoc items were written for mixed-state Hall-bar transport and cryogenic MFM imaging and manipulation.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs supplied by this review (the paper prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 43 Zhang 2021 | sole support for the skyrmion platform, window and thicknesses | pp. 5, 7, 8 | matches | none reported | high |
| 44 Samoilov 1993 | benchmark K ≈ 2 | p. 7 | matches | none reported | high |
| 30 Romming 2013 | method for MFM tip writing | p. 10 | matches | none reported | high |
| 18 Xu 2022 | support for "fixed interfacial symmetry" | p. 3 | matches | none reported | medium |
| 25 Petrović 2021 | prior skyrmion–vortex work | pp. 4 | matches | none reported | medium |
| 41 Xie 2024 | prior skyrmion–vortex work | p. 4 | matches | none reported | low |
| 45, 46 | elliptical skyrmions from anisotropic DMI | p. 8 | match | none reported | medium |

Background, low priority: refs 2, 4–17, 19–24, 26–29, 31–42, 47, 48 (records match). Ref 3: the DOI tried by this review resolved to a different paper, so the record is not checked. Refs 1 (Sov. Phys. JETP, no DOI) not checked.

Incomplete or placeholder citations: none. The text cites a "method section" (p. 10) that the manuscript does not contain.

Relevant work not cited:
- Segal, Karpovski and Gerber, Phys. Rev. B 83, 094531 (arXiv:1103.1847): even-in-field transverse voltage from slight inhomogeneity, proportional to ∂Vxx/∂H. A reader would expect it because it is the standard competing explanation.
- Sengupta et al., arXiv:2407.16662: transverse resistance from electronic inhomogeneity at the onset of superconductivity, including in Nb.
- Lyu et al., arXiv:2011.12472: in-situ reconfigurable magnetic pinning giving a switchable, reversible vortex Hall effect.
- Straver et al., arXiv:0810.0790: MFM-tip manipulation of single vortices in Nb.
