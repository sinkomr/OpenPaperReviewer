# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: dual-gated dc and lock-in magnetotransport, differential resistance, Landau fans and Středa analysis, in-plane-field dependence. Ad hoc items were written for superconductivity identification and for quantum-anomalous-Hall identification.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code reachable? | C-AVAILABILITY | data statement |
| P-2 | Do Tc, Bc, resistances carry uncertainties? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is thermometry and calibration described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | halo nonlinearity, S17 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pairing claims |
| P-6 | Are processing steps and thresholds stated and robust? | C-PROCESSING | Tc fits, maps |
| P-7 | Is evidence proportionate for tier-3 claims? | C-EVIDENCE | pairing, Pauli, coherence |
| P-8 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, summary |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | devices, Table S1 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, S7, S14, S15 |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | ξ, BP, flux area |
| P-12 | Number of independent devices per result stated? | C-STATISTICS | D1, D2–D4 |
| P-13 | Superconductivity: is nonlinear transport distinguished from symmetry-broken metals that give resistivity drops without pairing? | ad hoc; benchmark He et al., arXiv:2002.08904 (C-001) | hole pocket |
| P-14 | Superconductivity: is a finite residual resistance characterised and its alternatives addressed? | ad hoc; benchmark Kapitulnik et al., Rev. Mod. Phys. 91, 011002 (C-012) | residual ρ |
| P-15 | Pauli-limit statement: which Tc and which criterion at which gate point? | ad hoc, unverified judgement | B∥ data |
| P-16 | Quantum anomalous Hall: quantized ρxy at B = 0 with small ρxx, hysteresis and Středa slope? | ad hoc; benchmark Su et al., arXiv:2406.17766 (C-002) | electron side |

The fields of no core card were dropped. C-CONTROLS item 2 (blinding, randomization) is not usual for transport and is not applied.

## Part B: Reference triage

Record checks were made with `verify_citations.py` on 29 references with identifiers: 28 matched; [20] failed only because this review's first DOI for it was wrong (the DOI ends 55001-7; the paper prints no DOI), and it was confirmed by search. No notices were reported.

| Ref | Role | Record | Priority |
|---|---|---|---|
| [21] Su et al., Nature 637, 1084 | source of the 1.50° data in Fig. 1e and the abstract's range | matches | high |
| [38] Huo et al., arXiv:2609.12504 | related concurrent result | matches | high (bears on the novelty sentence) |
| [32] Xia et al., Nature 637, 833 | analogy: field-driven superconductor–insulator transition | matches | medium |
| [36] Xia et al., Nature 650, 585 | analogy: neighbouring AF phase | not checked by script; preprint found | medium |
| [37] Guo et al., Nature 652, 622 | analogy | not checked by script; preprint found | medium |
| [18] Chen et al., Nat. Phys. 17, 374 | halo in twisted monolayer-bilayer | matches | medium |
| [20] Waters et al., Nat. Commun. 15, 10552 | family pattern, odd-integer states | matches (by search) | medium |
| [34] Okounkova et al. | anomalous metal in rhombohedral graphene | not checked by script; preprint found | medium |
| [24] Li et al., Nature 655, 892 | a 7/3 state elsewhere | not checked by script; preprint found | low |
| [35] Kapitulnik et al. | anomalous metals review | matches | medium |

Background, low priority: [1]–[17], [19], [22], [23], [25]–[31], [33], [39]–[43]. Those with identifiers matched. [4], [12], [13], [15], [25]–[28], [40], [41] were not checked (no identifier supplied to the script).

Incomplete or placeholder citations: none found.

Relevant work not cited: He et al., "Symmetry breaking in twisted double bilayer graphene" (arXiv:2002.08904), which reports abrupt resistivity drops and nonlinear I–V in a symmetry-broken halo and argues they are not superconductivity. A reader would expect it because the paper's halo and pocket invite the same question.
