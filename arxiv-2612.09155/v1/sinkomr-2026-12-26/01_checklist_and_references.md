# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY 1-2 | p. 12 |
| P-2 | Does each quantity carry a stated uncertainty, carried into derived values? | C-UNCERTAINTY 1-2 | Figs 6, 7; Table II; eta |
| P-3 | Are instrument calibration and procedures described? | C-UNCERTAINTY 3 | XRF, TGA, SMU, impedance |
| P-4 | Is there a control in which the claimed effect should be absent (inert filler, matched w/b)? | C-CONTROLS 1, 3 | filler and pozzolanic readings |
| P-5 | Were measurement order and analysis protected against expectation? | C-CONTROLS 2 | all |
| P-6 | Is every processing step described (equivalent-circuit fit, curve smoothing)? | C-PROCESSING 1-3 | Figs 7b,c, 8 |
| P-7 | Is evidence in proportion to each claim, with independent lines? | C-EVIDENCE 1-3 | headline claims |
| P-8 | Does any value lie outside physical or established limits? | C-EVIDENCE 4 | Table II, water absorption, resistivity |
| P-9 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY 1-2 | all |
| P-10 | Do figures show what the text says, with correct labels? | C-CONSISTENCY 3 | Figs 2-8 |
| P-11 | Do separately presented measurements show separate data? | C-CONSISTENCY 4 | Figs 2, 5, 8 |
| P-12 | Replicate number, unit of replication, and meaning of error bars stated? | C-STATISTICS 1-4 | Figs 6, 7; Table II |
| P-13 | Is reactivity of the ash measured against an inert reference, and is the crystalline/amorphous fraction quantified? | ad hoc (SCM reactivity); benchmark: Cyr et al. 2006, doi:10.1016/j.cemconres.2005.07.001 (not readable in this run: unverified judgement) | XRD, lime reactivity |
| P-14 | Are filler and pozzolanic effects separated from water/binder and admixture changes? | ad hoc (blended-cement mortar); same benchmark, unverified judgement | Figs 6, eta |
| P-15 | Are specimen geometry, temperature and saturation state controlled and stated for resistivity? | ad hoc (electrical testing); benchmark: Spragg et al. 2013, doi:10.3141/2342-11 (abstract) | Fig. 7 |
| P-16 | Do DC and impedance resistances of the same specimen type agree? | ad hoc (electrical testing); unverified judgement | Figs 7, 8 |

No user concerns (standard review). No core-card items dropped. Ad hoc items were written for: pozzolanic reactivity, blended-mortar strength, electrical resistivity/impedance.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs found through Crossref.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Xu 2012 | silica crystallization temperature; support for reading of XRD | pp. 2, 3 | matches | erratum (doi:10.1016/j.conbuildmat.2013.02.002) | medium |
| [39] Zareei 2017 | comparison, Table III; low-absorption benchmark | pp. 7, 11 | not checked (lookup rate-limited; DOI from OpenAlex) | none seen | high |
| [45] Noaman 2022 | comparison, Table III | p. 11 | matches | none | high |
| [43] Hasan 2022 | comparison, Table III | p. 11 | matches | none | medium |
| [55] Gastaldini 2009 | usual cause of resistivity rise with RHA | p. 10 | matches | none | medium |
| [52] Spragg 2013 | basis of resistivity interpretation | pp. 10, 12 | matches | none | medium |
| [23] Liu 2024, [22] Zhang 2020 | introduction benchmarks | p. 2 | matches | none | low |
| [40]/[21] Endale 2022 | pozzolanic behaviour of amorphous RHA | pp. 2, 7 | [21] mismatch (first author and year): same DOI as [40] | none | medium |
| [25] | cited for "IS 269:2015" but the entry is IS 650 | p. 3 | mismatch (title/standard) | not checked | low |
| [34] | cited for IS 1727:1967 but the entry is "P. F. Ash-Specification" (2003) | p. 6 | mismatch (title/standard) | not checked | medium (threshold for lime reactivity) |
| [36] Chen 2016 | moisture uptake by RHA and early stiffening | p. 6 | matches | none | medium |
| [35] Sajedi 2011 | insoluble residue rising with silica-rich phases | p. 6 | matches | none | low |

Background, low priority (records match unless named): [1], [4]-[8], [10]-[20], [26]-[33], [37], [38], [41], [42], [44], [47]-[51], [53], [54], [56]-[58]. Named: [2] first author differs (record begins "Supriya"); [9] two corrections; [46] erratum (doi:10.1016/j.conbuildmat.2021.122929); [3] not checked (lookup rate-limited).

Incomplete citations: none found beyond [25], [34].

Relevant work not cited: A. Almutlaqah, R. Maddalena, S. Kulasegaram, "Optimising thermo-mechanical treatments of residual rice husk ash for cement blending" (2025, online 2024), doi:10.1016/j.cscm.2024.e04103, which starts from the limited pozzolanic activity of uncontrolled-combustion RHA.
