# Phase 1: Checklist and reference triage

## A. Checklist

Techniques that carry the headline: SX-ARPES across many photon energies; tight-binding photoemission matrix-element modelling. Ad hoc items were written for both. No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available where the paper says? | C-AVAILABILITY | p. 11 |
| P-2 | Do measured values carry uncertainties that are defined and carried through? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is the photon-energy and momentum calibration (inner potential, flux) described? | C-UNCERTAINTY | p. 3, Fig. 2 |
| P-4 | Is there a control in which the effect should be absent or differ (bulk reference, other polarization)? | C-CONTROLS | Figs. 1, S2 |
| P-5 | Are ordinary alternatives (flux, attenuation, analyzer transmission, geometry) tested? | C-CONTROLS | decay, asymmetry |
| P-6 | Is every processing step described, and is raw data available? | C-PROCESSING | p. 3 |
| P-7 | Does each conclusion match a result, at the same strength? | C-EVIDENCE | abstract, Sec. VI |
| P-8 | Are novelty claims supported against known results? | C-EVIDENCE | abstract, p. 2 |
| P-9 | Are samples, values and statements consistent between text, equations and figures? | C-CONSISTENCY | whole paper |
| P-10 | Are the number of samples and repeats stated? | C-STATISTICS | p. 2 |
| P-11 | Is intensity normalised to the incident photon flux before intensities at different hν are compared? | ad hoc (SX-ARPES); benchmark Strocov 2010 flux curves (C-012) | Fig. 2a |
| P-12 | Is finite k⊥ resolution accounted for when k⊥ structure is interpreted? | ad hoc (SX-ARPES); benchmark Strocov 2003 (C-015) | Figs. 2-4 |
| P-13 | Are the space-group selection rules of the diamond lattice considered? | ad hoc (matrix element); benchmark Pescia 1985 (C-021, record only: unverified judgement) | Sec. V |
| P-14 | Is agreement between model and data given as a number? | ad hoc (modelling); unverified judgement | Figs. 2-4 |
| P-15 | Does the model reproduce its own stated mechanism when the terms are separated? | ad hoc (modelling); unverified judgement | Sec. V |

## B. Reference triage

Record check by `verify_citations.py` in this run; no correction or retraction notice was reported for any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] Daimon 1995 | theoretical basis of the structure-factor formalism | pp. 2-3 | matches (doi:10.1016/0368-2048(95)02478-6; DOI corrected in Phase 7) | high |
| [18] Constantinou 2023 | samples, 2DEG properties, earlier data | pp. 2-6 | matches | high |
| [23] Strocov 2010 | beamline; also cited as a UV ARPES study | pp. 3, 10 | matches | high |
| [27] Strocov 2003 | basis for neglecting IMFP damping | p. 3 | matches | medium |
| [33] Kim 2025 | quantum-metric route | p. 9 | matches | medium |
| [36] Bernevig 2005 | orbitronics background | p. 10 | matches | medium |
| [14] Miwa 2013 | UV ARPES photon energies | p. 10 | matches | medium |
| [37] Vos 2006 | related zone-dependent intensity | p. 10 | matches | medium |
| [38] dataset | data availability | p. 11 | DOI not registered | high |
| [39] software | code availability | p. 11 | resolves | medium |
| [5], [8]-[10] | earlier structure-factor observations | p. 2 | matches | low |
| [29], [30] | tight-binding parameters | p. 4 | matches | medium |

Background, low priority: [1], [3], [11], [13]-[17], [19]-[22], [24], [28], [31], [32], [35] match. [7]: no record found for the DOI tried. [12]: the reference list gives no DOI; the one tried by the reviewer belongs to another paper, so it is not checked. [2], [4], [25], [26], [34]: not checked (no identifier given in the paper).

Placeholders: [25] "[URL will be inserted by publisher]".

Relevant work not cited: Pescia et al., "Determination of observable conduction band symmetry in angle-resolved electron spectroscopies: non-symmorphic space groups", Solid State Commun. 56, 809 (1985), doi:10.1016/0038-1098(85)90314-X. Its title concerns the class of selection rule that applies to the diamond space group. Only the record was confirmed in this run.
