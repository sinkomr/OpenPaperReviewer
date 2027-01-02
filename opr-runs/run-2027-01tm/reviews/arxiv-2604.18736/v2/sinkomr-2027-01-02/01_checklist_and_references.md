# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Coulomb-blockade spectroscopy, peak-spacing parity analysis, tunnel spectroscopy, MBE with stencil deposition, TEM/EDS, electrostatic simulation. Ad hoc items were written for the first two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 5 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fig. 4e,f |
| P-3 | Do reported quantities carry uncertainties, propagated? | C-UNCERTAINTY | p. 4 |
| P-4 | Is there a control in which the effect is absent? | C-CONTROLS | Fig. 4, S4 |
| P-5 | Are ordinary alternatives tested? | C-CONTROLS | p. 4-5 |
| P-6 | Is every processing step stated, and do results survive other choices? | C-PROCESSING | Figs. 3, 4 |
| P-7 | Do strength of evidence and wording of conclusions match? | C-EVIDENCE | p. 5 |
| P-8 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY | all |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-10 | Number of independent devices; scatter plausible? | C-STATISTICS | all |
| P-11 | Is the charging energy defined, and consistent with diamond height (e/C_Σ) and gate period (e/C_g = lever arm)? | ad hoc; Hanson et al., Rev. Mod. Phys. 79, 1217 (2007) [C-006] | p. 4 |
| P-12 | Is the superconducting contribution to the diamond size separated from the charging energy? | ad hoc; Eiles et al., PRL 70, 1862 (1993) [C-005] | p. 4 |
| P-13 | Is an even-odd analysis robust to missed peaks and charge jumps, and tied to the same device state as the spectroscopy? | ad hoc; Shen et al., Nat. Commun. 9, 4801 (2018) [C-003], unverified judgement on the jump point | p. 5 |

No user items. No core card dropped; blinding and randomization parts of C-CONTROLS do not apply.

## Part B: Reference triage

Record check: identifiers of all 35 references were looked up with `verify_citations.py`. All match, after using the DOI the PDF itself links for [18]. The arXiv record of [19] now carries a different title ("Tunneling spectroscopy of topological insulator Josephson junctions") from the cited one. No notices were reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [9] | theory of subgap energy E0 and parity periodicity | p. 2, 5 | high |
| [35] | sole support that leads are a quasiparticle source preventing parity | p. 5 | medium |
| [28] | part of "non-proximitized TI islands" (bears on novelty) | p. 2 | medium |
| [25]-[27] | non-proximitized TI islands | p. 2 | medium |
| [31] | basis of the stencil method | p. 2, 3, SI | medium |
| [32] | Pt diffusion barrier | p. 3 | medium |
| [34] | oxidation of the TI surface | p. 3 | medium |
| [14] | topological regimes of proximitized ribbons | p. 1 | low |

Background, low priority: [1]-[8], [10]-[13], [15]-[24], [29], [30], [33].

Incomplete citations: none found. Relevant uncited work: Eiles, Martinis and Devoret, PRL 70, 1862 (1993), on 2e periodicity of a superconducting island with normal-metal leads, which bears directly on the paper's remark about its normal leads (p. 5).
