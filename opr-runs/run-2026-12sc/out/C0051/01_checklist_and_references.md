# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dielectric-loaded resonator surface-impedance measurement (end-wall perturbation, TE011/TE021); extraction of vortex parameters with a Coffey–Clem relaxational model; scaling from η to quasiparticle quantities; frequency extrapolation. Ad hoc items were written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each derived quantity carry an uncertainty that says how it was obtained? | C-UNCERTAINTY | Figs. 5–10 |
| P-3 | Are model-assumption uncertainties (λ0, Tc, Bc2) carried into derived quantities? | C-UNCERTAINTY | Sec. III C, V |
| P-4 | Is there a reference measurement in which the claimed property should be absent or different (unprocessed tape, APC-free sample, independent frequency)? | C-CONTROLS | Secs. IV–VI |
| P-5 | Are processing steps (branch averaging, EPR subtraction, curve selection) described and shown not to carry the result? | C-PROCESSING | Sec. III, Appendix |
| P-6 | Does the evidence match the scope of each conclusion? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do values, units, equations and labels agree across text and figures, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Is the number of independent samples stated, and is the spread between them given as a number? | C-STATISTICS | Sec. IV |
| P-9 | With three unknowns and three observables, is the model tested by any redundant data? | ad hoc; benchmark C-001 | Sec. III B, Appendix |
| P-10 | Is the effect of neglecting or including flux creep on η and kp treated consistently when comparing with literature values? | ad hoc; benchmark C-001 | Figs. 7, 9 |
| P-11 | Are literature values compared at comparable frequency, field, temperature and analysis model? | ad hoc; benchmark C-006 | Figs. 7–10 |
| P-12 | Is a frequency extrapolation validated at any frequency not used to fit it? | ad hoc; benchmark C-008 | Sec. VI |

Dropped from the core cards: protection against expectation (blinding, randomization), which does not apply to this measurement.

## Part B: Reference triage

Record check: DOIs found by Crossref bibliographic search or constructed from the citation, then compared with `verify_citations.py` (authors, year, title).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] Wu 1995 | source of the glassy crossover; limit of the model | V, VI | matches | none found | high |
| [21] Powell 1998 | comparison data (η, kp, Up) | V | matches | none found | high |
| [26] Tsuchiya 2001 | comparison data (crystal η, kp) | V | matches | none found | high |
| [27] Pompeo 2019 | comparison data (previous-generation CC) | V | matches | none found | high |
| [62] Nicholls 2025 | source of n | V.A | matches | none found | high |
| [61] Badoux 2016 | source of n | V.A | matches | none found | medium |
| [59] Grissonnanche 2014 | source of Bc2(0) | V.A | matches | none found | medium |
| [70] Altangerel 2025 | mean-free-path benchmark | V.A | matches | none found | medium |
| [71] Zhang 2001 | mean-free-path benchmark | V.A | matches | none found | medium |
| [68], [69] Bonn 1992, 1993 | τ benchmark | V.A | matches | none found | medium |
| [33] Ghigo 2026 | comparison data (χ, Up) | V.C, VI | matches (DOI 10.1016/j.supcon.2026.100265) | none found | medium |
| [48] Torokhtii 2020 | source of the Q, fr, G uncertainties | III C | matches | none found | high |
| [24] Pambianchi 1993 | comparison data | V | matches | none found | medium |
| [29], [36], [37] | model basis | II | matches | none found | medium |
| [30]–[32] | λ0 = 150 nm | III B | [31], [32] match; [30] is a book, not checked | none found | medium |

Other references are background, low priority. Records that matched with a notice: [3] carries a published correction (doi:10.1140/epjs/s11734-026-02231-z); it is cited for background only. [2] differs only in how the collaboration author is written. The lookups for [45] and [75] failed (rate limit). Books and theses without identifiers ([28], [30], [40], [46], [79]–[83]), [39] (web page), [49], [60] (notes) and [77] were not checked.

Incomplete or placeholder citations: none found. [49] and [60] are footnotes numbered as references.

Uncited work: none named.
