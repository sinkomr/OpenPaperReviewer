# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: STM/STS, XRD/XRR, magnetometry, magnetotransport (MR, Hall, weak (anti)localization). Ad hoc items are written for STS, XRD epitaxy and magnetotransport.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data, and where needed the analysis detail, available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, and are calibrations described? | C-UNCERTAINTY | gap, TC, n, MR, lattice |
| P-3 | Is there a comparison where the effect should be absent (bare EuO, Bi on a nonmagnetic substrate, bare substrate transport)? | C-CONTROLS | all headline claims |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | gap, edge states, MR |
| P-5 | Are processing steps (derivatives, normalization, fits) described and robust? | C-PROCESSING | Figs. 2d, 3b, 4 |
| P-6 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | QSH, edge states, SOTI platform |
| P-7 | Do conclusions match results, and are values within established limits? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values and samples agree everywhere; do derived numbers recompute? | C-CONSISTENCY | TC, a, gap, transport |
| P-9 | Do figures show what the text says, with axes and units? | C-CONSISTENCY | Figs. 1–4 |
| P-10 | Is the number of independent samples, islands and spectra stated, and analysis choices disclosed? | C-STATISTICS | STS, transport |
| P-11 | STS: is the gap defined by a stated criterion on reproducible spectra, with thermal broadening and set point given? (benchmark: Reis et al., C-002, who report edge/bulk spectra on a terminated edge) | ad hoc | Figs. 1i, 2d |
| P-12 | STS: is an edge state shown by a spatial profile/map on a characterized edge, relative to bulk and with decay length? (benchmark: C-002) | ad hoc | Fig. 2 |
| P-13 | Topology of Bi(110)/(012) films: is atomic buckling measured or calculated, since topology depends on it? (benchmark: Lu et al., C-003) | ad hoc | QSH claim |
| P-14 | XRD: is in-plane registry shown (φ-scan, RHEED/LEED) before "epitaxial, single-crystalline"? (unverified judgement: standard thin-film practice) | ad hoc | Fig. 1b |
| P-15 | Magnetotransport: are parallel conduction paths excluded and is the sign and size of the low-field term consistent with the fitted model? (benchmark: HLN expression as written in C-019) | ad hoc | Figs. 3, 4 |

No core card item was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (DOIs built or searched in this run) in `refs.json`; notices from the same lookup.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Chen et al. 2020 | theoretical basis of the whole argument | abstract, Sec. I, III | matches | none found | high |
| [41]/[17] Reis et al. 2017 | benchmark for the gap magnitude and QSH | Sec. III | matches | none found | high |
| [22] Han et al. 2022 | theory for in-plane magnetization | Sec. I | matches | none found | medium |
| [21] Ezawa 2018 | cited for magnetic-order-driven transition | Sec. I | matches | none found | medium |
| [30] Santos et al. 2008 | number: EuO spin splitting | Sec. III | matches | none found | medium |
| [31] Zhang et al. 2018 | source of bulk EuO lattice value | Sec. III | matches | none found | medium |
| [27] Nagao et al. 2004 | lattice convention; Bi(012) allotrope | Sec. II, III | matches | none found | medium |
| [38] Koch et al. 2024 | expected unit cell | Sec. III | matches (DOI found by search) | none found | medium |
| [39] Takahashi et al. 2022 | α-phase identification | Sec. III | not checked: no identifier found | not checked | low |
| [40] Zhang et al. 2016 | cited for α-phase "previously identified in epitaxial Bi films" | Sec. III | matches | none found | medium |
| [24]/[12] Schindler et al. 2018 | 1D edge states of QSH | Sec. III | matches | two corrections on the record (doi:10.1038/s41567-018-0308-4, doi:10.1038/s41567-020-0902-0) | low (background use) |
| [48]–[50] Feng, Xiong, He | carrier-density comparison | Sec. III | matches | none found | medium |
| [42] Marcano et al. 2010 | bulk/surface interplay | Sec. III | matches | none found | low |

Background (low priority): [2]–[11], [13], [16], [18]–[20], [23], [28], [29], [33], [36], [37], [43]–[47] ([28] and [43]–[47] not checked, no identifier looked up). [15] exists as Phys. Rev. Applied 23, L061001, doi:10.1103/fwrg-3dr2 (found by search). [26] (doi:10.1088/1361-648X/ada479), [32] (doi:10.1016/j.tsf.2017.06.048) and [34] (doi:10.1007/s00339-015-9337-3) were found by title search; records agree. [14], [25], [35] not checked. [12] and [24], and [17] and [41], are the same works listed twice.

Incomplete or placeholder citations: none. Duplicated entries: [12]=[24], [17]=[41].

Relevant work not cited:
- Lu et al., Nano Lett. 15, 80 (2015), doi:10.1021/nl502997v: topology of Bi(110) films depends on atomic buckling. A reader would expect it wherever a Bi(012) film is called QSH.
- Salehitaleghani et al., arXiv:2301.00402: α-bismuthene self-assembles on HOPG, a nonmagnetic substrate, and its edge states depend on thickness.
- Liu et al., Phys. Rev. B 110, 195427 (arXiv:2410.19369): trivial-to-nontrivial transition in bilayer Bi(110) with buckling.
- Stühler et al., Nat. Phys. 16, 47 (arXiv:1901.06170): the Tomonaga–Luttinger result the paper alludes to without a citation.
