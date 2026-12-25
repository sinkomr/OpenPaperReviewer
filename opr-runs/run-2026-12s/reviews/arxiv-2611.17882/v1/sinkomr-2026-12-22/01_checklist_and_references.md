# Checklist and reference triage

## Part A: Checklist

Core items (all cards in references/checklists/INDEX.md). Techniques used by the paper: low-temperature magnetotransport (R_xx, R_xy), finite-temperature scaling, differential-resistance (dc-bias) spectroscopy, BKT V-I analysis, a phenomenological tunneling model. Ad hoc items are written for the scaling, the insulator/bosonic identification, dc-bias measurements and the model.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and supplementary material available where the paper says? | C-AVAILABILITY 1 | p9, [47] |
| P-2 | Is the analysis (fits, scaling, model) described well enough to redo? | C-AVAILABILITY 2 | Figs. 2c, 4c |
| P-3 | Do Rc, Bc, zvB, Tc, T_BKT, T* carry uncertainties? | C-UNCERTAINTY 1 | p3-5 |
| P-4 | Are uncertainties carried into derived quantities and comparisons? | C-UNCERTAINTY 2 | p5-6 |
| P-5 | Are thermometry, filling and twist-angle calibrations described? | C-UNCERTAINTY 3 | all figures |
| P-6 | Is there a control in which the claimed effect should be absent (normal-state Hall, another filling)? | C-CONTROLS 1 | p5-7 |
| P-7 | Were analysis choices protected against expectation (fit windows fixed in advance)? | C-CONTROLS 2 | Fig. 2c |
| P-8 | Are ordinary alternatives tested by measurement (localization, interaction correction, heating, normal-state resistance)? | C-CONTROLS 3 | p5-8 |
| P-9 | Is symmetrization and other processing stated? | C-PROCESSING 1 | Fig. 2b |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING 2 | Figs. 1-3 |
| P-11 | Do results survive changes of processing choices (temperature window)? | C-PROCESSING 3 | Fig. 2c |
| P-12 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract |
| P-13 | Is each headline claim supported by independent kinds of measurement? | C-EVIDENCE 2 | abstract |
| P-14 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | p1, p9 |
| P-15 | Do values exceed established limits without comment? | C-EVIDENCE 4 | all |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | text vs figures |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Rc/RQ, Ic |
| P-18 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-20 | Is the number of devices per result stated? | C-STATISTICS 1 | p4, p6 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p5 |
| P-22 | Are selection choices (filling, field, window) disclosed? | C-STATISTICS 3 | p4-5 |
| P-23 | Does the scatter fit the measurement noise? | C-STATISTICS 4 | Figs. 2-4 |
| P-24 | Is the crossing point shown to be temperature independent over the scaling window, with zvB from more than one method or window? | ad hoc (Gantmakher & Dolgopolov, arXiv:1004.3761) | Fig. 2 |
| P-25 | Is low-temperature flattening checked against electron overheating? | ad hoc (Gantmakher & Dolgopolov, arXiv:1004.3761) | Figs. 2a, 3e |
| P-26 | Is a logarithmic R(T) tested against the Coulomb-interaction correction, which a perpendicular field does not remove? | ad hoc (Beenakker & van Houten review, arXiv:cond-mat/0412664) | p5 |
| P-27 | Is bosonic character shown by a probe of pairing above the transition, not by the critical resistance alone? | ad hoc (Sacépé et al., arXiv:2007.15870, on non-universal critical resistance) | p4-7 |
| P-28 | Is a cited percolation exponent compared with the classical alternative on the same data? | ad hoc (Steiner et al., arXiv:0710.1822) | p5 |

No core card was dropped. None of the card items on human or animal design applies.

## Part B: Reference triage

Reference identifiers were not printed; DOIs were supplied by the reviewer and checked with verify_citations.py (19 matches, 1 lookup rate-limited). Two 2026 references ([27], [43]) were not checked: the identifiers tried were guesses of the reviewer's and do not exist, which says nothing about the references. No correction or retraction notice was reported for the records that matched.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [67] Efetov & Tschersich 2003 | basis for ln T, zero-bias anomaly, weak insulator, incoherent channel | p5, p6, p8 | matches | high |
| [64] Mahapatra et al. 2025 | prior SIT in twisted trilayer graphene; novelty comparison | p5 | opened on arXiv | high |
| [40] Sacépé et al. 2020 | Rc need not be universal | p5 | matches | medium |
| [68] Steiner et al. 2008 | quantum-percolation exponent | p5-6 | matches | high |
| [72] Feigel'man & Larkin 1998 | Andreev-renormalized charging energy | p8 | matches | medium |
| [71] Feigel'man et al. 2000 | same | p8 | matches | medium |
| [66] Lee & Ramakrishnan 1985 | field suppression of weak localization | p5 | matches (not opened) | medium |
| [34], [62] Fisher et al. | dirty-boson transition, Rc near RQ | p2, p4 | matches (not opened) | medium |
| [63] Cao et al. 2021 | prior moiré SIT | p5 | matches | medium |
| [30], [54], [55] | symmetry breaking / density wave | p4 | matches | medium |
| [69] Lee, Wang, Kivelson 1993 | quantum percolation | p6 | matches (not opened) | medium |
| [36] Kim & Lee 1996 | likeness to granular superconductor | p7 | matches | low |

Background, low priority (record matches where checked; others not checked): [1]-[29], [31]-[33], [35], [37]-[39], [41]-[61] not listed above, [65], [70].

Incomplete citations: [47] carries the placeholder "[URL will be inserted by publisher]"; the text's "Supplemental Material [47]" therefore resolves to nothing.

Relevant work not cited: none named as required. [64] is cited, but its own results (temperature-dependent crossing points at one filling, critical resistance far below RQ, in-plane behaviour differing from out-of-plane) are not set against the paper's.
