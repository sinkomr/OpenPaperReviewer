# Checklist and references

## Part A: Checklist

Techniques that matter: (T1) resonator loss versus power and temperature; (T2) resonator noise and frequency stability; (T3) participation-ratio decomposition; (T4) film growth and characterization. Ad hoc items were written for all four. Ad hoc benchmarks: McRae et al. 2020 (C-001), Read et al. 2023 (C-002), Kopas et al. 2022 (C-003), Temples et al. 2024 (C-004).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or a data statement given? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis repeatable or code available? | C-AVAILABILITY 2 | DCM, noise, FEM |
| P-3 | Do headline values carry uncertainties and say how obtained? | C-UNCERTAINTY 1 | p. 4–7 |
| P-4 | Are uncertainties and model assumptions carried into derived values? | C-UNCERTAINTY 2 | Fδ, δMS |
| P-5 | Are calibrations (power, ⟨n⟩, temperature) described? | C-UNCERTAINTY 3 | p. 3–4 |
| P-6 | Does the control differ only in the hBN? | C-CONTROLS 1 | p. 2–3 |
| P-7 | Are alternatives for the loss and noise difference tested? | C-CONTROLS 3 | Results |
| P-8 | Are processing steps and fit ranges described and robust? | C-PROCESSING 1, 3 | Fig. 4, 5 |
| P-9 | Is evidence in proportion to each claim and conclusion? | C-EVIDENCE 2, 3 | abstract, conclusion |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-11 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY 2, 3 | Fig. 3, 4, 11 |
| P-12 | Is the number of independent samples stated and adequate? | C-STATISTICS 1 | chips and resonators |
| P-13 | Are exclusions and representative choices disclosed? | C-STATISTICS 3 | Fig. 4c, 5, 6 |
| P-14 | Is scatter in keeping with the stated noise? | C-STATISTICS 4 | Fig. 3, 4b |
| P-15 | T1: Is loss measured down to ⟨n⟩ ≈ 1 or a TLS power model fitted (FδTLS, nc, β, other loss)? (C-001) | ad hoc | Fig. 3 |
| P-16 | T1: Are TLS and residual loss separated before a material comparison? (C-001) | ad hoc | Fig. 3 |
| P-17 | T3: Are participation ratios, layer thicknesses and permittivities stated and consistent with the published design? (C-003) | ad hoc | p. 6–7 |
| P-18 | T3: Is the interface-loss decomposition constrained by more than one geometry, or its degeneracy stated? (C-002) | ad hoc | p. 6–7 |
| P-19 | T2: Is TLS noise separated from amplifier noise and its power scaling tested over enough points? (C-004) | ad hoc | Fig. 5, 11 |
| P-20 | T4: Is the film as measured (under Nb) characterized? | ad hoc, unverified judgement | p. 2, App. B |

Core items dropped: C-CONTROLS 2 (blinding is not customary for this measurement and no claim turns on it); C-CONSISTENCY 4 and C-EVIDENCE 1, 4 (no repeated panels noticed, no tier-3 value beyond a known limit); C-PROCESSING 2 is folded into P-1; C-STATISTICS 2 into P-3.

## Part B: Reference triage

Record checks used `verify_citations.py` with identifiers found for the listed references; several identifiers were supplied by the reviewer because the list prints none.

| Ref. | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 38 | source of the exfoliated-hBN loss value | p. 2 | matches | none | high |
| 42 | source of sapphire loss and of δSA | p. 2, 6 | matches | none | high |
| 45 | device layout and design intent | p. 2 | matches | none | high |
| 54 | same-layout benchmark for control δiLP | p. 4 | matches (arXiv 2025; cited as APL 2026) | none | high |
| 67 | benchmark for control Fδ | p. 5 | matches | none | high |
| 73 | surface permittivities | p. 6 | matches (year printed 2022, record 2023) | none | medium |
| 21 | noise model | p. 7 | matches | none | medium |
| 40 | photon number; method | p. 3 | mismatch: authors printed "H. Wang, C. R. McRae, …"; record lists McRae first | none | medium |
| 43 | silicon loss value | p. 2 | matches | correction (doi:10.1103/PhysRevApplied.18.034013, 14 Dec 2022) | low |
| 44 | sputtered BN loss; Fδ scale | p. 2, 6 | matches | none | medium |
| 76 | CVD hBN alternative | p. 8 | matches | none | low |
| 68, 69, 70 | other deposited dielectrics | p. 5–6 | matches | none | low |

Other references (1–37, 39, 41, 46–53, 55–66, 71, 72, 74, 75) are background, low priority. Not found or incomplete: [46] is "in preparation"; [47] gives no venue; [63] gives only authors and year; [55] was not checked (the identifier tried has no record). Records with a DOI or arXiv identifier that were checked showed matching first authors.

Incomplete citations in the text: none marked "[ref]".

Relevant uncited work: none named.
