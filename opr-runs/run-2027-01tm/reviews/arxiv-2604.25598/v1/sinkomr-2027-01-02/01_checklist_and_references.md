# Phase 1: Checklist and reference triage

## A. Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | ΔE, momenta, g, V(G) |
| P-3 | Is there a comparison in which each effect should be absent? | C-CONTROLS | replicas, gaps |
| P-4 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | crossings, temperature |
| P-5 | Are processing steps described and raw cuts (EDC/MDC) shown? | C-PROCESSING | Figs. 1–3 |
| P-6 | Is the evidence proportional to the tier-3 claims? | C-EVIDENCE | D-01, D-02, C-02 |
| P-7 | Do conclusions go beyond results? | C-EVIDENCE | abstract, discussion |
| P-8 | Do values and sample identities agree across text, captions and figures? | C-CONSISTENCY | Fig. 1 vs Fig. 3 |
| P-9 | Do derived numbers recompute? | C-CONSISTENCY | p. 5 potentials |
| P-10 | Are sample numbers, point selection and scatter stated and plausible? | C-STATISTICS | Fig. 3d |
| P-11 | Are energy/momentum resolution and lineshape analysis given to bound a gap at the crossing? | ad hoc (ARPES) [C-011, C-003] | C-02, D-01 |
| P-12 | Are initial-state replicas separated from final-state umklapp? | ad hoc (ARPES) [C-002, C-004] | B-01, B-05 |
| P-13 | Is the superlattice period fixed by a structural measurement, independent of the bands? | ad hoc (superlattices) [C-002] | E-05, E-06 |
| P-14 | Is the symmetry argument applied to the full crystal including substrate layers? | ad hoc (symmetry) [C-001] | D-02 |

Techniques: ARPES, LEED, symmetry analysis/model calculation. Ad hoc items written for ARPES, superlattice structure and symmetry analysis. No core card was dropped.

## B. Reference triage

Records of refs. 1–48 were looked up by identifier (`verify_citations.py`): 47 match; [41] differs in year (cited 2026, record 2025); [48] carries a correction (doi:10.1038/s41586-020-2305-x; background use only). Refs. 49 and 50 are "in preparation" and cannot be checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [44] Ünzelmann 2020 (AgTe) | basis: α/β orbital character, √3 structure | pp. 2 | matches | high |
| [43] Marchenko 2023 | basis of final-state argument | pp. 1, 2 | matches | high |
| [17] Hirschmann 2021 | theoretical basis of nodal line | p. 5 | matches | high |
| [14] Young & Kane 2015 | theoretical basis | p. 5 | matches | medium |
| [42] Wang 2016 | unprotected Dirac states gap out | p. 1 | matches | medium |
| [37] Yang 2025, [38] Ma 2025 | slow Dirac fermions; transport evidence | pp. 1, 3 | match | medium |
| [45] El-Batanouny 1987 | soliton domain walls | p. 2 | matches | medium |
| [46] Hammer 2024 | line-moiré superlattice | p. 2 | matches | medium |
| [49] in preparation | spin splitting of α | p. 7 | not checked | medium |
| [50] in preparation | quantum metric | p. 7 | not checked | low |

Background, low priority: [1]–[13], [15], [16], [18]–[36], [39]–[41], [47], [48] ([41] year mismatch; [48] has a correction).

Incomplete citations: [49], [50] are unpublished placeholders supporting statements in the discussion.

Relevant work not cited: Pletikosić et al., PRL 102, 056808 (2009), ARPES of moiré Dirac-cone replicas and minigaps in graphene/Ir(111), which makes the same minigap-implies-initial-state argument [C-002].
