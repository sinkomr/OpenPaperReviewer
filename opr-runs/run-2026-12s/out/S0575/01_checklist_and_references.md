# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). Core cards all apply; dropped within them: protection against expectation by randomisation or blinding (C-CONTROLS 2, kept only as "fixed analysis choices"), and sample-size justification in the clinical sense.

Techniques: (i) multimode dielectric-resonator cavity perturbation and surface-impedance extraction; (ii) power-law analysis of λ(T) and Rs(T) for gap structure; (iii) dc resistivity tensor input. Ad hoc items written for (i) and (ii); (iii) is covered inside (i).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | Sec. VI |
| P-2 | Do the headline numbers carry uncertainties and are they propagated? | C-UNCERTAINTY | Table I, Figs. 2, 3 |
| P-3 | Is the calibration (G, X0, background) described and its error carried into λ, R0? | C-UNCERTAINTY | App. A2, B |
| P-4 | Is there a control in which the claimed effect should be absent (empty resonator, reference sample)? | C-CONTROLS | Fig. 7d, Figs. 3, 5 |
| P-5 | Are ordinary alternatives for the residual loss tested by measurement? | C-CONTROLS | Sec. II B, III |
| P-6 | Are processing steps and fit ranges stated, and results robust to them? | C-PROCESSING | Eqs. 1, 2, A1 |
| P-7 | Is raw data shown for headline results? | C-PROCESSING | Fig. 1, Fig. 7 |
| P-8 | Do headline claims have independent support? | C-EVIDENCE | all |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE | Title, Abstract, Sec. IV |
| P-10 | Does any value pass an established limit? | C-EVIDENCE | Figs. 3, 6b |
| P-11 | Do text, Table I and figures agree? | C-CONSISTENCY | Table I, Fig. 2 |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 4, Table II |
| P-13 | Are sample and mode counts and exclusion rules stated? | C-STATISTICS | Intro, Fig. 2 |
| P-14 | Are "systematic" / "isotropic" judged quantitatively? | C-STATISTICS | Figs. 2, 3 |
| P-15 | Are G, X0 and wi identifiable for each mode (degeneracy of the basis functions ρi(T))? | ad hoc; benchmark C-001 (prior work fits normal state 2-20 K) | Eq. A1, Table II |
| P-16 | Is the composite (axis-mixed) power law compared with a composite model of each gap structure, not with pure-axis exponents? | ad hoc; benchmark C-004 (axis-resolved predictions) | Sec. III |
| P-17 | Is the universal residual-loss benchmark computed with the correct prefactor and geometry? | ad hoc; benchmark C-002 | p. 4, Fig. 6b |
| P-18 | Is surface loss separated from bulk, damage or oxide loss (surface treatment, size or area variation)? | ad hoc; unverified judgement | Title, Sec. III |

## Part B: Reference triage

Record check by `scripts/verify_citations.py` (DOI or arXiv lookup) on 18 entries: all the paper's entries looked up matched except as noted. No correction or retraction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [31] Carlton-Jones 2025 | method basis; source of CVT data and 31 modes | Intro, App. | matches | high |
| [48] Hirschfeld 1993 | universal residual-loss formula | Sec. II B | matches | high |
| [54] Wu 2021 | theoretical basis of the Weyl reading | Sec. III | matches | high |
| [14] Ishihara 2023 | comparison values; B3u+Au | Intro, Table I, III | matches (article number 2966 omitted) | high |
| [13] Bae 2021 | method; comparison values | Table I, App. B | matches | medium |
| [11] Gu 2025 | alternative surface state | Intro, III | matches | medium |
| [26] Christiansen 2025 | surface states, extra nodes | III | matches (checked via Crossref, doi:10.1103/fdph-mt5v) | medium |
| [51] Chia 2003 | multidomain analogy | III | matches | medium |
| [55] Eo 2022 | CVT resistivity input | App. A2 | matches (Crossref) | medium |
| [23] Iguchi 2023, [24] Kamat 2026 | support for B3u+Au | Intro | match | medium |
| [29] Eaton, [30] Broyles | quasi-2D Fermi surface | Intro | [29] **mismatch**: volume printed 7, record is 15 (Nat. Commun. 15, 223); [30] matches | low |
| [1] Ran, [12] Metz, [22] Wang, [47] Klemm | background, predictions | Intro, III | match | low |

Background, record not checked (no identifier printed): [2-10], [15-21], [25], [27, 28], [32-46], [49, 50], [52, 53], [56].

Incomplete or placeholder citations: none found. Intro statement that "some measurements ... conclude nodes along the c-axis" carries no citation. Uncited work: C-002 (Durst and Lee) is brought in by this review for the universal conductivity; no claim is made that the authors should have cited it.
