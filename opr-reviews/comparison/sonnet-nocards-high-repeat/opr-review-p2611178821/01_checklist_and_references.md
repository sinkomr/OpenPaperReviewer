# Phase 1: Checklist and reference triage

No technique cards installed (ablation). Only the 7 core cards were used. Techniques used in the paper, all without a card: low-temperature (60 mK) four-terminal magnetotransport on a dual-gated moiré device; BKT analysis of V-I curves; magnetic-field-tuned superconductor-insulator-transition (SIT) crossing-point and finite-temperature scaling; differential-resistance (dc-bias) spectroscopy; Hall measurement; a Bose-Hubbard/Andreev-dissipation model with simulation. Intake: standard review, no user concerns, so there are no `user` items.

## Part A: Checklist

Core-card items (cards in `references/checklists/core/`: availability.md, uncertainty.md, controls.md, processing.md, evidence.md, consistency.md, statistics.md). No card item was dropped except where stated.

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Data for the main results available, with a stated place? | C-AVAILABILITY 1 | Data Availability statement |
| P-2 | Analysis code or enough detail to redo FTS, BKT, simulation? | C-AVAILABILITY 2 | Figs. 2c, 4c; SM |
| P-3 | Does each headline quantity (Rc, Bc, zνB, Tc, T*, T_BKT, 6.8 kOhm) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Abstract; Secs. II.A-B |
| P-4 | Are uncertainties carried into derived quantities (Rc/RQ, scaling collapse)? | C-UNCERTAINTY 2 | Sec. II.B |
| P-5 | Calibration of thermometry, current, filtering and electron temperature described? | C-UNCERTAINTY 3 | Methods (absent from main text) |
| P-6 | Is there a control in which the effect should be absent (e.g., a non-superconducting filling, another device)? | C-CONTROLS 1 | Secs. II.A-C |
| P-7 | Protection against expectation (blind or pre-fixed analysis, choice of crossing point and scaling window)? | C-CONTROLS 2 | Fig. 2c |
| P-8 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | Secs. II.B-D |
| P-9 | Every processing step described (symmetrization of Rxy, FTS fitting, smoothing, normalization by Rc)? | C-PROCESSING 1 | Figs. 2b inset, 2c, 3e |
| P-10 | Unprocessed data shown or available for key results? | C-PROCESSING 2 | Figs. 2, 3 |
| P-11 | Do the features survive different processing choices (scaling window, Bc, Rc)? | C-PROCESSING 3 | Fig. 2c |
| P-12 | For each tier-3 claim, is the evidence stronger than for routine claims? | C-EVIDENCE 1 | H1, H2, H3, H8 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-14 | Does each conclusion match a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Any value beyond an established limit or far beyond other reports (e.g., "nearly quantized RQ")? | C-EVIDENCE 4 | Sec. II.A, II.C |
| P-16 | Same quantity, same value everywhere (Bc, Tc, T*, 6.8 kOhm, units)? | C-CONSISTENCY 1 | Text, captions, figures |
| P-17 | Can derived numbers be recomputed (0.62 RQ, 6.8 kOhm/RQ)? | C-CONSISTENCY 2 | Secs. II.A-B |
| P-18 | Do figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Are panels presented as separate measurements actually different data? | C-CONSISTENCY 4 | Figs. 2a/2b, 3c-3e, 4b |
| P-20 | Number of independent samples and the unit of replication? | C-STATISTICS 1 | One main device; SM second device |
| P-21 | Effect sizes with uncertainties, not threshold passing? | C-STATISTICS 2 | zνB, Rc |
| P-22 | Analysis choices disclosed (which curves are shown, scaling window, crossing choice)? | C-STATISTICS 3 | Figs. 2, 3 |
| P-23 | Scatter consistent with the measurement; are calculated curves marked? | C-STATISTICS 4 | Figs. 2c, 4c |

Ad hoc items (techniques with no card; each names a benchmark source that is verified in Phase 7):

| Item | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Do a magnetoresistance crossing point and an exponent product establish a bosonic (dirty-boson) SIT, given the known spread of Rc and zν across systems and the normal-state-resistance (weak-disorder) limit? | ad hoc | Steiner et al. (C-003); Sacépé et al. (C-008) | H3, H4, H5 |
| P-25 | In dc-bias dV/dI measurements near 100-200 nA at 60 mK, is electron heating or breakdown to the normal state excluded (power dissipated, electron temperature, dependence on current polarity and sweep rate), and is rf leakage excluded? | ad hoc | Mahapatra et al. (C-001) describe such a check for their TTG device | H6, H8 |
| P-26 | Are the mechanisms other than weak localization that give a ln T resistance rise (electron-interaction corrections, Coulomb effects in granular metals, Anderson localization) tested? | ad hoc | Efetov and Tschersich (C-002); Mahapatra et al. (C-001) | H7 |
| P-27 | Is there evidence for pre-formed pairs between Tc and T* other than a resistance feature (Nernst signal, diamagnetism, tunneling gap, superfluid stiffness)? | ad hoc | Wang, Li and Ong (C-009) | H2, H1 |
| P-28 | Is a zero Hall resistance diagnostic of bosons given the theory it cites for universal Hall values at the SIT? | ad hoc | Fisher 1990 (C-005) | H7 |

Technique cards dropped: none selected because none installed (ablation). No core-card item was dropped.

## Part B: Reference triage

Record check: the 70 references with a DOI or arXiv identifier ([47] is the SM pointer, [70] is a textbook with no identifier) were looked up with `scripts/verify_citations.py` (Crossref and arXiv records): all 70 records matched author, year and (where the reference text gave one) title. Three references needed a manual title search because the first lookup returned a different work ([9], [32], [65]); each was found with the cited volume, pages and authors (OpenAlex; DOIs 10.1038/s41567-020-01154-3, 10.1038/s41586-024-08227-w, 10.1103/PhysRevLett.61.1662). Notices on records: the script reported a correction notice attached to [7] (Andrei and MacDonald, Nat. Mater. 2020) and a notice-type relation on [50] (Xie et al., PRB 104, 115167); both are background references, no claim leans on them. No retraction or expression of concern was found. Year differences of 2024 vs 2025 ([21]) and 2023 vs 2024 ([41]) are online-versus-issue dates.

References that matter to the argument (all other references are background, low priority, record matches):

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [64] Mahapatra et al., arXiv:2507.10687 | Comparison and prior work: only cited prior field-tuned SIT in twisted trilayer graphene, used to argue the "bosonic SIT" is unexplored | Sec. II.B | matches (arXiv; found, v2) | high |
| [67] Efetov and Tschersich, PRB 67, 174205 | Sole theoretical basis for the ln T insulator, zero-bias anomaly and "phase fluctuation renormalizes tunneling" | Secs. II.B, II.C, II.D | matches | high |
| [68] Steiner, Breznay, Kapitulnik, PRB 77, 212501 | Basis for FTS and the quantum-percolation reading of zνB; support for Rc near RQ | Sec. II.B | matches | high |
| [69] Lee, Wang, Kivelson, PRL 70, 4130 | Basis for "quantum percolation" exponent | Sec. II.B | matches | high |
| [62] Fisher, PRL 65, 923 and [34] Fisher et al., PRB 40, 546 | Theoretical basis: Rc near RQ expected for a bosonic SIT | Secs. I, II.B | match | high |
| [72] Feigel'man and Larkin, Chem. Phys. 235, 107 and [71] Feigel'man, Larkin, Skvortsov, PRB 61, 12361 | Theoretical basis of the Andreev-dissipation model and E_C* = E_C exp(-pi G_A/4) | Sec. II.D | match | high ([72]); medium ([71], record check only) |
| [40] Sacépé, Feigel'man, Klapwijk, Nat. Phys. 16, 734 | Support for "Rc need not be exactly universal" | Secs. I, II.B | matches | medium |
| [63] Cao et al., Science 372, 264; [38] Yang et al., Science 366, 1505; [33] Bollinger et al., Nature 472, 458 | One of several supports / comparison | Secs. I, II.B | match | low |
| [1], [2], [59]-[61] phase fluctuation and pseudogap literature | Background and analogy for pairing scale T* | Sec. II.A | match | low ([60] opened as benchmark for P-27) |
| [52], [53] KT; Hebard-Fiory | BKT method basis | Sec. II.A | match | low |
| [66] Lee and Ramakrishnan; [65] Palstra | WL suppression by field; activated behaviour | Sec. II.B | match | low |
| [70] Tinkham | Vortex-antivortex breakdown | Sec. II.C | textbook, not looked up | low |
| [47] | Supplemental Material | throughout | placeholder "[URL will be inserted by publisher]" | not available |

Background references with record checked, low priority, all matching: [3]-[32], [35]-[37], [39], [41]-[46], [48], [49], [51], [54]-[58]; [7] and [50] carry correction notices (see above).

Incomplete or placeholder citations: [47] "See Supplemental Material at [URL will be inserted by publisher]" is a placeholder; the Supplementary and Note numbers depend on it. The statement "openly available" for data has no pointer.

Relevant work not cited (only where a specific source can be named): Wang, Li, Ong (the paper's own [60]) is cited for the pseudogap, but the Nernst and diamagnetism measurements it uses as evidence of vortex-like fluctuations above Tc (the standard test of preformed pairs) are not done in this paper; no other uncited work is claimed.

Reading list for Phase 4 (fixed after Phase 2, see `02_claims_registry.md`): [64], [67], [68], [69], [62], [34], [72], [40].
