# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code available or the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do the headline quantities carry uncertainties, propagated including EF, kF and a? | C-UNCERTAINTY | Figs. 3-6 |
| P-3 | Are time origin, S0, imaging and field calibrations described? | C-UNCERTAINTY | App. A, B |
| P-4 | Are controls shown (bare-Cs reference, coherence without bath, concentration)? | C-CONTROLS | App. A, B; Sec. I A |
| P-5 | Are ordinary alternatives for deviations and agreements tested by measurement? | C-CONTROLS | Secs. I, II |
| P-6 | Are fit, interpolation, padding and smoothing steps described and robust? | C-PROCESSING | Figs. 3, 5 |
| P-7 | Do conclusions match the results in scope and strength? | C-EVIDENCE | abstract, Summary |
| P-8 | Is each headline claim supported by more than one line of evidence? | C-EVIDENCE | Figs. 3-6 |
| P-9 | Are values consistent between text, captions, figures and footnotes, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do figures show what the text says they show? | C-CONSISTENCY | Figs. 3-6 |
| P-11 | Is the number of shots and repetitions per point stated, and does scatter fit the error bars? | C-STATISTICS | Figs. 3, 5 |
| P-12 | Are fit windows and data cuts disclosed and their effect shown? | C-STATISTICS | Fig. 5 |
| P-13 | Are Ramsey and injection spectra compared at matched interaction, resolution and normalisation? | ad hoc (interferometry vs spectroscopy; benchmark Cetina et al., arXiv:1604.07423) | Fig. 3b |
| P-14 | Is impurity concentration varied or bounded in its effect? | ad hoc (impurity interferometry; benchmark Cetina et al., arXiv:1604.07423) | Sec. I A |
| P-15 | Are theory and data compared quantitatively (residuals), with theory passed through the same analysis? | ad hoc (FDA comparison; benchmark Cetina et al., arXiv:1604.07423) | Figs. 3, 5, 6 |
| P-16 | Is the echo dephasing rate robust to fit window and compared with theory for the same sequence? | ad hoc (spin-echo decoherence; benchmark Cetina et al., arXiv:1505.00738) | Fig. 5 |

No core card was dropped. Techniques: Raman Ramsey and spin-echo impurity interferometry, injection spectroscopy (companion data), Fourier analysis, functional determinant (FDA) modelling.

## Part B: Reference triage

Records checked with `verify_citations.py` (arXiv and Crossref) on 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Cetina 2016 | comparison (deviations, concentration, recoil time) | Sec. I A, II | matches | none found | high |
| [15] Knap 2012 | theory basis (Eq. 1, spin-echo exponent 3 alpha) | Secs. I B, II | matches | none found | high |
| [29] Rautenberg 2026 (paper I) | basis of method, uncertainties | Sec. I, App. A | matches | none found | high |
| [31] Krom 2026 (paper II) | source of injection data and FDA agreement | Figs. 2, 3b | matches | none found | high |
| [36] Parish and Levinsen 2016 | basis of Eq. (3) | Sec. II | matches | none found | high |
| [8] Cetina 2015 | comparison (Fermi-liquid breakdown) | Sec. II | matches | none found | medium |
| [37] Drescher 2021 | comparison curve in Fig. 4 | Sec. II | matches | none found | medium |
| [43] Chen 2025, [44] Rodriguez 2026 | theory for finite mass | Sec. II, App. C | [43] not checked (no identifier in the paper); [44] matches | none found | medium |
| [32] Schmidt 2018 | thermal exponential decay, FDA | Sec. II | matches | none found | medium |
| [35] Baroni 2024 | mediated interactions | Sec. I A | matches | none found | medium |
| [46] Rautenberg 2026 | outlook | Sec. II | matches | none found | low |

Background, low priority: [1], [3], [5]-[7], [10]-[12], [14], [17]-[24], [26]-[28], [33], [38]-[40], [47] match their records, with no notice found. [25] the record's first author is "Jørgensen", as printed in the paper (a diacritic mismatch in the plain-text check only). [2], [4], [13], [16], [30], [34], [41], [42], [45] were not checked or are notes.

Incomplete or placeholder citations: none. Relevant uncited work: none named.
