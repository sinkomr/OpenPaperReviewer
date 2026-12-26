# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dc magnetization, relaxation heat capacity, resistivity, critical-field analysis, point-contact spectroscopy, ARPES, single-crystal XRD, EDS/ICP-OES. Ad hoc items are written for heat capacity, point contacts and ARPES. No core card is dropped whole; the protection-against-expectation item of C-CONTROLS (blinding, randomization) is dropped as not applicable.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, analysis and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Tc, Hc1, Hc2, ξ, λ, ΔC/γTc |
| P-3 | Are instruments and geometry described, with demagnetization treated? | C-UNCERTAINTY | Figs. 2–5 |
| P-4 | Is there a control where each effect should be absent? | C-CONTROLS | Fig. 2b, Fig. 7 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | PC enhancement, broadening, arcs |
| P-6 | Are processing steps (criteria, fits, shifts, extrapolations) described and robust? | C-PROCESSING | Figs. 4, 5, 7e |
| P-7 | Is evidence in proportion to each claim, with independent lines? | C-EVIDENCE | headline claims |
| P-8 | Do the abstract and conclusions match the results? | C-EVIDENCE | abstract, p. 8 |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | text, Figs. 2–6 |
| P-10 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 4–6 |
| P-11 | Are sample numbers stated (crystals, cleaves, contacts)? | C-STATISTICS | Figs. 6, 7 |
| P-12 | Is ΔC at Tc obtained by a stated entropy-conserving construction, and compared with the BCS value 1.43 through a gap model? | ad hoc; Johnston, Supercond. Sci. Technol. 26, 115011 (2013), doi:10.1088/0953-2048/26/11/115011 | Fig. 2b |
| P-13 | Are point-contact features checked for non-ballistic (critical-current or heating) origin, and is the Tc/field criterion stated? | ad hoc; Sheet et al., Phys. Rev. B 69, 134507 (2004), doi:10.1103/PhysRevB.69.134507 | Fig. 6 |
| P-14 | Is a claim about topological Fermi arcs consistent with the symmetry requirement for Weyl points? | ad hoc; Armitage et al., Rev. Mod. Phys. 90, 015001 (2018), doi:10.1103/RevModPhys.90.015001 | Fig. 7 |
| P-15 | Is absence of a surface state shown with resolution and coverage that would detect it, against a positive control? | ad hoc; Kuibarov et al., Nature 626, 294 (2024), doi:10.1038/s41586-023-06977-7 | Fig. 7a–d |

## Part B: Reference triage

Records were looked up with `verify_citations.py` using identifiers supplied by the reviewer (the reference list prints none except arXiv numbers for [16], [17]); where a supplied DOI was wrong it was replaced after a title search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Takaki 2022 | sole support for the structural transition, earlier Tc, γ, ΘD, Tc(x) rate | pp. 1, 2, 4, 6, 8 | matches | none found | high |
| [9] Kuibarov 2024 | Fermi arcs, terminations, comparison | pp. 1, 2, 7 | matches | none found | high |
| [31] Palumbo 2025 | calculated bands; semimetal-to-metal | pp. 6, 7 | matches (doi:10.1103/bb1q-4qt5) | none found | high |
| [15] Bashlakov 2022 | PC enhancement, "4 T" | pp. 1, 5, 6 | matches (arXiv:2205.06610) | none found | high |
| [35] Vocaturo 2024 | band calculations of the transition; Weyl nodes | pp. 7, 8 | matches | a correction is registered (2025) | medium |
| [18] Kudo 2021 | related bulk superconductor, Pt-excess ratio | pp. 1, 2, 6 | matches | none found | medium |
| [36] Kvitnitskaya 2026 | PC enhancement in γ-PtBi2 | p. 8 | matches (doi:10.1088/1361-6668/ae61fb) | none found | medium |
| [39] Naidyuk, Gloos 2018 | MoTe2 PC enhancement | p. 8 | matches | none found | medium |
| [13] Zabala 2024 | inhomogeneous bulk SC; tension | pp. 1, 7 | matches (doi:10.1088/1361-648X/ad3878) | none found | medium |
| [3] Xing 2020 | Bi-deficient composition | p. 6 | matches | none found | medium |
| [8] Schimmel 2024, [10] Changdar 2025, [17] Huang 2025 | background: surface SC, nodes | pp. 1, 2, 8 | match; [17] has a different title in its latest arXiv version | none found | low |

Background, low priority: [1], [2], [4]–[7], [12], [16], [19], [21]–[30], [33], [34], [37], [38]. Records of [1], [2], [4]–[7], [12], [16], [24], [29], [30], [33], [37] match; [34] matches as doi:10.1088/1361-6463/abe78b; [25] as doi:10.1103/5q36-wgl9; [38] as doi:10.1063/10.0002149; [11], [14], [19], [21]–[23], [26]–[28] not checked.

- Placeholder citation: [26] "URL-will-be-inserted-by-publisher" (the supplementary material); [32] is a footnote with analysis inside the reference list.
- Uncited work: none named.
