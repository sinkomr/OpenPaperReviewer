# Phase 1: checklist and reference triage

## A. Checklist

Techniques: longitudinal Seebeck and Nernst measurement; phenomenological separation of an anomalous Nernst term; tensor conversion to α. Ad hoc items were written for the first two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and in what form? | C-AVAILABILITY 1 | data statement |
| P-2 | Is the analysis (fits, conversion) described well enough to repeat? | C-AVAILABILITY 2 | Eq. (1), α = σS |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Sxx, Sxy, SA, αxy |
| P-4 | Are uncertainties carried into derived quantities, including model choice? | C-UNCERTAINTY 2 | SA, αxy |
| P-5 | Are thermometry and geometry calibrations described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | θ = 0°, nonmagnetic analogue |
| P-7 | Is each ordinary alternative tested by a measurement or analysis? | C-CONTROLS 3 | anomalous Nernst, Berry curvature |
| P-8 | Is every processing step described? | C-PROCESSING 1 | symmetrization, fits, smoothing |
| P-9 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Sxy |
| P-10 | Do the fitted features survive other reasonable model choices? | C-PROCESSING 3 | Eq. (1) |
| P-11 | Is the evidence proportionate to the tier-3 claim? | C-EVIDENCE 1 | Berry curvature |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all |
| P-13 | Is each conclusion no stronger than its result? | C-EVIDENCE 3 | abstract, conclusion |
| P-14 | Are the same samples and values used everywhere, and do samples agree? | C-CONSISTENCY 1 | Q1, Q2 |
| P-15 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | αxy, SA |
| P-16 | Do figures show what the text says, with correct labels? | C-CONSISTENCY 3 | Figs. 1–7, S1–S5 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Q1 and Q2 figures |
| P-18 | Is the number of crystals stated and adequate for the claims? | C-STATISTICS 1 | Q1, Q2 |
| P-19 | Is the scatter in keeping with the stated measurement noise? | C-STATISTICS 4 | Figs. 3, 4, 7 |
| P-20 | Is an ordinary multicarrier Nernst response (no anomalous term) tried against the data? Benchmark: the same compound's Hall data were analysed as multiband transport [Shu et al., Phys. Rev. B 111, 155103]; ordinary Nernst size scales with mobility over Fermi energy [Behnia and Aubin, Rep. Prog. Phys. 79, 046502]. | ad hoc | Fig. 7 |
| P-21 | Is the empirical Sxy = SN µB/(1+(µB)²) + SA tanh(B/B0) used within the conditions of its source, with µ and B0 reported and compared with independent data? Benchmark: Liang et al., Phys. Rev. Lett. 118, 136601. | ad hoc | Eq. (1) |
| P-22 | Is the saturating term's field scale compared with the magnetization or another measured order parameter? Benchmark: intrinsic theory relates αxy to the anomalous Hall conductivity [Xiao et al., Phys. Rev. Lett. 97, 026603]. | ad hoc | Sec. Results |
| P-23 | Is the reference-lead thermopower subtracted from Sxx? | ad hoc (unverified judgement) | Methods |
| P-24 | Are the crystal axes along ∇T and the in-plane field stated for this orthorhombic crystal? Benchmark: in-plane magnetic anisotropy of ordered EuTi3Bi4 [Ortiz et al., Chem. Mater. 35, 9756]. | ad hoc | Methods, Fig. 1c |

Dropped: C-CONTROLS 2 (blinding and randomization), C-EVIDENCE 4 (no value near an established limit), C-STATISTICS 2 and 3 (no hypothesis tests; no selection of data is indicated).

## B. Reference triage

Records checked with `verify_citations.py` (Crossref) on 2026-12-26. No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] Shu et al., PRB 111, 155103 (2025) | structure in the paper; its main result bears directly on the interpretation | intro | matches | high |
| [26] Ortiz et al., Chem. Mater. 35, 9756 (2023) | structure; magnetic anisotropy | intro | matches | high |
| [12] Liang et al., PRL 118, 136601 (2017) | basis of Eq. (1) | p. 3 | matches | high |
| [27] Wang et al., PRB 103, 045203 (2021) | basis of Eq. (1) | p. 3 | matches | medium |
| [4] Xiao et al., PRL 97, 026603 (2006) | theoretical basis, Eqs. (2)–(4) | intro, p. 3 | matches | medium |
| [24] Guo et al., Sci. Bull. 69, 2660 (2024) | structure | intro | matches | low |
| [28] Zhang et al., PNAS 118, e2111855118 (2021) | Eqs. (3), (4) | p. 3 | matches | low |

Background, low priority, record matches: [1]–[3], [5]–[8], [10], [11], [13], [15]–[20]. [25] (Chen et al., Commun. Mater. 5, 73) is printed without a DOI; OpenAlex gives 10.1038/s43246-024-00513-4 with matching title, not checked further. [9] (CeCo2As2), [21] (GdTi3Bi4) and [23] (STM, Chin. Phys. B) were located by title in OpenAlex; not checked further. [14] is the same work as [8].

Incomplete or placeholder citations: none.

Relevant work not cited:
- J. Chen et al., "Large Anomalous Hall Response with Pronounced Thickness Dependence in EuTi3Bi4", arXiv:2612.20417, submitted the same day. It reports that the magnetization field scale and Hall response of EuTi3Bi4 depend on thickness. A reader would expect it because it concerns the same compound and the same anomalous-transport question.

Uses of [22]: the paper cites it only in the group [22–26] for the crystal structure, not for its magnetotransport result.
