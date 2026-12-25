# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux growth and XRD; magnetometry with Curie–Weiss and CEF analysis; resistivity and magnetoresistance; specific heat; dHvA; DFT topology. Ad hoc items are written for magnetometry/CEF, dHvA, specific heat and DFT. Their benchmarks are textbook practice (Shoenberg, Magnetic Oscillations in Metals; Hutchings 1964) that was not opened in this run, so the ad hoc items are unverified judgement.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available and identified? | C-AVAILABILITY | data statement |
| P-2 | Do reported quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Table 1, CEF, dHvA |
| P-3 | Is instrument calibration or geometry-factor uncertainty described? | C-UNCERTAINTY | ρ, M |
| P-4 | Is there a non-magnetic reference showing the effects absent? | C-CONTROLS | Y, Lu |
| P-5 | Are ordinary alternatives tested for interpretations? | C-CONTROLS | first-order, disorder, dHvA |
| P-6 | Are processing steps described (background, extrapolation, FFT)? | C-PROCESSING | Cp, dHvA |
| P-7 | Are features robust to processing choices? | C-PROCESSING | entropy, FFT |
| P-8 | Do independent measurements support headline claims? | C-EVIDENCE | TN, metamagnetism |
| P-9 | Do abstract and conclusions state no more than the results? | C-EVIDENCE | abstract, Sec. 5 |
| P-10 | Do values agree between text, figures, captions, tables? | C-CONSISTENCY | all |
| P-11 | Do derived numbers recompute? | C-CONSISTENCY | dHvA areas, dG, CEF |
| P-12 | Is the number of crystals per result stated? | C-STATISTICS | all |
| P-13 | Curie–Weiss: fit window, averaging definition, sensitivity | ad hoc (unverified) | θ, µeff |
| P-14 | CEF: is the high-temperature relation used self-consistently? | ad hoc (unverified) | Appendix A |
| P-15 | dHvA: is effective mass or Dingle temperature measured before calling pockets light or mobile? | ad hoc (unverified) | Fig. 4 |
| P-16 | Cp: is the lattice reference adequate and the low-T extrapolation justified? | ad hoc (unverified) | entropy |
| P-17 | DFT: are structure, SOC and invariants stated and shown? | ad hoc (unverified) | Fig. 12 |

Dropped: the protection-against-expectation question of C-CONTROLS (no human-scored outcomes); separate-measurements duplication check found nothing to compare.

## Part B: Reference triage

Records were looked up by bibliographic query on Crossref and on arXiv (2026-12-22). No update or retraction notice was returned for any record looked up.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [19] Zhao & Parthé 1990 | structure type | intro, 3.1 | not checked (query returned only a ChemInform abstract of it) | medium |
| [20] Wang 2021 GdAlGe (polycrystal) | prior TN | intro | matches | medium |
| [21] Wang 2021 Tb, Er | comparison | 3.2.3, Table 1 | matches | medium |
| [22] Wang 2022 Dy, Ho disordered | comparison; disorder question | 3.1, 3.2.4–5 | matches | high (abstract not reachable) |
| [23] Gouda 2022 TbAlGe | comparison | 3.2.3 | matches | medium |
| [24] Kumar 2026 TbAlGe | comparison | 3.2.3, Table 1 | matches | medium |
| [25] Laha 2025 GdAlGe | comparison | intro, 3.2.2 | matches | medium |
| [9] Suzuki 2019 | background number (1000 %) | intro | matches | low |
| [44] Noakes 1982 | basis for de Gennes violation | 4.1 | matches | medium (not opened) |
| [45] Dunlap 1983 | basis for θavg cancelling CEF | 4.1 | matches | medium (not opened) |
| [48], [53], [54] | CEF–θ relations | App. A | [48], [53] match; [54] not checked | medium (not opened) |
| [55] Lee 2021 RhBi2 | comparison | 4.2 | matches | low |

Other references, background, low priority: [1]–[8], [10]–[18], [26]–[43], [46], [47], [49]–[52]; not individually checked unless listed above ([40]–[43], [46] match).

Incomplete or placeholder citations: none. The list is printed out of numerical order (cosmetic). The text's statement that the second GdAlGe transition was not seen "in the polycrystalline samples" follows a citation of [25], which is a single-crystal study; the polycrystal work is [20].

Relevant work not cited: none that a reader would have expected at posting. (A later preprint, arXiv:2611.23181, on Dy and Ho crystals appeared after this paper and is used here only for comparison.)
