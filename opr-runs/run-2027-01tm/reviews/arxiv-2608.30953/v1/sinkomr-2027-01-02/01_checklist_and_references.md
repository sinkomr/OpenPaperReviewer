# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SP-FMR (spin pumping with electrical detection), ST-FMR lineshape and angular analysis, thickness-series and spacer controls, film characterization. Ad hoc items are written for the first two and the last.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 14 |
| P-2 | Are the same samples and values given everywhere? | C-CONSISTENCY | whole |
| P-3 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Figs. 5–8 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–8 |
| P-5 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1, 2, 8 |
| P-6 | Is there a control in which each effect should vanish? | C-CONTROLS | Figs. 2–4, 8 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline claims |
| P-8 | Is the evidence matched to the size of each claim? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do values exceed established limits or best reports? | C-EVIDENCE | ρ, ξ |
| P-10 | Is each processing step described and robust? | C-PROCESSING | fits, subtraction |
| P-11 | Is the number of independent devices stated? | C-STATISTICS | all series |
| P-12 | Does the scatter fit the quoted uncertainties? | C-STATISTICS | Figs. 3, 7 |
| P-13 | Does each headline number carry an uncertainty with its origin? | C-UNCERTAINTY | ξ_DL, λ, I_S |
| P-14 | Is the SP current normalized to the injected spin current (linewidth, rf field) before thicknesses are compared? (benchmark: Mosendz et al., PRL 104, 046601) | ad hoc, SP-FMR | Fig. 3 |
| P-15 | Is spin absorption by the NM layer shown by a linewidth (damping) increase? (same benchmark) | ad hoc, SP-FMR | Fig. 2 |
| P-16 | Is the rf current in the NM layer, which sets the Oersted reference in ST-FMR, established from measured resistivities? (benchmark: Liu et al., PRL 106, 036601) | ad hoc, ST-FMR | Eq. 4.1 |
| P-17 | Are torque components assigned to lineshapes as symmetry requires? (benchmark: MacNeill et al., Nat. Phys. 13, 300) | ad hoc, ST-FMR | Eqs. 5.1, 5.2 |
| P-18 | Does the ST-FMR chain reproduce a reference system (Pt/Py)? (benchmark: Liu et al. 2011) | ad hoc, ST-FMR | Fig. 7b |
| P-19 | Is the MoTe2 phase established for the thicknesses used? (benchmark: Li et al., PRB 110, 024426) | ad hoc, films | Fig. A1 |

No core item was dropped.

## Part B: Reference triage

Record checks: all 62 references were looked up by identifier (`verify_citations.py`). 61 agree with their records. Differences: [17] is cited without a year; [55] gives the first author as "E. G. da Silva" (record: "Gomes da Silva"). The identifiers of [19] and [42] and the hyphenated DOI of [37] were checked separately after extraction merged or broke them. [3] carries a published erratum (doi:10.1038/nnano.2014.283); background only. No retraction or expression of concern was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [46] Costa et al., arXiv:2607.01623 | support for YIG/MoTe2 null; same material and growth method | p. 2 | matches | high (bears on phase and thickness series) |
| [51] Shen et al. | basis of the bidirectional test | p. 6 | matches | high |
| [52] Cheng et al. | same | p. 6 | matches | high |
| [55] Gomes et al. | same | p. 6 | first author form | high |
| [53] Abrão et al. | same | p. 6 | matches | medium |
| [33] MacNeill et al. | out-of-plane torques, symmetry | pp. 2, 10 | matches | high |
| [32] Li et al. | sputtered MoTe2 unconventional torques; Eq. 5 | pp. 2, 10 | matches | high |
| [34] Stiehl et al. | MoTe2 torques; agreement of ξ | pp. 2, 12 | matches | medium |
| [31] Liang et al. | ξ = 0.35 benchmark | pp. 2, 12 | matches | high |
| [59] Liu et al. | Eq. 4; Pt/Py benchmark | pp. 8, 12 | matches | high |
| [29] Chyczewski et al. | MoTe2 efficiency comparison | pp. 2, 10 | matches | medium |
| [30] Zhu et al. | heavy-metal comparison | p. 2 | matches | low |
| [24] Manchon et al. | Rashba theory | p. 1 | matches | medium |
| [20] Song et al. | 2H/1T′ background | p. 1 | matches | low |
| [44] Sánchez et al. | IREE by spin pumping | p. 2 | matches | medium |
| [1]–[18], [19], [21]–[23], [25]–[28], [35]–[45], [47]–[50], [54], [56]–[58], [60]–[62] | background, low priority | various | match, except [17] (no year) | low |

Incomplete citations: p. 9 "as shown in." names no figure; p. 5 cites "Appendix C" and "Fig. A.3", which are absent.

Relevant work not cited: Mosendz et al., PRL 104, 046601 (2010), for extracting conversion efficiency from spin pumping using the linewidth; a reader would expect such an extraction before thicknesses are compared.
