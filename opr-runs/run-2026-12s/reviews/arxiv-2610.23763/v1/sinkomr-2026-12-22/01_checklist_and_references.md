# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: nonlocal magnon transport with a dc gate, micro-BLS, MuMax3 simulation. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Are headline quantities given with uncertainties and calibration? | C-UNCERTAINTY | Figs 1-4 |
| P-3 | Is there a control where the effect should be absent, and are alternatives tested? | C-CONTROLS | Figs 2, 3 |
| P-4 | Are processing and fitting steps described and robust? | C-PROCESSING | Figs 3, 4 |
| P-5 | Do independent lines of evidence match the size of each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures and captions agree; can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are device numbers, replication and scatter stated? | C-STATISTICS | Figs 1-3 |
| P-8 | Is the gate response separated into current-odd (SOT) and current-even (Joule heating) parts, or is temperature measured? | ad hoc; benchmark Gückelhorn et al., arXiv:2008.01416 [C-004] | Fig. 2 |
| P-9 | Is the threshold identified independently (inverse intensity vs current, linewidth minimum) and at both current polarities? | ad hoc; benchmark Lee et al. [C-006] (linewidth/power analysis); polarity check as in Ren et al. [C-003] | Fig. 3 |
| P-10 | Is nonlinear damping identified from a measured quantity that separates it from heating and multimode broadening? | ad hoc; benchmark Lee et al. [C-006] | Fig. 3c |
| P-11 | Are simulation parameters stated, and is the output shown to be above numerical noise and converged? | ad hoc; ad hoc; the MuMax3 paper [C-009] gives single-precision noise levels of the solver, not a criterion for outputs | Fig. 4 |

No core card was dropped. Blinding (part of C-CONTROLS) does not apply.

## Part B: Reference triage
| Ref | Role | Record check | Notices | Priority |
|---|---|---|---|---|
| 6 | three-terminal magnon modulation | mismatch: journal given as Phys. Rev. B 93, 020403 (title, first author, year match the Phys. Rev. Lett. 120, 097702 record; the paper lists two authors, the record has four) | none | medium |
| 7 | factor-of-two enhancement in YIG | matches arXiv:1812.01334; a journal version exists (Phys. Rev. Lett. 123, 257201) | none | high |
| 8 | factor-of-two enhancement in YIG; modulation | matches | none | high |
| 9 | nonlinear frequency shift | matches | none | medium |
| 10 | AO onset; extra dissipation | matches | none | medium |
| 19 | AO detection in LAFO | matches DOI 10.1021/acs.nanolett.4c06305 | none | high |
| 38 | nonlinear damping | matches | none | high |
| 39 | nonlinear damping by mode coupling | matches | none | high |
| 37 | nonlinear frequency shift theory | mismatch: paper gives "45, 064047"; article number copied form does not fit an IEEE Trans. Magn. article (record confirms title, authors, year; page not checked) | none | low |
| 5 | low damping LAFO | matches | author correction (affiliation) doi:10.1038/s41467-023-43051-2 | low |

Background, record matches, low priority: 11, 17, 20, 26, 34, 35, 36, 41. Record lookup failed or not found for 30 and 32 (background). Refs 1-4, 12-16, 18, 21-25, 27-29, 31, 33, 40, 42, 43: not checked (background, no identifier in the paper).

Incomplete citations: none found. Relevant work not cited: Kohno et al., arXiv:2210.08304 [C-008], reports saturation of magnon transconductance near damping compensation and an abrupt fall at higher current that it relates to Joule heating; a reader would expect it in a discussion of what limits gate control.
