# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: solid-state synthesis and single-crystal XRD; SQUID susceptibility; relaxation specific heat with lattice subtraction; pulsed-field magnetization; DFT+U energy mapping; DMRG and MPS purification. Ad hoc items are written for the first, third, fourth and sixth.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 6 |
| P-2 | Do values carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 3–5 |
| P-3 | Are there controls (phase purity, non-magnetic lattice reference)? | C-CONTROLS | p. 2–3 |
| P-4 | Are processing steps (lattice fit, smoothing, field rescaling) stated and robust? | C-PROCESSING | Figs. 3–4 |
| P-5 | Is the evidence proportionate to each headline claim? | C-EVIDENCE | abstract, p. 6 |
| P-6 | Do text, figures and tables agree, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Are sample numbers and scatter stated? | C-STATISTICS | p. 2–3 |
| P-8 | Does the integrated magnetic entropy stay within nR ln(2S+1)? Benchmark: the S = 1/2 entropy is ln 2 per spin [C-001] | ad hoc (specific heat) | Fig. 3c |
| P-9 | Do the calculated curves reproduce exact limits of the stated Hamiltonian (high-temperature C and χ, one-magnon saturation field)? Unverified judgement: textbook statistical mechanics | ad hoc (tensor networks) | Figs. 3–4 |
| P-10 | Is phase purity of the polycrystalline sample shown (powder diffraction)? Unverified judgement | ad hoc (synthesis) | p. 2 |
| P-11 | Is the pulsed-field M(H) calibrated against a low-field absolute measurement? Unverified judgement | ad hoc (pulsed field) | p. 3 |

No core card is dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` on the references with a DOI or arXiv identifier. None carried a correction or retraction notice in that lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [22] Ghosh & Mila | theoretical basis: simplex crystal, plateaus | p. 1, 2, 6 | matches (doi:10.1103/h4xq-s7wp, looked up in Phase 7); read as arXiv:2512.14173 | high |
| [24] Jeschke et al. | method and motivation | p. 2, 4, 6 | matches | high |
| [17] Schmoll et al. | contrary result on NN ruby order | p. 1 | matches | medium |
| [18] Jahromi & Orús | earlier VBC result | p. 1 | matches | medium |
| [11] Farnell et al. | support for ordered NN ruby lattice | p. 1, 6 | matches | medium |

Background, low priority (records match where checked): [1]–[10], [12]–[16], [19]–[21], [23], [25]–[32], [34]–[54]; of these [4], [5], [6], [10], [12], [13], [16], [19], [20], [27], [28], [29], [36], [39], [47], [51] were looked up and match. The rest were not checked.

Placeholders: [33] gives "[URL will be inserted by publisher]"; the material is in the arXiv PDF.

Uncited relevant work: A. F. Mello, E. M. Stoudenmire, J. Tindall, arXiv:2606.07609 (finite-temperature plateaus on the ruby lattice with second-neighbour coupling) [C-007].
