# Checklist and reference triage

## Part A: Checklist

Techniques: low-field SQUID DC magnetization (ad hoc items), demagnetization correction (ad hoc), SEM-EDX (covered by core cards), crystal-habit classification (ad hoc).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do headline and derived quantities carry uncertainties, carried through corrections? | C-UNCERTAINTY | Tc, shielding, xEDX |
| P-3 | Are instrument calibrations (residual field, EDX quantification) described? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Are there controls, and are ordinary alternatives for the type A/B difference tested by measurement? | C-CONTROLS | Sec. 3, 4 |
| P-5 | Are processing steps (field correction, demagnetization, weighting) described and are raw data shown? | C-PROCESSING | Figs. 2–4 |
| P-6 | Does the strength of evidence, including independent methods, match each claim? | C-EVIDENCE | abstract, Sec. 5 |
| P-7 | Do values agree between text, figures, tables and cited sources, and recompute? | C-CONSISTENCY | whole paper |
| P-8 | Is the number of independent crystals stated and enough for type-level statements? | C-STATISTICS | Figs. 3, 4, Table I |
| P-9 | Is the demagnetization factor computed from stated dimensions with a published formula? Benchmark: Prozorov and Kogan 2018 [C-001] | ad hoc | Eq. (2) |
| P-10 | Do χ(T) and M(H) on the same crystal at the same temperature agree at the same field? (unverified judgement: internal consistency) | ad hoc | Figs. 3, 4 |
| P-11 | Is Tc onset defined by a stated criterion and shown against absolute temperature? (unverified judgement) | ad hoc | Sec. 3.2 |
| P-12 | Is a habit classification backed by a count and distribution of L/W? (unverified judgement) | ad hoc | Sec. 2 |
| P-13 | Are the measured crystals themselves assigned to a structure? (unverified judgement) | ad hoc | Sec. 4 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py) or web search. No notice was reported by the lookups.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] Sari et al., JPS Conf. Proc. (this volume) | lattice parameters, structure assignment, Raman values | Sec. 2, 3.1, 4 | open preprint arXiv:2612.03063v1 matches authors and topic | high |
| [8] Sari et al. 2023 | earlier report of 4.6 K; "full-volume" crystals | Sec. 1, 3.2, 4 | matches | high |
| [15] Wakamatsu et al. 2022 | full-volume crystals | Sec. 4 | matches | high |
| [6] Oike et al. 2024 | growth method, Fig. 1(c), partial volume, doped-Mott picture | Sec. 2, 4 | matches | medium |
| [7] Li et al. 1998 | two crystal forms, only monoclinic superconducts | Sec. 1, 4 | matches (doi:10.1021/cm9706457) | medium |
| [14] Priya et al. 2026 | orthorhombic form, Tc ≈ 3.5 K | Sec. 4 | matches | medium |
| [11] Prozorov and Kogan 2018 | demagnetization method | Sec. 2 | matches | medium |
| [3] Oike et al. 2015 | partial volume, background | Sec. 1, 4 | matches | medium |
| [5] Suzuki et al. 2022 | coherence length | Sec. 1, 4 | matches | medium |
| [9] Sari et al. 2023, Solid State Phenom. | SQUID method, crystal-to-crystal variation | Sec. 1, 2 | record doi:10.4028/p-1xerwq found in Phase 7; abstract only | medium |

Background, low priority: [1] (no identifier, not checked), [2], [4], [12], [13] (no identifier in the paper; not confirmed).

Incomplete citations: [10] is cited as "D. P. Sari et al.: JPS Conf. Proc. (this volume)" with no title or full author list.
Uncited relevant work: none named.
