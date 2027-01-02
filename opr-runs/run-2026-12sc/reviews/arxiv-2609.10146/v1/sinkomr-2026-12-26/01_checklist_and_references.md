# Phase 1: Checklist and reference triage

## Part A: Checklist
No user concerns. Dropped core items: controls 2 (blinding; instrument-array characterization), statistics 2 (no significance thresholds).
Techniques with ad hoc items: resonator trimming, yield/scatter modelling, resonator noise and Q. Pixel mapping: no ad hoc item.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available, and do they cover each result? | C-AVAILABILITY | p.9 |
| P-2 | Do yield, σ, σlim and Q carry uncertainties or a stated derivation? | C-UNCERTAINTY | p.6–7 |
| P-3 | Is there a comparison where the pitch effect should be absent? | C-CONTROLS | Fig. 6 |
| P-4 | Are alternative causes of spatial patterns tested by measurement? | C-CONTROLS | Sec. III B |
| P-5 | Is every analysis step stated well enough to repeat? | C-PROCESSING | Figs. 4, 5 |
| P-6 | Do features survive other processing choices (fit degree, λmin, Q)? | C-PROCESSING | Figs. 4, 5 |
| P-7 | Is each conclusion matched to a shown result? | C-EVIDENCE | Sec. IV |
| P-8 | Do values agree across abstract, text, figures, table and captions? | C-CONSISTENCY | all |
| P-9 | Can quoted numbers be recomputed? | C-CONSISTENCY | p.6–9 |
| P-10 | Are sample numbers and exclusions (chips, detectors) disclosed? | C-STATISTICS | p.7 |
| P-11 | Is the collision model's σ the one its formula assumes? | ad hoc: Liu et al. 2017 (arXiv:1711.07914) | Eq. (1) |
| P-12 | Are yield before and after computed with the same collision criterion and denominator? | ad hoc: Shu et al. 2018 (arXiv:1808.03779) | Fig. 4 |
| P-13 | Are Q and noise compared on the trimmed array, under matched readout conditions? | ad hoc: Shu et al. 2018 (arXiv:1808.03779) | p.7 |

## Part B: Reference triage
Record check by identifier lookup (scripts/verify_citations.py): [2],[3],[6],[14]–[18],[21],[22],[24]–[26],[30],[32],[35],[39] found; [35], [39] differ only in year (arXiv year versus cited publication year). [19], [23] identifiers resolved by Crossref search (10.1063/5.0058335, 10.1063/1.5040968) and match title and journal. No notice seen.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [22] Liu 2017 | source of Eq. (1); trimming benchmark σ | p.2 | high |
| [23] Shu 2018 | benchmark σ = 1.8e-4; contact-lithography trimming | p.1–2 | high |
| [19] Shu 2021 | σ range; σ = 3.5e-4 after trimming | p.1–2 | high |
| [17] Karatsu 2026 | "lowest σ without trimming" 4.7e-4 | p.2 | high |
| [15] Reyes 2025 | σ = 1e-3 | p.2 | medium |
| [21] Middleton 2024 | σ up to 1e-2; mapping | p.2, p.4 | medium |
| [18] Huber 2026 | multiplexing 4000 on 2 octaves | p.1 | medium |
| [24] Liu 2017 mapper | "laser scanning" trimming | p.2, p.4 | medium |
| [2] Walter 2020 | multiplexing 2000 | p.1 | medium |
| [25] Kouwenhoven 2023 | design basis, noise method | p.3, p.7 | medium |
| [30] Noroozian 2012 | spatial separation of close frequencies | p.3 | low |
| [32] Olde Scholtenhuis 2026 | field stitching | p.4 | low |

Other references are background, low priority: [1], [3]–[14], [16], [20], [26]–[29], [31], [33]–[39]; [1], [4], [5], [7]–[13], [20], [27]–[29], [31], [33], [34], [36]–[38] not checked (no lookup made).

Placeholders: [9] is "In preparation". No uncited work is proposed.
