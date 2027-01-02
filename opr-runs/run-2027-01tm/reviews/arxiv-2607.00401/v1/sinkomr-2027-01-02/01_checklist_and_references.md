# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (a) longitudinal/Hall transport and Seebeck/Nernst measurement; (b) decomposition of the anomalous transverse thermoelectric conductivity; (c) AHC scaling analysis (TYJ); (d) DFT/Mott calculation. Ad hoc items were written for (a)–(d).

Core-card items dropped: C-CONTROLS 2 (blinding/randomization, not applicable to transport on named crystals).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY 1–2 | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY 1–2 | α, angles, 82.4 % |
| P-3 | Are thermometry and contact geometry calibrated or described? | C-UNCERTAINTY 3 | S_xx, S_yx |
| P-4 | Is there a reference comparison showing the apparatus reproduces known values? | C-CONTROLS 1 | x = 0 |
| P-5 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS 3 | intrinsic origin, mechanism |
| P-6 | Are processing steps (antisymmetrization, zero-field extrapolation, fits) described? | C-PROCESSING 1–3 | S_yx^A, ρ_yx^A, TYJ, ln T |
| P-7 | Is evidence in proportion, and are conclusions no stronger than results? | C-EVIDENCE 1–3 | abstract, conclusion |
| P-8 | Do any values lie far outside published ones without comment? | C-EVIDENCE 4 | α, angles |
| P-9 | Do text, captions, figures, SI and conclusions agree? | C-CONSISTENCY 1–3 | whole paper |
| P-10 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1–4, SI |
| P-11 | How many crystals per composition; is sample-to-sample spread known? | C-STATISTICS 1 | all |
| P-12 | Are analysis choices (temperature window, samples omitted) disclosed? | C-STATISTICS 3 | T window, x = 0.20 in TYJ |
| P-13 | Is α computed with a consistent sign convention from all four coefficients, as α = S_xx σ_yx + S_yx σ_xx, with the terms shown? | ad hoc; benchmark Wang et al., PRB 64, 224519 (2001), and Ding et al., PRX 9, 041061 (2019) | Eqs. 1–3, Fig. 2 |
| P-14 | Is the sample-to-sample spread of α in nominally identical Co3Sn2S2 crystals smaller than the composition effect claimed? | ad hoc; benchmark Ding et al. (2019) | 82.4 %, optimum |
| P-15 | Is "optimization" judged on the quantity a Nernst device uses (S_yx, power factor, zT), not on α alone? | ad hoc; unverified judgement (follows from E_y = S_yx ∇_x T in open circuit) | H8 |
| P-16 | Is a logarithmic law tested over enough range, against alternatives, to diagnose mechanism? | ad hoc; benchmark Minami et al., PRB 102, 205128 (2020) | Fig. 3b,c |
| P-17 | Are calculations compared at a chemical potential fixed independently of the data compared? | ad hoc; benchmark Liu et al., J. Phys.: Condens. Matter 35, 375501 (2023), which estimates the shift from measured carrier densities | Fig. 3c–f |

## Part B: Reference triage

Record check: all 42 references were looked up (Crossref/arXiv identifiers, `verify_citations.py`). Authors and year agree for all; Ref. [37] (arXiv:2409.09709) is listed with a year mismatch only because no year is printed in the paper. The first automatic match for Ref. [36] was a different paper by the same group; the cited volume and page (PRB 64, 224519) are correct. Refs. [22] and [23] are the same work listed twice. Ref. [42] carries a published correction (doi:10.1002/adma.202312411); it is used only for one bar of Fig. 5.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Ding 2019 | source of x = 0 benchmark curve; claim about disorder; component of "3–4" | pp. 1, 2, 5 | matches | none | high |
| [5] Guin 2019 | source of number (3–4) | p. 1 | matches | none | high |
| [9] Yang 2020 | source of number (3–4) | p. 1 | matches | none | high |
| [31] Liu 2023 | comparison on Fe-doped crystals | p. 4 | matches | none | high |
| [17] Minami 2020 | theoretical basis of intrinsic argument | pp. 2, 6 | matches | none | high |
| [25] Shen 2020 | crystal growth; TYJ precedent | pp. 2, 3, 5, 11 | matches | none | high |
| [36] Wang 2001 | Sondheimer cancellation | p. 7 | matches | none | medium |
| [37] Zhang 2024 | effective Weyl model; sign of AHC | p. 8 | year not printed | none | high |
| [10] Sakai 2018 | Fig. 5 values | p. 9 | matches | none | high (one bar of a headline figure) |
| [12] Asaba 2021 | Fig. 5 values | p. 9 | matches | none | medium |
| [13] Sakai 2020 | Fig. 5 values | p. 9 | matches | none | low |
| [16] He 2021 | Fig. 5 values (MnBi) | p. 9 | matches | none | medium |
| [40] Xu 2019 | Fig. 5 values (Fe3GeTe2 "cancel") | p. 9 | matches | none | high |
| [15] Pan 2021 | Fig. 5 values, literature list | pp. 1, 9 | matches | none | low |

Background, low priority, records matching: [1–4], [6, 7], [11], [14], [18–24], [26–30], [32–35], [38, 39], [41], [42].

Incomplete or placeholder citations: none in the text. Problems: [22] = [23]; [22] is cited with [4] for "Theoretical calculations and ARPES measurements", but the listed work is an STM study (the published version replaces it with an ARPES paper).

Relevant work not cited: none named.
