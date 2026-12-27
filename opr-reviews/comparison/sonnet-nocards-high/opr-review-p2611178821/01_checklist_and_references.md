# Phase 1: Checklist and reference triage

Single-agent run (no sub-agents). Core card paths: `references/checklists/core/*.md`.

## Part A: Checklist

Cards selected: all seven core cards. Technique and claim cards: no technique cards installed (ablation). Concerns from intake: none (standard review), so no `user` items.

Techniques used in the paper, each counted as a technique with no card: (T1) low-temperature four-terminal magnetotransport in dual-gated moiré graphene; (T2) BKT analysis of V-I curves and of the superconducting transition; (T3) magnetic-field-tuned superconductor-insulator transition with finite-temperature scaling; (T4) differential-resistance (dV/dI vs dc bias) spectroscopy of a zero-bias anomaly; (T5) a phenomenological model of the phase-fluctuation-driven transition (Bose-Hubbard with Andreev dissipation) compared with data.

Items dropped as not applicable: none of the card items was dropped. C-CONTROLS 2 (randomization/blinding) is kept but is expected to be not applicable to a one-device transport study.

### Items from the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with an identifier? | C-AVAILABILITY 1 | Data statement; all figures |
| P-2 | Is the analysis described well enough to redo (FTS, BKT, model fit)? | C-AVAILABILITY 2 | Figs. 1e, 2c, 4c |
| P-3 | Does each headline quantity (Rc, Bc, zνB, T*, Tc, 6.8 kOhm) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Abstract; Secs. II.A-B |
| P-4 | Are uncertainties carried into derived quantities (Rc/RQ, scaling exponent, T*)? | C-UNCERTAINTY 2 | Secs. II.A-C |
| P-5 | Is the calibration described: geometry factor for sheet resistance, thermometry, bias/ac current, gate and field calibration, filling-factor definition? | C-UNCERTAINTY 3 | All figures |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. a state or filling where it is not expected)? | C-CONTROLS 1 | Figs. 2-3 |
| P-7 | Protection against expectation: analysis fixed in advance, randomization or blinding where relevant? | C-CONTROLS 2 | Whole paper |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | H1, H2, H5, H6, H9, H11 |
| P-9 | Is every processing step described (Tc at 20% of Rn, T* determination, FTS procedure, Rxy symmetrization, fits)? | C-PROCESSING 1 | Figs. 1-4 |
| P-10 | Are unprocessed data shown alongside processed (e.g. raw isotherms with the scaling window)? | C-PROCESSING 2 | Figs. 2b, 2c |
| P-11 | Do the features survive reasonable changes to processing choices (scaling window, Bc, Tc criterion, T* criterion)? | C-PROCESSING 3 | Figs. 1d, 2c |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H2, H5, H6, H9, H11 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Whole paper |
| P-14 | Does each conclusion in the abstract/conclusions correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. III |
| P-15 | Does any quoted value lie beyond an established limit or far beyond other reports, and is that discussed? | C-EVIDENCE 4 | Tc, T*/Tc ratio, Rc |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Bc, Ic, Rc, 6.8 kOhm, nu = 2.5 |
| P-17 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Rc/RQ, 6.8 kOhm/RQ |
| P-18 | Do the figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2a/2b, 3c/3d/3e, 4b/3a |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | One device plus SM |
| P-21 | Are conclusions based on effect sizes with uncertainties, not thresholds or visual collapse alone? | C-STATISTICS 2 | Fig. 2c, Fig. 4c |
| P-22 | Are analysis choices (representative traces, exclusions, windows) disclosed? | C-STATISTICS 3 | Figs. 2c, 3 |
| P-23 | Does the scatter fit the measurement (data not smoother than noise allows; calculated curves marked)? | C-STATISTICS 4 | Figs. 2c, 4b-c |

### Ad hoc items (techniques without a card)

Benchmarks in brackets are sources I opened in this run (citation ids are assigned in Phase 4/7).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Finite-temperature scaling of a field-tuned SIT: are Bc, Rc and zν obtained by a documented fit with uncertainties, and are the exponent values compared with the exponents expected for competing universality classes (classical percolation 4/3, quantum percolation 7/3) by fixing them and comparing collapse quality? [Steiner et al. 2008, C-003] | ad hoc | Fig. 2c |
| P-25 | Is a bosonic SIT distinguished from a fermionic (pair-breaking, weak-disorder) one by more than the closeness of Rc to RQ? In the benchmark, a critical resistance equal to the normal-state resistance and a critical field near Hc2 mark the weak-disorder (fermionic-like) branch, whereas a dirty-boson transition has Rc near RQ with Hc far below Hc2. [Steiner et al. 2008, C-003] | ad hoc | Secs. II.B, II.C |
| P-26 | Is a logarithmic R(T) in the field-induced insulator tested against the ordinary fermionic sources (weak localization, Altshuler-Aronov interaction corrections, Coulomb effects in granular normal metal, Kondo)? [Efetov and Tschersich 2003, C-002; Mahapatra et al. 2025, C-001] | ad hoc | Sec. II.B, Fig. 2a |
| P-27 | Does the zero-bias anomaly in dV/dI have an independent check (power law or ln V scaling with eV/kT, dependence on electron temperature) that separates a phase-fluctuation origin from field/bias suppression of quantum corrections? [C-001, C-002] | ad hoc | Fig. 3 |
| P-28 | Do the theory references used in the model apply in the regime of the experiment (SC islands on a dirty metal film, transition tuned by island spacing; granular normal metal)? [Feigel'man and Larkin 1998, C-004; C-002] | ad hoc | Sec. II.D |

## Part B: Reference triage

Record check: the 69 references that have a DOI were looked up by `scripts/verify_citations.py`, together with [64] (arXiv id) and the paper's own arXiv record. Result: all records matched on first author, year and title except 2 flagged "mismatch" ([71], [72]) only because the apostrophe in "Feigel'man" in the paper's reference text differs from the spelling I typed for the query; reading the records by hand, both match as cited. [65] (Palstra) was queried by its DOI because the title search returned a later reprint; the PRL record matches. [64] was checked against arXiv:2507.10687 (matches). The paper's own landing page was opened (no notice). The script reported a correction notice attached to two records, both background references: [7] Andrei and MacDonald, Nat. Mater. 19, 1265 (2020) (correction doi:10.1038/s41563-020-00917-w) and [50] Xie et al., PRB 104, 115167 (2021) (correction doi:10.1103/physrevb.104.115167). I did not open either correction; no claim in this review leans on [7] or [50] (they support general band-structure statements in the Introduction and Sec. II.A). No expression of concern or retraction was reported for any record. [70] (Tinkham, book) and [47] (Supplemental Material placeholder) have no identifier: not checked.

### Priority references

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [64] Mahapatra et al., arXiv 2507.10687 (2025) | Comparison/novelty: the only prior magnetic-field SIT in the same material class, cited to say the bosonic SIT is "unexplored" | Sec. II.B | matches | none (preprint) | high |
| [67] Efetov and Tschersich, PRB 67, 174205 (2003) | Theoretical basis for the logarithmic R(T), the zero-bias anomaly and the "Coulomb-blockade channel" G_inc | Secs. II.B, II.C, II.D | matches | none | high |
| [68] Steiner, Breznay, Kapitulnik, PRB 77, 212501 (2008) | Basis of the scaling analysis and the dirty-boson interpretation | Sec. II.B | matches | none | high |
| [72] Feigel'man and Larkin, Chem. Phys. 235, 107 (1998) and [71] Feigel'man, Larkin, Skvortsov, PRB 61, 12361 (2000) | Theoretical basis of E_C* = E_C exp(-pi G_A/4) and the Andreev channel | Sec. II.D | matches | none | high |
| [34] Fisher, Weichman, Grinstein, Fisher, PRB 40, 546 (1989) | Theoretical basis: bosonic SIT with critical resistance near RQ | Intro, Sec. II.B | matches | none | high (paywalled: record only expected) |
| [62] Fisher, PRL 65, 923 (1990) | Theoretical basis for the dirty-boson Rc and scaling | Sec. II.B | matches | none | medium |
| [69] Lee, Wang, Kivelson, PRL 70, 4130 (1993) | Basis of "quantum percolation" for zν about 2.3 | Sec. II.B | matches | none | medium (paywalled) |
| [40] Sacépé, Feigel'man, Klapwijk, Nat. Phys. 16, 734 (2020); [39] Kapitulnik, Kivelson, Spivak, RMP 91, 011002 (2019) | Support for "Rc need not be universal" and fermionic vs bosonic scenarios | Intro, Sec. II.B | match | none | medium |
| [16] Hao et al., Science 371, 1133 (2021); [48] Khalaf et al., PRB 100, 085109 (2019) | Basis for ATTG band structure, magic angle, definition of half filling | Sec. II.A | match | none | medium |
| [30] Arora et al., Nature 583, 379 (2020); [54] Isobe, Yuan, Fu (2018); [55] Jiang et al. (2019) | Cited for "symmetry breaking at half filling" and "metallic density wave" | Sec. II.A | match | none | medium |
| [52] Kosterlitz and Thouless (1973); [53] Hebard and Fiory (1983) | Basis of the BKT identification | Sec. II.A | match | none | medium |
| [2] Emery and Kivelson (1995); [1] Doniach (1981); [33] Bollinger et al. (2011) | Phase-fluctuation framework; pair quantum resistance comparison | Intro, Sec. II.A | match | none | medium |
| [44] Ma and Lee (1985); [45] Fazio (2001); [46] Greiner et al. (2002) | Bose-Hubbard framework | Intro | match | none | low |
| [66] Lee and Ramakrishnan (1985); [65] Palstra et al. (1988) | Weak localization; thermally activated dissipation | Sec. II.B | match | none | low |
| [59]-[61] Timusk and Statt; Wang, Li, Ong; Kang et al. | Pseudogap / preformed-pair analogy | Sec. II.A | match | none | low |

### Background references (low priority, record matches)

[3]-[15], [17]-[29], [31]-[32], [35]-[38], [41]-[43], [49]-[51], [56]-[58], [63]: background or supporting citations for superconductivity in moiré graphene, SIT experiments and theory. Records match as cited, except that [7] and [50] carry correction notices (see above). [27] (Liu et al., Nat. Commun. 17, 8300 (2026), same group) was found in Crossref with a matching record. [70] Tinkham, textbook, and [47], placeholder: not checked.

### Incomplete or placeholder citations

- [47] "See Supplemental Material at [URL will be inserted by publisher]": placeholder; the Supplemental Material, Notes 1-7, was not available.
- Citations [40], [34], [62] and [67] are each used for several different statements (see Phase 4); no citation without an entry in the list was found.
- Sec. II.A: "U/t ~ 1" has no citation or derivation.
- The in-text sentence "Similar resistance peaks also appear at D = 0 and in a separate device" points to Supplemental Material Note 2, not available.

### Relevant uncited work

- Mahapatra et al. (arXiv:2507.10687) is cited as [64] but its results on the field-tuned transition in mirror-symmetric twisted trilayer graphene (critical resistance well below RQ, insulating state assigned to 2D Anderson localization, T-dependent crossing points, in-plane field QPT) are not discussed; this bears directly on the paper's novelty claim and on the interpretation of its insulating state (opened in this run; see Phase 4).
- Altshuler-Aronov corrections are named in the abstract of [67] but not in the paper's discussion of the logarithmic temperature dependence. No separate source is added; [67] itself is the source.
