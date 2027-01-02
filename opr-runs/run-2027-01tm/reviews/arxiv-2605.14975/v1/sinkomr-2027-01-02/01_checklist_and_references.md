# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: current-induced polar/longitudinal MOKE (items written); two-carrier magnetotransport (items written); thin-film growth; ellipsometry; tight-binding/Kubo model and optics (items written); log-log scaling analysis (covered by core cards).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY 1 | all |
| P-2 | Is the analysis described well enough to repeat, or code given? | C-AVAILABILITY 2 | fits, model |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | exponents, α |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–7 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3, 6 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | MOKE |
| P-8 | Blinding or analysis fixed in advance? | C-CONTROLS 2 | all |
| P-9 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | origin of signal, Dirac attribution |
| P-10 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | E claims |
| P-11 | More than one independent line of evidence? | C-EVIDENCE 2 | headline claims |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, summary |
| P-13 | Values beyond established limits addressed? | C-EVIDENCE 4 | ρ, signal size |
| P-14 | Every processing step described? | C-PROCESSING 1 | j, ρxx, fits |
| P-15 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 3, 4 |
| P-16 | Results robust to processing choices? | C-PROCESSING 3 | exponent fits |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | 4 films, 8 devices |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | exponents |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-20 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 4 |
| P-21 | Is each uncertainty stated and defined? | C-UNCERTAINTY 1 | exponents, points |
| P-22 | Are uncertainties propagated (ρTa, α, ls)? | C-UNCERTAINTY 2 | derived values |
| P-23 | Is the optical calibration described? | C-UNCERTAINTY 3 | θK, ηK |
| P-24 | Is MOKE thickness dependence used to test surface accumulation and fix the diffusion length? | ad hoc, benchmark C-001 | MOKE origin, ls |
| P-25 | Are electro-optic contributions separated, e.g. by s and p polarization with data shown? | ad hoc, benchmark C-008 | MOKE origin |
| P-26 | Is the assumed spin relaxation mechanism allowed by crystal symmetry? | ad hoc, benchmark C-009 | Eq. (6), ls |
| P-27 | Are raw Hall/magnetoresistance curves and two-carrier fits shown? | ad hoc, unverified judgement | nc, µc |
| P-28 | Are film structure and composition measured and shown? | ad hoc, unverified judgement | samples |

No core item was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOI lookup). "not checked" = background with no identifier given in the paper.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] Marui 2023 | model basis (Eq. 1), Pt/V benchmark, comparison | pp. 1–8 | matches | none | high |
| [35] Das Sarma 2015 | source of α = −1/3 | p. 4 | matches | none | high |
| [21] Chi 2022 | basis of Eqs. (2)–(3) | p. 4 | matches | none | high |
| [23] Chi 2020 | Dirac carriers in Bi-rich alloys, transport trends | pp. 2, 4 | matches | correction (10.1126/sciadv.aeg3111) | high |
| [33] Hirose 2021 | source of ls = 18 nm | pp. 3, 7 | matches | none | high |
| [32] Sahin 2015 | band structure, σs(x), surface-state window | p. 3–4, 7 | matches | none | medium |
| [1] Kato 2004 | InGaAs benchmark point | pp. 1, 4 | matches | none | medium |
| [47] Mahfouzi 2025 | electro-optic argument | p. 5–6 | matches (DOI 10.1103/rgh2-2nfz) | none | high |
| [27] Kim 2016 | ρTa = 200 µΩ cm | pp. 2, 6 | matches | none | medium |
| [16] Teo 2008 | Bi1-xSbx band topology | p. 1 | matches | none | medium |
| [38] Burkov 2011, [41] Peng 2025, [34] Das Sarma 2013, [3] Stamm 2017 | one-of-several support | pp. 1, 4, 5 | matches | none | low |

Background, low priority, not checked: [2], [4], [6]–[15], [17]–[20], [22], [24]–[26] ([26] checked: matches), [28]–[31], [36], [37], [39], [40], [42]–[46] ([46] checked: matches), [48], [49].

Incomplete citations: none found. [24] is an arXiv preprint. The appendix says ls was "determined previously using transport measurements[33]" (see claim D-03).

Uncited work a reader would expect: Žutić, Fabian, Das Sarma, Rev. Mod. Phys. 76, 323 (2004) [C-009], for the symmetry condition of Dyakonov-Perel relaxation.
