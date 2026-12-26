# Phase 1: Checklist and reference triage

Intake: standard review (stated in the request); no user concerns. No technique cards installed (ablation). All seven core cards were used.

Techniques used in the paper, none of which has a card: gated moiré-graphene magnetotransport (four-terminal ρ_xx, R_xy); dc-bias differential resistance; BKT analysis of V-I curves; finite-temperature scaling (FTS) at a field-tuned superconductor-insulator transition; a phenomenological Andreev-dissipation plus Coulomb-blockade conductance model.

## Part A: Checklist

Dropped as not applicable: none of the card items was dropped outright. P-7 is applied to analysis choices only; randomized allocation and blinding of subjects do not apply to a transport measurement on one device, and the card item is answered on that basis.

### Core-card items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p.9 |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat (FTS fit, T*, T_c, model fit)? | C-AVAILABILITY 2 | Sec. II.B, II.D; SM |
| P-3 | Does each headline quantity (T_c, T*, B_c, R_c, zν_B, 6.8 kΩ, Ic) carry an uncertainty and an account of how it was obtained? | C-UNCERTAINTY 1 | Figs. 1-3; Abstract |
| P-4 | Are uncertainties (geometry factor, thermometry, fit) carried into derived quantities such as R_c/R_Q and zν_B? | C-UNCERTAINTY 2 | Sec. II.B |
| P-5 | Is calibration described: thermometry and electron temperature, current and voltage scales, gate calibration of ν and D? | C-UNCERTAINTY 3 | Methods (absent from main text) |
| P-6 | Is there a comparison in which the claimed effect should be absent (a normal-state or fermionic reference for R_c, ln T, the zero-bias peak, Hall)? | C-CONTROLS 1 | Secs. II.B, II.C |
| P-7 | Were analysis choices (windows, B_c, which examples shown) fixed in advance or disclosed? | C-CONTROLS 2 | FTS window 0.3-1.1 K; Fig. 2c |
| P-8 | For each headline interpretation (bosonic, phase-fluctuation, pairing at 6 K), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Abstract; Secs. II.A-II.D |
| P-9 | Is each step from raw data to T*, T_c, B_c, R_c and zν_B described? | C-PROCESSING 1 | Figs. 1d, 2c |
| P-10 | Is unprocessed data shown next to processed data for the headline results? | C-PROCESSING 2 | Figs. 2b/2c, 4b/4c |
| P-11 | Do the features survive reasonable changes to the processing choices (scaling window, T* criterion, T_c criterion)? | C-PROCESSING 3 | Figs. 1c, 1d, 2c |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-1 to H-9 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-14 | Does each conclusion in the abstract and Sec. III correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. III |
| P-15 | Does any value lie beyond an established limit or best value (for example B∥,c against the Pauli limit; R_c against R_Q)? | C-EVIDENCE 4 | Fig. 3b; Sec. II.B |
| P-16 | Does each quantity keep the same value across abstract, text and figures? | C-CONSISTENCY 1 | B_c, I_c, T*, 6.8 kΩ, 0.62 R_Q |
| P-17 | Can derived numbers be recomputed from the inputs (0.62 R_Q, 6.8 kΩ/R_Q, B_P)? | C-CONSISTENCY 2 | Secs. II.A, II.B |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Where panels are presented as separate measurements (Fig. 3a vs 4b; 3c/3d vs 3e), do they show different data, and is reuse stated? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-20 | Is the number of independent samples (devices, cool-downs, contact pairs) stated? | C-STATISTICS 1 | Sec. II.B; SM Note 3 |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on collapse by eye? | C-STATISTICS 2 | Fig. 2c |
| P-22 | Are exclusion rules, representative-example choices and comparisons disclosed? | C-STATISTICS 3 | Figs. 1-3 |
| P-23 | Does the scatter fit the stated measurement (collapse quality, noise in Fig. 3, fit residuals)? | C-STATISTICS 4 | Figs. 2c, 3, 4b |

### Ad hoc items for techniques with no card (tagged `ad hoc`)

| Item | Question | Technique | Benchmark source (verified in Phase 7) |
|---|---|---|---|
| P-24 | Are B_c, R_c and zν_B obtained by a stated fit, reported with uncertainty, and tested against fixed values for classical (4/3) and quantum (7/3) percolation? | FTS at the SIT | Steiner et al., PRB 77, 212501 (C-001): zν = 2.3 ± 0.2, with fixed-exponent comparison |
| P-25 | Is R_c compared with the normal-state resistance and with H_c2(0), so that a dirty-boson transition (R_c → R_Q, H_c/H_c2(0) → 0) is distinguished from a weak-disorder one (R_c ≈ R_N)? | FTS / bosonic SIT | C-001 (Fig. 1 there); Sacépé et al., Nat. Phys. 16, 734 (C-004) |
| P-26 | Is the low-temperature insulating behaviour tested against activated, ln T and interaction-correction forms, with the field dependence stated? | Insulator transport | Efetov and Tschersich, PRB 67, 174205 (C-002); Mahapatra et al., arXiv:2507.10687 (C-003) |
| P-27 | Is T_BKT obtained from the exponent α(T) of V ∝ I^α crossing 3, with α shown against T? | BKT from V-I | Hebard and Fiory, PRL 50, 1603 (C-012; abstract); C-003 (power-law and Halperin-Nelson analysis) |
| P-28 | Is Joule heating or electron-temperature rise at large dc bias estimated or excluded? | dV/dI at large bias | C-003 (crossing points in |I_dc| independent of T, used to rule out heating) |
| P-29 | Is the Hall resistance compared with the normal-state Hall response and with the prediction at the SIT? | Hall at SIT | Fisher, PRL 65, 923 (C-009; abstract) |
| P-30 | Is the preformed-pair temperature supported by an independent probe (fluctuation conductivity, tunnelling gap, Nernst)? | T* as pairing scale | C-001 (Aslamazov-Larkin fluctuation conductivity used for T_c0); C-004 (spectroscopic evidence of preformed pairs) |

## Part B: Reference triage

**Record check.** The paper gives no DOIs. DOIs were found for all 70 references that are published works or arXiv preprints by Crossref bibliographic search (in the work folder), and `scripts/verify_citations.py` was run once on the resulting list (70 entries). Result: 70 of 70 records exist and agree with the paper's reference text on first author, year and title (the script could not compare titles for three entries whose Crossref titles carry markup; those were compared by hand). Not checked: [47] (a placeholder for the Supplemental Material, "[URL will be inserted by publisher]") and [70] (Tinkham, a textbook with no page given). Notices found on the records: a correction attached to [7] (Andrei and MacDonald, Nat. Mater. 2020, doi:10.1038/s41563-020-00917-w) and to [50] (Xie et al., PRB 104, 115167, correction dated 2021-12-03); neither is used for a claim. [64] is an arXiv preprint (arXiv:2507.10687), cited without venue.

### Reading list (high and medium priority)

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [34] Fisher, Weichman, Grinstein, Fisher, PRB 40, 546 (1989) | Theoretical basis of the bosonic SIT and R_Q | p.3 ("R_c ... bosonic transition [34]"); p.5 ([34,62,68]) | matches | high |
| [62] M. P. A. Fisher, PRL 65, 923 (1990) | Theoretical basis: field-tuned SIT, scaling, universal resistivities | p.5 | matches | high |
| [68] Steiner, Breznay, Kapitulnik, PRB 77, 212501 (2008) | Basis of the FTS method and of "quantum percolation" zν | p.5 ([34,62,68]); p.6 ([68,69]) | matches | high |
| [67] Efetov and Tschersich, PRB 67, 174205 (2003) | Theoretical basis for ln T, the zero-bias anomaly and the G_inc channel | pp.5, 6, 8 | matches | high |
| [71] Feigel'man, Larkin, Skvortsov, PRB 61, 12361 (2000) | Theoretical basis of the Andreev channel and E_C* | p.8 | matches | high |
| [72] Feigel'man and Larkin, Chem. Phys. 235, 107 (1998) | Same | p.8 | matches | high |
| [64] Mahapatra et al., arXiv:2507.10687 | Sole support for the statement that prior SIT work in moiré graphene was fermionic; same material class | p.5 ([63,64]) | matches | high |
| [69] D.-H. Lee, Z. Wang, S. Kivelson, PRL 70, 4130 (1993) | Basis of "quantum percolation" for zν = 2.3 | p.6 ([68,69]) | matches | medium |
| [63] Cao et al., Science 372, 264 (2021) | Prior SIT in graphene moiré | p.5 | matches | medium |
| [40] Sacépé, Feigel'man, Klapwijk, Nat. Phys. 16, 734 (2020) | Support for "R_c not strictly universal" and for the bosonic scenario | pp.2, 5 | matches | medium |
| [33] Bollinger et al., Nature 472, 458 (2011) | Precedent: SIT at the pair quantum resistance; phase fluctuations | p.2 ([1,2,33]) | matches | medium |
| [36] Kim and Lee, PRB 54, 13152 (1996) | Comparison for the zero-bias anomaly in granular superconductors | p.7 | matches | medium |
| [54] Isobe, Yuan, Fu, PRX 8, 041041 (2018); [55] Jiang et al., Nature 573, 91 (2019); [30] Arora et al., Nature 583, 379 (2020) | Basis of the density-wave and half-filling symmetry-breaking attribution | p.4 | match | medium |
| [52] Kosterlitz and Thouless (1973); [53] Hebard and Fiory (1983) | Basis of the BKT identification | p.3 | match | medium |
| [35] Hebard and Paalanen (1990), [37] Han et al. (2014), [38] Yang et al. (2019), [39] Kapitulnik et al. (2019) | Context for SIT scaling | p.2 | match | low |

### Background references (low priority, one line)

[1]-[6], [7]-[9], [10]-[15], [16]-[24], [25]-[29], [31], [32], [41]-[46], [48]-[51], [56]-[61], [65], [66], [70]: background, introduction or context; all records match. Notices: [7] and [50] carry a correction (see above). [47] is the supplementary placeholder and [70] was not checked.

### Incomplete or placeholder citations

- [47] "[URL will be inserted by publisher]"; the main text cites "Supplemental Material [47]" without a note number in two places (Sec. II.D, "see Supplemental Material [47] for the detailed fitting procedure").
- [64] is a preprint with no venue; [70] has no page range.
- On p.8 the exponential charging-energy formula is attributed to the Larkin-Feigel'man picture "[71]"; it is not in [71] (see Phase 4) and is derived in [72].

### Relevant work not cited

No specific uncited work was opened in this run that a reader would expect; none is named.
