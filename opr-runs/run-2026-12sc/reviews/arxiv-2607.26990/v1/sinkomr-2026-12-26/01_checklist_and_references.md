# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) cubic-anvil high-pressure resistivity, (ii) Montgomery anisotropic resistivity, (iii) identification of density-wave transitions from ρ(T) and dρ/dT, (iv) T-linear / Planckian analysis, (v) single-crystal XRD and STEM characterization. Ad hoc items are written for (ii), (iii), (iv) and (v); (i) is covered by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (dρ/dT, anomaly positions, fits, Montgomery inversion) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods, ED figs |
| P-3 | Do resistivities, temperatures and slopes carry uncertainties? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are uncertainties of geometry, kF, vF and band scaling carried into α? | C-UNCERTAINTY | Supp. pp. 33-34 |
| P-5 | Are contact geometry, pressure scale and thermometry described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | Figs. 2-4 |
| P-7 | Are ordinary alternatives (contacts, current paths, oxygen content, electron-phonon scattering) tested by measurement? | C-CONTROLS | Results |
| P-8 | Are feature positions robust to derivative and fit choices? | C-PROCESSING | ED figs |
| P-9 | Is the evidence proportionate to each claim, with independent probes for density waves and structure? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do the three crystals agree in values and behaviour where the text says so? | C-CONSISTENCY | Figs. 2-4, ED |
| P-11 | Can derived numbers (α, n, slope combination) be recomputed? | C-CONSISTENCY | Supp. |
| P-12 | Do figures show what the text says, with correct cross-references? | C-CONSISTENCY | text, captions |
| P-13 | How many independent crystals support each result, and how were they chosen? | C-STATISTICS | whole paper |
| P-14 | Is the Montgomery geometry (contact positions, faces, thickness correction, homogeneity) given, and is ρc checked by an independent contact configuration? | ad hoc: Montgomery 1971; dos Santos et al. 2011 (neither opened: unverified judgement) | Methods, Figs. 3, ED 6 |
| P-15 | Is a transport anomaly assigned to a specific density wave supported by a probe of that order at those pressures? | ad hoc: Khasanov et al. 2025 (µSR, C-004) | Figs. 2e, 4b |
| P-16 | For a Planckian claim: is T-linearity reproduced, is electron-phonon scattering excluded, and are m*, n from the same pressure and phase? | ad hoc: Hartnoll & Mackenzie 2022 (C-010) | p. 10, Supp. |
| P-17 | Is the oxygen content of the measured crystals determined by a method sensitive to it? | ad hoc: unverified judgement | p. 4, Supp. |

No core card was dropped.

## Part B: Reference triage

The reference list has no DOIs. Records were looked up by DOI or arXiv identifier with `verify_citations.py`. References 3, 7-11, 15-20, 22, 26, 30, 32-33, 35-36, 43-45, 47-49 and supplement refs 1, 3-5 are background or method references, low priority, not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 Kriener (arXiv:2604.13875) | polycrystal comparison; T-linear support | pp. 3, 9-11, Fig. 4b | matches | none | high |
| 46 Yang (ARPES) | n, kF, vF for α | p. 10, Supp. | matches | none | high |
| 28 Bruin | method and comparison data for α | p. 10, Fig. 4c | matches | none | high |
| 34 Sasaki et al., unpublished | structural transition 8-10 GPa; charge-order collapse; lattice contraction | pp. 3, 6, 7, 14 | not found (unpublished) | not checked | high (not obtainable) |
| Supp. 8 Zhang (DFT) | 20 % hopping enhancement | Supp. p. 34 | matches | none | high |
| Supp. 9 Jiang | same | Supp. p. 34 | matches | none | medium |
| 12 Meng | T1 rise similar | p. 6 | matches | none | high |
| 13 Yi | T1 rise similar | p. 6 | matches | none | high |
| 24 Khasanov | assignment of T1, T2 | pp. 3, 6 | matches | none | high |
| 25 Zhao | T2 history | p. 3 | matches | none | medium |
| 1 Sun, 2 Zhang, 4 Wang G | earlier phase diagrams, T1 suppression, structure | pp. 2-4, 6 | matches | none | medium |
| 37 Misawa | Am2m and charge order | p. 4 | matches | none | medium |
| 39 Plokhikh | c-axis stacking | p. 8 | matches | none | medium |
| 40 Chen | short c-axis SDW correlation | p. 8 | matches | author correction (acknowledgement sentence only, C-022) | medium |
| 41 Li | LBCO decoupling and anisotropy | pp. 8-9 | matches | none | medium |
| 42 Basov & Timusk | anisotropy of cuprates | p. 9 | matches | none | low |
| 14 Shi | T2 / SDW | p. 2 | matches (10.1038/s41467-025-63701-x) | none | low |
| 38 Montgomery | method | p. 7, 14 | matches | none | low |

**Incomplete citations:** ref 34 is "Unpublished" with no title, although the structural boundary drawn on every phase diagram rests on it.

**Relevant work not cited:** none named beyond the cited list. (Wang L. et al., supplement ref 2, gives the low-temperature structure and is cited only in the supplement for the ambient structure.)
