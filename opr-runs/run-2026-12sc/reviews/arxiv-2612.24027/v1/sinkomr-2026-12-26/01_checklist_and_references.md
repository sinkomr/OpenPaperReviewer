# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: resistive Hc2 determination, magnetometry, heat capacity, soft point-contact spectroscopy, DFT. Ad hoc items written for Hc2, magnetometry and point contacts (heat capacity is covered by the core items; DFT by P-9).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Hc2 fits, ℓ, Hc1 |
| P-3 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Hc2, gap, DOS, Hc1 |
| P-4 | Is calibration described? | C-UNCERTAINTY | magnetometry, heat capacity |
| P-5 | Is there a control or comparison where the effect is absent? | C-CONTROLS | transition, PCS above Tc |
| P-6 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | orbital limit, multiband |
| P-7 | Is every processing step described and raw data shown? | C-PROCESSING | Cp background, PCS normalization |
| P-8 | Do features survive reasonable processing choices? | C-PROCESSING | Hc2 criterion, model |
| P-9 | Do conclusions match results, at the same strength? | C-EVIDENCE | abstract, conclusion |
| P-10 | Does more than one kind of measurement support each headline? | C-EVIDENCE | Tc, gap, Hc2 |
| P-11 | Does any value exceed an established limit, and is this accounted for? | C-EVIDENCE | Pauli limit, shielding |
| P-12 | Same values everywhere; recomputable; figures match text? | C-CONSISTENCY | whole paper |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2b/2c (same points, different fits, as stated) |
| P-14 | Is the number of samples and contacts stated? | C-STATISTICS | whole paper |
| P-15 | Is the scatter in keeping with the measurement? | C-STATISTICS | Figs. 1–3 |
| P-16 | Are Hc2(0) extrapolations shown for more than one model and criterion, with the range of measured reduced temperature stated? | ad hoc; benchmark Gurevich 2003 (arXiv:cond-mat/0212129), Werthamer et al. 1966 (doi:10.1103/PhysRev.147.295) | Fig. 2b,c |
| P-17 | Is the Pauli comparison made with the measured gap as well as with 1.86 Tc? | ad hoc; unverified judgement | pp. 4, 7 |
| P-18 | Is the demagnetization correction stated and independent of the shielding fraction claimed? | ad hoc; benchmark Prozorov and Kogan 2018 (arXiv:1712.06037) | Fig. 1c, 2e |
| P-19 | Is the point-contact regime (contact size against mean free path) addressed? | ad hoc; benchmark Daghero and Gonnelli 2010 (arXiv:0912.4858) | Fig. 3c,d |

Core items dropped: blinding and randomization (not applicable to this kind of measurement); significance-threshold items (no tests).

## Part B: reference triage

Record checks were run with `scripts/verify_citations.py` on DOIs; no record carried a notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 | source of Mo6Se8 numbers, λso values, DOS–Tc link, mfp scaling | pp. 1, 6–8 | matches | high (full text not reachable) |
| 10 | NaMo6Se8 comparison values; "a few percent" small gap | pp. 1, 3, 5, 7, 8 | matches | high |
| 11 | synthesis, δ, earlier Tc, ZFC, Hc2 | pp. 1–5 | matches | high |
| 32 | theoretical basis of the two-band fit | pp. 4, 8 | matches | high |
| 44 | basis of WHH and spin-orbit formulae | pp. 7, 8 | matches | medium |
| 43 | source of experimental bare DOS | p. 7 | matches | medium |
| 36 | two-gap behaviour and ∆(T) deviations in Chevrels | pp. 5, 6 | matches | medium |
| 41 | DOS–Tc link | p. 6 | matches | medium |
| 30 | one of five supports for upward curvature | p. 4 | mismatch: authors (paper: L. R. de Faria et al.; record: K. Yadav, M. Lamba, S. Patnaik) | low |

Other references (1, 2, 4, 7, 8, 12, 13, 19–29, 31, 33–35, 37–40, 42, 45–47): background or single method citations, low priority; records match where looked up (first-author name order differs for 28 only). Ref 9: no DOI given; the record found by title search (doi:10.1016/0375-9601(76)90604-6) matches, including the repeated word in the title. Refs 5, 6, 14–18: not checked (book, older or software references; background).

Incomplete or placeholder citations: none found. Relevant uncited work: none named.
