# Checklist and reference triage

## Part A: Checklist

Techniques: sputter growth with XRD/XRR/RBS; broadband CPW-FMR damping and spin-mixing-conductance extraction (ad hoc); spin-pumping voltage/ISHE (ad hoc); spacer-layer test (ad hoc, with FMR).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis available or reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, propagated, with stated origin? | C-UNCERTAINTY | Figs. 2–5 |
| P-3 | Is each instrument/constant calibration (γ, MS, rf field, modulation) stated? | C-UNCERTAINTY | methods |
| P-4 | Is there a control in which the effect is absent? | C-CONTROLS | Py, Pt/Py, Al spacer |
| P-5 | Is each ordinary alternative to the headline interpretation tested? | C-CONTROLS | pp. 6–9 |
| P-6 | Were analysis choices and exclusions disclosed? | C-STATISTICS | fits |
| P-7 | Is the number of independent samples stated, and does scatter fit the error bars? | C-STATISTICS | Figs. 2d, 3 |
| P-8 | Is the evidence proportionate to the tier-3 claims? | C-EVIDENCE | abstract |
| P-9 | Do independent methods agree on each headline? | C-EVIDENCE | Eqs. 4, 5, ISHE |
| P-10 | Do values beyond established ranges get accounted for? | C-EVIDENCE | g↑↓eff |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Do values agree between text, figures and captions, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-13 | Are processing steps from raw signal to fit described? | C-PROCESSING | FMR, ISHE |
| P-14 | Are two-magnon scattering, spin memory loss and proximity/exchange contributions separated from spin pumping in the 1/t analysis? | ad hoc; Zhu, Ralph, Buhrman, arXiv:1905.01577 | p. 7 |
| P-15 | Is g↑↓eff compared with like quantities (same definition, same FM)? | ad hoc; Zhu et al. arXiv:1905.01577; Tao et al., doi:10.1126/sciadv.aat1670 | Fig. 3c |
| P-16 | Is the ISHE voltage separated from rectification by controls, angle or geometry dependence? | ad hoc; Mosendz et al., arXiv:1009.5089 | Fig. 5 |
| P-17 | Is the spin current (cone angle, damping, ellipticity) accounted for when comparing ISHE signals? | ad hoc; Mosendz et al., arXiv:1009.5089 | pp. 8–9 |
| P-18 | Is the interface (roughness, termination, intermixing) characterized where the interpretation depends on it? | ad hoc; Kang et al., arXiv:1906.02167; Khadka et al., arXiv:2007.05802 | p. 3 |

Dropped: none (blinding/randomization in C-CONTROLS item 2 not applicable to thin-film measurement).

## Part B: Reference triage

Records checked with `verify_citations.py` (refs with identifiers all matched; one, ref. 24, carries a publisher correction of 2022, not read).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 4 Khadka 2020 (FeSn/Py exchange bias) | background on FeSn/Py interface | p. 1 | matches | high (bears on alternative explanation) |
| 16 Gupta 2025 (same group, STFMR) | growth, MS, AFM nature, Dirac/Berry claims | pp. 2–9 | matches | high |
| 19 Lin 2020 (ARPES FeSn) | flat bands, Dirac | pp. 2, 7 | matches | medium |
| 24 Do 2022 (INS FeSn) | flat bands | p. 2 | matches | high |
| 25 Hong 2020 (Mn3Ge) | comparison value | pp. 2, 7 | matches | high |
| 26 Ding 2021 (α-Sn) | spacer precedent | pp. 2, 7 | matches | high |
| 34 Panda 2025 (RhSi) | comparison value, Meff analogy | pp. 5, 7 | matches | high |
| 39 Tao 2018 (Pt, Pd) | Pt/Py comparison value | p. 7 | matches | high |
| 41 Nakayama 2012 | Pt/Py comparison value | p. 7 | matches | high |
| 42 Yanez 2021 (Cd3As2) | comparison value | p. 7 | matches | high |
| 20 Kang 2020 | flat bands, terminations | p. 2 | matches | medium |

Background, low priority: refs 1–3, 5–15, 17, 18, 21–23, 27–33, 35–38, 40, 43. Those looked up (1, 3, 17, 18, 23, 40) matched; the others were not checked.

Incomplete citations in the text: none. "In our previous work" (MS by SQUID) points to ref 16 by context.

Relevant work not cited: Zhu, Ralph and Buhrman, arXiv:1905.01577 (PRL 123, 057203), on two-magnon scattering and spin memory loss inflating apparent spin-mixing conductance from 1/t fits; Mosendz et al., arXiv:1009.5089, on the spin-pumping voltage analysis.
