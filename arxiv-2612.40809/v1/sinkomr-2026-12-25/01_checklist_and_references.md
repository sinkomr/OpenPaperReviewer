# Checklist and reference triage

## Part A: Checklist

Core cards (all seven used; image-duplication and blinding questions apply only weakly to muon spectra).

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do σ, σs, λ carry uncertainties and stated calibration? | C-UNCERTAINTY | Figs. 1-2 |
| P-3 | Is there a control or null comparison (normal state, silver)? | C-CONTROLS | Fig. 1 |
| P-4 | Are alternatives to a full gap tested by fit or measurement? | C-CONTROLS | Fig. 2 |
| P-5 | Are processing and fitting steps described and robust? | C-PROCESSING | Eq. (1), p. 2 |
| P-6 | Is the evidence proportionate to the tier-3 claims? | C-EVIDENCE | abstract |
| P-7 | Do conclusions match results? | C-EVIDENCE | p. 5 |
| P-8 | Are values consistent across text, figures, equations? | C-CONSISTENCY | whole paper |
| P-9 | How many samples; does scatter fit the error bars? | C-STATISTICS | Fig. 2 |
| P-10 | Is σs(T) fitted with competing gap models with free parameters and χ²? | ad hoc (TF-µSR) [C-001] | Fig. 2 |
| P-11 | Is orientation averaging of anisotropic λ in a polycrystal treated? | ad hoc (TF-µSR) [C-018] | p. 3, (S5) |
| P-12 | Is λ(0) reported and compared with earlier values? | ad hoc (TF-µSR) [C-001, C-019] | p. 3 |
| P-13 | Is the sample shown to be of good quality (phase, shielding, Tc)? | ad hoc (TF-µSR) [C-006] | p. 2 |
| P-14 | Do the model's terms obey the stated point-group symmetry? | ad hoc (symmetry analysis); benchmark: unverified judgement (group theory, checked numerically) | Eq. (3), (S2), (S4) |

Ad hoc items were written for TF-µSR gap spectroscopy (P-10 to P-13) and the symmetry analysis (P-14).

## Part B: Reference triage

Record checks by scripts/verify_citations.py on DOIs found for the references. No notices were reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [25] Adroja 2015 µSR | comparison; prior result | pp. 2, 5 | matches | high |
| [19] Yang 2021 Knight shift | main support for triplet and susceptibility comparison | pp. 2-5 | matches | high |
| [14] Zhi 2015 NMR | nodal evidence, Hebel-Slichter | pp. 2, 4, 5 | matches | medium |
| [15] Luo 2019 NMR | point nodes | pp. 2, 4, 5 | not checked (arXiv 1905.06055 opened) | medium |
| [16] Shao 2018 specific heat | line nodes | pp. 2, 5 | matches | medium |
| [17], [18] Pang TDO | line nodes | pp. 2, 5 | not checked (arXiv 1501.01880, 1508.04529 opened) | high |
| [20] Zhang phase-sensitive | odd parity | pp. 2, 3 | not checked (arXiv 2408.07342 opened; the entry gives only a year) | medium |
| [24] Adroja 2017 Cs µSR | comparison | p. 2 | matches | medium |
| [27] Kong 2015 | Hc1 | p. 2 | matches | low |
| [28] Balakirev 2015 | Hc2 | p. 2 | matches | medium |
| [31] Jiang 2015 DFT | ASOC 60 meV | pp. 3, 4 | matches | high |
| [35] Watson 2017 ARPES | ASOC bound; 1D bands | pp. 3, 4 | matches | medium |
| [36] Yin et al., unpublished | gap ~1 meV; independent nodeless results | pp. 4, 5 | not found (unpublished) | high |
| [38] Liang 2017 | superfluid-weight formula | p. 8 | not checked | low |
| [30] | the supplementary material itself | - | - | - |

Background, low priority: [1]-[4], [5], [6], [8] records match; [7], [9]-[13], [21]-[23], [26], [29], [32]-[34], [37] not checked.

Incomplete citations: [20] has no venue or identifier; [36] is unpublished and carries two results in the "Note added".

Relevant work not cited: an STM and point-contact study of K2Cr3As3 posted on arXiv one day earlier, reporting a V-shaped nodal gap (arXiv:2612.38345) [C-002]. It bears directly on the gap claim; its timing may explain its absence.
