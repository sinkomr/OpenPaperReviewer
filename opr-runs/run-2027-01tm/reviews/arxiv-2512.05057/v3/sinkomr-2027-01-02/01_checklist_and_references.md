# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: spin-contrast STM/STS with a functionalised tip; 1D Fourier analysis of a dI/dV line cut; inversion of I(V) into a tip spectral function; tip-moment calibration against a Cr tip; order-of-magnitude axion magnetoelectric estimate. Ad hoc items were written for the first four and for the estimate.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis code available? | C-AVAILABILITY | Data statement |
| P-2 | Do values, conditions and samples agree across the paper? | C-CONSISTENCY | pp. 3, 6, 8, 9, 16, 19 |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 2, 3; Fig. 3b |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2b, 2c, 3b |
| P-5 | Are reused panels labelled as such? | C-CONSISTENCY | Fig. 2c, Fig. S1 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | Cr tip; T > 10 K |
| P-7 | Were choices protected from expectation (exclusions fixed in advance)? | C-CONTROLS | p. 17 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | pp. 8–9 |
| P-9 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE | whole |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, outlook |
| P-12 | Do values exceed established limits? | C-EVIDENCE | p. 8 moments |
| P-13 | Is every processing step described? | C-PROCESSING | Fig. 2d, Fig. 3 |
| P-14 | Are unprocessed data shown? | C-PROCESSING | Fig. 1h |
| P-15 | Do features survive changes of processing choices? | C-PROCESSING | Figs. 2, 3 |
| P-16 | Is the number of independent tips, cuts and regions stated? | C-STATISTICS | Methods |
| P-17 | Are effect sizes given with uncertainties? | C-STATISTICS / C-UNCERTAINTY | all values |
| P-18 | Are exclusion rules disclosed with counts? | C-STATISTICS | p. 17 |
| P-19 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2b, 2c |
| P-20 | Is calibration (moment, bias offset, field) described and propagated? | C-UNCERTAINTY | Eqs. 2, 3 |
| P-21 | Is a bias-dependent contrast separated from energy dependence of the spin-resolved DOS of tip and sample? | ad hoc (SP-STM); benchmark: Palotás et al., arXiv:1207.3995 | Eqs. 6–8 |
| P-22 | Is the set-point effect handled (constant-current topography and stabilisation conditions at each bias)? | ad hoc (SP-STM); benchmark: Palotás et al., arXiv:1207.3995 (unverified judgement where it goes beyond that source) | Figs. 1h, 2 |
| P-23 | Is the tip's magnetic state characterised independently (cluster, adsorbate, field dependence)? | ad hoc (SP-STM); benchmark: Aishwarya et al., arXiv:2209.04993 | Methods |
| P-24 | Does an inversion to a spectral function have a unique solution? | ad hoc (inverse problem); unverified judgement (logic) | p. 11 |
| P-25 | Is the reference momentum used for moment calibration tip-independent? | ad hoc (SP-STM); unverified judgement | Eq. 47 |
| P-26 | Does the field estimate include metallic screening and a realistic gap? | ad hoc (magnetoelectric estimate); unverified judgement (electrostatics) | p. 9 |
| P-27 | Is the quantised θ response applied to the quantity measured (orbital vs spin)? | ad hoc (axion electrodynamics); benchmark: Essin et al., arXiv:0810.2998 | p. 3 |

No core card was dropped. There were no user concerns.

## B. Reference triage

Record check: all entries with an identifier were run through `verify_citations.py` (Crossref/arXiv). Refs. 39 and 50 have no identifier and were not checked. Identifiers for entries the paper lists without a URL were supplied by the reviewer; one such guess (ref. 18) was wrong, was corrected by a Crossref title search, and then matched. No title or author mismatch attributable to the paper was found. Retraction or correction notices: none reported by the script (ref. 48 states its own erratum).

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 19 Aishwarya 2022 | source of prior data, Figs. 2c and S1, Cr control, temperature dependence | pp. 4, 8–9, 14 | matches | high |
| 27 Maltseva 2009 | basis of tunnel-current formalism | pp. 10, 18 | matches | medium |
| 17 Mogi 2017, 18 Li 2023 | support for "Hall currents probe the induced magnetisation" | pp. 3, 13 | match | high |
| 25 Essin 2009, 12 Qi 2008 | theoretical basis of θ response | pp. 9, 15 | match | high |
| 35 Biswas 2014 | support for magnetic anomalies consistent with surface TR breaking | p. 14 | matches | high |
| 36 Nakajima 2016, 37 Wolgast 2015 | support for low-temperature hysteresis | p. 14 | match | high |
| 23 Jiao 2016 | low-temperature surface states; Fig. 1c assignment | pp. 5, 14 | matches | medium |
| 21 Yang 2026, 22 Wang 2025 | related observations of voltage-reversing contrast | p. 4 | match | medium |
| 20 Hänke 2017, 24 Enayat 2014 | Fe1+xTe magnetic structure and T_N | pp. 4, 8 | match | medium |
| 32 Xu 2013, 33 Jiang 2013 | Dirac points buried | p. 13 | match | medium |
| 9 Liu 2018 | penetration depth | p. 13 | matches | medium |
| 34 Neupane 2013 | low-temperature anomalies | p. 14 | matches | low |

Background, low priority, records matching: 1–8, 10, 11, 13–16, 26, 28–31, 38, 40–49. Not checked (no identifier): 39, 50.

Incomplete or placeholder citations: none found. "Bulk Cr has a staggered magnetization of 3.6 µB" (p. 8) carries no citation.

Relevant work not cited: Palotás et al., "Prediction of the bias voltage dependent magnetic contrast in spin-polarized scanning tunneling microscopy" (arXiv:1207.3995), and Yang et al., energy-dependent contrast on Mn3N2 (arXiv:cond-mat/0510147). Both show that magnetic contrast can reverse with bias with static magnetic moments, which is the ordinary alternative the paper does not analyse.
