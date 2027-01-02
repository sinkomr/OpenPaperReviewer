# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ARPES photon-energy (kz) mapping, circular-dichroism/polarization ARPES and core-level photoemission. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values (shift, kF, vF, Δk⊥, chemical shift) carry uncertainties and a stated procedure? | C-UNCERTAINTY | Figs. 2–6 |
| P-3 | Is there a comparison where each claimed effect should be absent, and are ordinary alternatives tested by measurement? | C-CONTROLS | folding, nodal lines, surface state |
| P-4 | Are normalization, windows, fits and rigid shifts described, and do features survive changes to them? | C-PROCESSING | Figs. 2–6 |
| P-5 | Is the evidence proportionate, with independent lines for headline claims, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Are values and statements consistent between text, captions and figures? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of samples and cleaves stated, and were features reproduced? | C-STATISTICS | whole paper |
| P-8 | Is k⊥ broadening (Δk⊥ ≈ 1/λ) excluded as the origin of intensity from other kz? Benchmark: V. N. Strocov, J. Electron Spectrosc. Relat. Phenom. 130, 65 (2003), doi:10.1016/S0368-2048(03)00054-9. | ad hoc | Figs. 3, 4, S4 |
| P-9 | Is surface character shown by absence of kz dispersion over at least one period? Benchmark: A. Damascelli, Phys. Scr. T109, 61 (2004), doi:10.1238/Physica.Topical.109a00061. | ad hoc | Figs. 4, 5 |
| P-10 | Is a circular-polarization dependence separated from matrix-element and geometry effects before it is read as band splitting? Benchmark: I. Sidilkover et al., Phys. Rev. Research 7, 033027 (2025), doi:10.1103/g9d4-qls9. | ad hoc | Fig. 6, S6, S7 |
| P-11 | Is a claimed band splitting compared with the MDC linewidth and obtained from fits with uncertainties? | ad hoc (unverified judgement) | Fig. 6 |
| P-12 | Does a surface-component assignment in core levels follow the expected λ dependence over the whole photon-energy range? | ad hoc (unverified judgement) | Fig. 2(d,e) |

No core card was dropped. C-CONSISTENCY item 4 (repeated panels) showed nothing: the compared panels differ.

## Part B: Reference triage

Record check: `verify_citations.py` run on all 35 references. All match; Ref. [24] (Gries 1996), whose identifier with angle brackets was truncated in the first lookup, was confirmed on Crossref in Phase 7. One notice: Ref. [34] has a published correction (doi:10.1038/ncomms4336); no claim leans on it.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] Ivanov 2021 | theoretical basis and comparison for all band claims and nodal lines | pp. 2–6 | matches | none found | high |
| [31] Smidman 2013 | source of magnetic wavevectors used to choose q | p. 6 | matches | none found | high |
| [10] Li 2023 | prior ARPES; weak-EF intensity, cleave termination, shift | pp. 1, 4, 5, 6 | matches | none found | high |
| [9] Thamizhavel 2006 | quantum-oscillation study (background) | p. 1 | matches | none found | medium |
| [28] Chen 2018 | basis of the f-localization criterion | p. 4 | matches | none found | medium |
| [29] Skokowski 2019 | supporting report of weak hybridization | p. 5 | matches | none found | medium |
| [11] Furuhashi 2025, [12] Moya 2025 | Weyl-node studies | p. 1 | matches | none found | medium |
| [18] Thamizhavel 2005 | ordering temperatures, growth | p. 2 | matches | none found | medium |
| [33] Strocov 2003 | k⊥ broadening | p. 7 | matches | none found | high |

Background, low priority: [1]–[3], [5]–[8], [13]–[17], [19]–[27], [30], [32], [34], [35].

**Incomplete or placeholder citations:** none in the main text. The supplement repeats Ref. [4] as [S9].

**Relevant work not cited:** none named.
