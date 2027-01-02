# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; nothing dropped):

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data for the main results deposited? | Data statement |
| P-2 | C-AVAILABILITY | Is code or enough analysis detail given? | Sec. 4 |
| P-3 | C-UNCERTAINTY | Do reported quantities carry uncertainties? | FWHM, widths, percentages |
| P-4 | C-UNCERTAINTY | Are calibration and resolution described? | Table 2 |
| P-5 | C-CONTROLS | Is there a null or baseline in which the claimed effect is absent? | Secs. 2.2, 2.3 |
| P-6 | C-CONTROLS | Were choices protected against expectation? | thresholds, extrema, examples |
| P-7 | C-CONTROLS | Are ordinary alternatives tested? | headline results |
| P-8 | C-PROCESSING | Is every processing step described? | Sec. 4 |
| P-9 | C-PROCESSING | Do results survive reasonable processing choices? | thresholds, score filter |
| P-10 | C-EVIDENCE | Are conclusions matched to results? | abstract, Sec. 3 |
| P-11 | C-EVIDENCE | Is there more than one independent line of evidence? | pore sizes, SR |
| P-12 | C-CONSISTENCY | Are values and descriptions the same everywhere? | whole paper |
| P-13 | C-CONSISTENCY | Can derived numbers be recomputed? | Table 1, filter, split |
| P-14 | C-CONSISTENCY | Do figures show what the text says? | S6, Fig. 7, Fig. 8 |
| P-15 | C-STATISTICS | Is the unit of replication stated and independent? | one specimen; patches |
| P-16 | C-STATISTICS | Are effect sizes reported, not only counts? | Sec. 2.3.2 |

Ad hoc items (techniques: cross-modal GAN super-resolution; random-forest segmentation; porosimetry comparison; FSC):

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-17 | ML: are train and test samples independent (spatial leakage)? | C-003 (Kapoor and Narayanan) | Sec. 4.7.1 |
| P-18 | ML: does model or metric selection avoid the test set? | Cawley and Talbot (C-011) | Secs. 2.3.3, 4.7.4 |
| P-19 | SR: is the gain compared with a simple non-learned baseline? | unverified judgement | Sec. 2.3.2 |
| P-20 | Segmentation: is it scored quantitatively against a reference? | C-001 (correlative precedent; abstract only) | Sec. 2.2 |
| P-21 | Porosimetry versus images: is the throat-size bias of intrusion treated? | C-004 (Zhang et al.) | Fig. S6 |

FSC is used by the paper only to state resolution; no item beyond P-4 was written for it.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Apeleo Zubiri 2021 | background and AI segmentation; bears on novelty | Sec. 1 | matches | none seen | high |
| [27] Furat 2022 | basis of the SR method | Sec. 1, 2.3.1 | matches | none seen | medium |
| [73] Song 2023 | basis of the network and loss | Sec. 2.3.1, 4.7 | matches | none seen | high |
| [15] Dahl 2023 | pore-size algorithm | Sec. 4.6.4 | matches | none seen | medium |
| [38] Kichigin 2025 | proxigram workflow | Sec. 4.6.5 | matches | none seen | medium |
| [47] León y León 1998 | Washburn analysis | Sec. 4.1 | matches | none seen | medium |
| [55] Nguyen 2024 | support for atomic-resolution ptychographic tomography | Sec. 1 | matches | none seen | low |
| [60] Romanov 2024 | same | Sec. 1 | matches | none seen | low |
| [14] Dahari 2023, [77] Ugolkov 2025 | prior GAN work | Sec. 1 | match | none seen | low |
| [82], [97] | Zernike halo and shade-off | Sec. 1, 4.3 | match | none seen | low |
| [43] Kumar 2015 | listed in the bibliography; phase retrieval context | — | matches | none seen | low |
| [57] Odena 2016 | origin of periodic artefacts | Sec. 2.3.3 | matches | none seen | low |

Background, low priority, not checked (no identifier printed in the reference list): all other references.

Incomplete citations: none found. The list prints no DOIs.

Relevant work not cited: none named. A search found no ET-target super-resolution of nano-CT.
