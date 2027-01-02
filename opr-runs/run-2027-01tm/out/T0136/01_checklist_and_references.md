# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards: all seven used. Techniques: magnetotransport (Hall, hysteresis, Streda), twisted-device fabrication and homogeneity, SdH analysis of SOC, Hartree-Fock orbital magnetization. Ad hoc items written for transport/switching, device comparison and magnetization calculations.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and all referred material present? | C-AVAILABILITY | all |
| P-2 | Are quantization values given with calibration and uncertainty? | C-UNCERTAINTY | QAH claims |
| P-3 | Is there a control isolating WSe2/SOC from twist angle, strain, disorder and stacking? | C-CONTROLS | Figs. 1-4, E3 |
| P-4 | Are symmetrization, offsets and scalings stated, and could they create or hide features? | C-PROCESSING | Figs. 1-3, E5, E8 |
| P-5 | Is the evidence proportionate to the causal and general claims? | C-EVIDENCE | abstract, p. 5 |
| P-6 | Do text, captions and figures agree? | C-CONSISTENCY | all |
| P-7 | How many devices, sweeps and repeats support each statement? | C-STATISTICS | switching claims |
| P-8 | Is nonvolatile switching shown with repeated cycles and return sweeps at the intermediate state (C-001: pulse series)? | ad hoc (benchmark [1], C-001) | Figs. 2e, 4c |
| P-9 | Does a Chern-insulator claim have quantized Ryx with small Rxx and a Streda slope? | ad hoc (benchmark [1], C-001) | Figs. 1, 4, E5, E7 |
| P-10 | Is the pristine comparison made at matched twist angle and low strain, given the sensitivity of the ν=3 switching (C-005)? | ad hoc (benchmark [2], C-005) | p. 5 |
| P-11 | Does the magnetization calculation compare with and without SOC, and at the experimental D? | ad hoc (unverified judgement) | Figs. S2, S3 |

## Part B: Reference triage
Record check by identifier lookup (scripts/verify_citations.py and Crossref).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [1] Polshyn 2020 | pristine tMBG ν=3 switching; no reversal at 1<ν<2; benchmark for onset and quantization | pp. 4-6 | matches | high |
| [2] Zhang 2023 | pristine switching at ν=3; no reversal at 1<ν<2 | p. 5 | matches | high |
| [15] Polshyn 2022 | pristine comparison; non-quantized ν=3.5 state | pp. 5-6 | matches | high |
| [12] Chen 2021 | pristine tMBG phase diagram | p. 2 | matches | high (bears on "no switching") |
| [13] He 2021 | pristine tMBG metallic magnetism | p. 2 | matches | medium |
| [33] Zhu 2020 | theory of doping-driven reversal | pp. 1, 5 | matches | medium |
| [51] Zhang 2025 | SOC tunable by rotational alignment | p. 5 | matches | medium |
| [46] Lau 2022 | twist disorder as reason for imperfect quantization | p. 4 | matches | low |
| [42] Island 2019, [44] Arora 2020 | SOC magnitude; WSe2 homogeneity | pp. 4, 8 | match | low |

Other references, background, low priority: [3]-[11], [14], [16]-[32], [34]-[50], [52]-[61]. Records of [3]-[11], [23], [26], [34], [36]-[49], [51], [52], [55]-[61] matched by identifier; [14], [16]-[22], [24], [25], [27]-[32], [35], [50], [53], [54] were matched by a Crossref bibliographic search (title, first author, venue, year). No retraction or expression of concern was seen on the records looked up.

Incomplete citations: [3] and [27] lack volume and page ("Nature Physics, 1"); cosmetic.

Relevant work not cited: Han et al., Science 384, 647 (2024), QAH in SOC-proximitized rhombohedral graphene (C-008), which bears on the novelty of SOC engineering of QAH states; Park et al., arXiv:2603.10914, Hartree-Fock study of tMBG with and without proximity SOC (C-009).
