# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: none dropped.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and propagated into derived quantities? | C-UNCERTAINTY | Sec. IV transport |
| P-3 | Are instruments and momentum conversion calibrated and described (kz, inner potential)? | C-UNCERTAINTY | Fig. 3 |
| P-4 | Is there a control where the claimed effect should be absent, and are alternatives measured? | C-CONTROLS | CD, WAL, surface states |
| P-5 | Are processing steps (dichroism subtraction, guides, shifts) described, with raw data? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do values agree between text, panels and figures? | C-CONSISTENCY | Fig. 4 |
| P-9 | Can derived numbers be recomputed from the quoted inputs? | C-CONSISTENCY | two-band fit, MR |
| P-10 | Are the number of crystals and the selection rule stated? | C-STATISTICS | whole paper |
| P-11 | Ad hoc, ARPES topology: do the bulk Z2 indices and surface orientation allow protected states, by surface fermion parity? Benchmark: Fu and Kane, PRB 76, 045302; Fu, Kane, Mele, PRL 98, 106803. | ad hoc | Figs. 2, 3 |
| P-12 | Ad hoc, ARPES: is surface origin shown by kz independence with a stated kz conversion over a full period? Benchmark: Damascelli et al., RMP 75, 473. | ad hoc | Fig. 3a,b |
| P-13 | Ad hoc, CD-ARPES: are geometry and final-state effects excluded before reading dichroism as spin? Benchmark: Scholz et al., PRL 110, 216801. | ad hoc | Fig. 3c,d |
| P-14 | Ad hoc, longitudinal magnetotransport: is current jetting excluded by contact geometry or potential-distribution tests? Benchmarks: Arnold et al., Nat. Commun. 7, 11615; dos Reis et al., NJP 18, 085006; Liang et al., PRX 8, 031002. | ad hoc | Fig. 4e |
| P-15 | Ad hoc, quantum interference: is the cusp's size compared with e²/h per conducting sheet, and its field-angle dependence with the channel's dimensionality? Benchmark: unverified judgement (textbook scale e²/h, computed in this review). | ad hoc | Fig. 4e |

Techniques: ARPES, circular-dichroism ARPES, DFT slab/bulk, magnetotransport and two-band Hall analysis. Ad hoc items written for ARPES topology, kz, CD, longitudinal MR and quantum interference. None for XRD/SEM or DFT setup.

## Part B: Reference triage

Record check by `verify_citations.py` on the identifiers looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [23] Xu et al. | basis of Z2 indices and surface convention | Intro, Fig. 1 | matches | none found | high |
| [25] B. Wang et al. | TCI phase | Intro | matches | none found | medium |
| [29] Lee et al. | prior TaSb2 studies | Sec. IV end | lookup of a guessed DOI failed; found as Nano Converg. 11, 50 (2024), cited as "11, 1" | none found | high |
| [32] Y. Li et al. | sole TaSb2 support for the WAL attribution | Sec. IV | matches | none found | high |
| [62] Roy et al. | WAL attribution (TaAs2 nanowires) | Sec. IV | matches | none found | high |
| [45] Pauly et al. | weak TI surfaces | Intro | matches | none found | low |
| [37], [38] Lou et al. | bulk open-orbit FSs | Sec. IV | matches | none found | medium |
| [36] Pariari et al. | anisotropy, prior work | Sec. IV | matches | none found | low |
| [56], [57], [58] | CD couples to spin | Sec. IV | [56], [57] match; [58] has no identifier, not checked | none found | medium |
| [61], [63]–[66] | comparisons | Sec. IV | match | none found | low |
| [43] Fu and Kane | classification | Intro | matches | none found | high (used by this review) |
| [47] Cao et al. | TCI | Intro | matches | none found | low |

Background references, record not checked (low priority): [1]–[22], [24], [26]–[28], [30], [31], [33]–[35], [39]–[42], [44], [46], [48]–[55], [59], [60]. [28] and [30] are the same work listed twice.

Incomplete citations: none found. [54] is a bare website. [58] has no venue or identifier.

Relevant work not cited: Scholz et al., PRL 110, 216801 (2013), because it bears directly on reading circular dichroism as spin texture. Lee et al. is cited as [29] but its surface-state result on the same plane is not discussed.
