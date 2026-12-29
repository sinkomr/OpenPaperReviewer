# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: resistive Hc2(T) with two-band fitting; TDO penetration depth with gap-model fitting; resistivity as a CDW probe. Ad hoc items are written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY | Eqs. 5, 10, 11 |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Hc2(0), D, gaps, x |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | xi, lambda, rho_s |
| P-5 | Are calibrations described (TDO G, composition)? | C-UNCERTAINTY | III.a, III.e |
| P-6 | Is there a control (x = 0) where the effect should be absent? | C-CONTROLS | III.b-e |
| P-7 | Were expectation-protecting steps taken? | C-CONTROLS | fits |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | CDW, SOC, gaps |
| P-9 | Is every processing step described? | C-PROCESSING | Figs. 4, 5 |
| P-10 | Are unprocessed data shown? | C-PROCESSING | Fig. 5 (frequency shift) |
| P-11 | Do features survive changes of fitting choices? | C-PROCESSING | Hc2(0), gaps |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE | abstract |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE | CDW, gaps |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, IV |
| P-15 | Are values beyond established limits accounted for? | C-EVIDENCE | Pauli limit |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | Tc, lambda |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Eqs. 5-11 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3-5 |
| P-19 | Are panels presented as separate measurements distinct? | C-CONSISTENCY | Figs. 3-5 |
| P-20 | Is the number of samples stated? | C-STATISTICS | all |
| P-21 | Are effects given with uncertainties, not thresholds only? | C-STATISTICS | fit comparisons |
| P-22 | Are analysis choices (ranges, excluded data) disclosed? | C-STATISTICS | Figs. 4, 5 |
| P-23 | Does scatter fit the measurement? | C-STATISTICS | Figs. 4, 5 |
| P-24 | Does the penetration-depth test of nodes reach well below Tc/3? | ad hoc (TDO); benchmark Fletcher et al., arXiv:cond-mat/0605059 (exponential form valid for T below about Tc/3) | III.e |
| P-25 | Is the frequency-to-length factor determined from this sample's geometry? | ad hoc (TDO); benchmark Prozorov and Giannetta, arXiv:cond-mat/0605612 | III.e |
| P-26 | Is the two-gap model self-consistent, or an alpha-model stated as such? | ad hoc (TDO); benchmark Kogan et al., arXiv:0905.0029 | Eqs. 10-11 |
| P-27 | Does the Hc2 data range constrain the zero-temperature extrapolation? | ad hoc (Hc2); benchmark Gurevich, arXiv:cond-mat/0212129 (two-band form); the range criterion is reviewer judgement | III.d |
| P-28 | Is CDW suppression shown by a probe sensitive to the CDW in a dirty crystal? | ad hoc (resistivity); benchmark Cho et al., arXiv:1710.04297 (short-range CDW survives loss of the resistive feature) | III.b |

No core card was dropped.

## Part B: Reference triage

The paper prints no DOIs. Records were located on Crossref or arXiv and checked with verify_citations.py: 57 of 58 match. Reference [37] (Tinkham, Introduction to Superconductivity, 2004) was matched by the search to a 1994 article of similar name; it is a book and was not otherwise checked. No notices were reported for any matched record. Reference [45] has a published erratum (doi:10.1103/physrevb.71.179902); it is cited only for extrapolating the two-band model.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [56] Kogan et al. 2009 | basis of the superfluid-density model | III.e | matches | none | high |
| [54] Prozorov, Giannetta 2006 | basis of Eq. 9 | III.e | matches | none | high |
| [3] Gurevich 2003 | theoretical basis of two-band/diffusivity argument | I, III | matches | none | high |
| [53] Yadav et al. 2025 | source of calibration G | III.e | matches | none | high |
| [30] Liu et al. 2026 | 2H retained at x = 0.2 | I | matches | none | high (same composition) |
| [46] Yadav et al. 2026 | band-selective scattering | III.d | matches | none | medium |
| [47] Lu et al. 2014 | analogy for Pauli violation | III.d | matches | none | medium |
| [14] Yokoya et al. 2001 | Nb/Se sheets | I | matches | none | medium |
| [11] Cho et al. 2018 | disorder suppresses CDW | I | matches | none | medium |
| [13] Zehetmayer, Weber 2010 | multiband NbSe2 | I | matches | none | medium |
| [44] Hu et al. 2012 | two-band formula | III.d | matches | none | medium |
| [55] Kim et al. 2021 | exponent reduced by disorder | III.e | matches | none | medium |

Background, low priority (records match): [1], [2], [4]-[10], [12], [15]-[29], [31]-[36], [38]-[43], [45], [48]-[52], [57], [58]; [37] not checked.

### Incomplete citations

None with a missing entry. Reference [5] is cited with [13] for "superconductivity emerges at around 7.2 K" and is a review of two-band superconductivity. Reference [7] is garbled in the list.

### Relevant work not cited

- H.-T. Wang, L.-J. Li, D.-S. Ye, X.-H. Cheng, Z.-A. Xu, Chinese Phys. 16, 2471 (2007), doi:10.1088/1009-1963/16/8/052: transport on 2H-NbSe2-xTex with x = 0, 0.1, 0.2, the composition studied here, reporting a CDW resistivity anomaly that persists with Te.
- C.-w. Cho et al., arXiv:2201.09428: in-plane Hc2 of pristine bulk 2H-NbSe2, the natural comparison for the Pauli-limit claim.
