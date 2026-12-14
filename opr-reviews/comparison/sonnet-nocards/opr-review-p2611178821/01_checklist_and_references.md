# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards selected: the seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all without a card: dual-gate magnetotransport and Hall measurements; Berezinskii-Kosterlitz-Thouless (BKT) analysis of V-I curves; field-tuned superconductor-insulator-transition (SIT) crossing-point and finite-temperature scaling analysis; dc-bias differential resistance spectroscopy; a Bose-Hubbard/Andreev-dissipation model fitted to dV/dI. User concerns: none (standard review). Items dropped from the cards: none; items that do not fit this experiment are answered "not applicable" in Phase 5.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | core/availability | Data statement; all figures |
| P-2 | Is the analysis (Tc definition, FTS, model fits) described well enough to repeat? | core/availability | Figs. 1c, 2c, 4c |
| P-3 | Does each headline quantity (Rc, Bc, zνB, T*, Tc, 6.8 kΩ) carry an uncertainty and a stated method? | core/uncertainty | Abstract; Secs. II.A-B |
| P-4 | Are uncertainties carried into derived quantities (Rc/RQ, scaling collapse)? | core/uncertainty | Rc = 0.62 RQ; Fig. 2c |
| P-5 | Are calibration of thermometry, current/voltage and sheet-resistance geometry described? | core/uncertainty | Sec. II; Figs. 1-3 |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. normal-state, unpaired reference)? | core/controls | Bosonic-insulator claims |
| P-7 | Were steps taken against expectation shaping data (blind choices, fixed windows)? | core/controls | FTS window; curve selection |
| P-8 | Is each ordinary alternative to the bosonic/phase-fluctuation interpretation tested by a measurement? | core/controls | Secs. II.A-D |
| P-9 | Is every step from raw data to plotted/quoted result described (Tc criterion, normalization, fits)? | core/processing | Figs. 1-3 |
| P-10 | Are unprocessed data shown or available for the key results? | core/processing | Fig. 2b,c |
| P-11 | Do the results survive changes to the processing parameters (scaling window, Tc criterion, ln T range)? | core/processing | Fig. 2a inset, 2c |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | core/evidence | Claims on pairing, bosonic insulator |
| P-13 | Does more than one independent kind of measurement support each headline claim? | core/evidence | All headline claims |
| P-14 | Does each conclusion match a specific result, stated no more strongly? | core/evidence | Abstract; Conclusions |
| P-15 | Does any value lie beyond an established limit (Pauli limit, 2D critical resistance) without comment? | core/evidence | B∥ up to 7 T; Rc, 6.8 kΩ |
| P-16 | Is each quantity the same wherever it appears (Bc, Ic, T*, Tc, 0.62 RQ, 6.8 kΩ)? | core/consistency | Abstract, text, figures |
| P-17 | Can quoted numbers be recomputed (Rc/RQ, 6.8 kΩ/RQ, power at 200 nA)? | core/consistency | Secs. II.A-C |
| P-18 | Do figures show what the text says, with labelled axes and units? | core/consistency | Figs. 1-4 |
| P-19 | Where panels present separate measurements, do they show different data? | core/consistency | Fig. 3a vs 3d; Fig. 2a vs 2b |
| P-20 | Number of independent samples/devices behind each result, and the unit of replication | core/statistics | Main device vs SM samples |
| P-21 | Are effect sizes and uncertainties used, not only thresholds? | core/statistics | zνB; Rc; TBKT |
| P-22 | Are analysis choices (window, curves shown, criteria) fixed in advance or disclosed? | core/statistics | Fig. 2c window 0.3-1.1 K; 20% Tc criterion |
| P-23 | Does the scatter fit the measurement noise (collapse tightness, smooth model curves)? | core/statistics | Figs. 2c, 4b-c |
| P-24 | Ad hoc: Are Bc, Rc and zν obtained from a stated fitting procedure with uncertainties, using a temperature window set away from other transitions and checked for stability, as in standard field-tuned SIT scaling analyses? Benchmark: Steiner et al. 2008 [C-003]; Fisher 1990 [C-005]. | ad hoc | Fig. 2b,c |
| P-25 | Ad hoc: Is Rc compared with the normal-state sheet resistance to show that Rc ≈ RQ is not just the normal-state value? Benchmark: Phillips & Dalidovich 2001 [C-008]; Steiner et al. 2008 [C-003]. | ad hoc | Fig. 2a,b; 3a,d |
| P-26 | Ad hoc: Is a BKT transition shown by the exponent jump V ~ I^a(T) crossing 3 and by a resistance-vs-temperature BKT fit? Benchmark: Hebard & Fiory 1983 [C-009]. | ad hoc | Fig. 1e |
| P-27 | Ad hoc: Is a bosonic (paired) insulator distinguished from a fermionic one by a measurement sensitive to charge-2e carriers, or only by Rc, Hall and ln T? Benchmark: Steiner et al. 2008 [C-003]; Phillips & Dalidovich 2001 [C-008]. | ad hoc | Secs. II.B-D |
| P-28 | Ad hoc: Is electron heating at large dc bias addressed (dissipated power vs cooling, I-V thermometry)? Benchmark: none; standard cryogenic-transport practice, unverified judgement. | ad hoc | Fig. 3a-e |

## Part B: Reference triage

The record check used `verify_citations.py` on DOI or arXiv identifiers (identifiers looked up by the reviewer, since the paper gives none) and, where the script reported a mismatch, a manual lookup. "Matches" means first author, year and title agree with the entry in the paper's list. No notices (corrections, retractions) were reported by the script for any record examined.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] Fisher et al. 1989 | Theory basis: RQ and dirty-boson SIT | Sec. I; II.B | matches | none found | high |
| [62] Fisher 1990 | Theory basis: universal critical resistance; scaling | Sec. II.B | matches | none found | high |
| [67] Efetov & Tschersich 2003 | Basis of ln T, ZBA and the insulating channel G_inc | II.B, II.C, II.D | matches | none found | high |
| [68] Steiner et al. 2008 | Basis of FTS; Rc approaching RQ | II.B | matches | none found | high |
| [69] Lee, Wang, Kivelson 1993 | Quantum-percolation interpretation of zν | II.B | matches | none found | high |
| [71] Feigel'man & Larkin 1998 | Basis of E_C* = E_C exp(-π G_A/4) | II.D | matches (DOI 10.1016/S0301-0104(98)00075-5) | none found | high |
| [72] Feigel'man, Larkin, Skvortsov 2000 | Basis of Andreev coherent channel | II.D | matches | none found | medium |
| [64] Mahapatra et al. 2025 (arXiv:2507.10687) | Prior SIT in twisted trilayer graphene; novelty statement | II.B | matches | none found (preprint) | high |
| [63] Cao et al. 2021 (Science 372, 264) | Cited as a moiré SIT report | II.B | matches | none found | medium |
| [35] Hebard & Paalanen 1990; [36] Kim & Lee 1996 | Comparison: SIT in films, granular films | I, II.B, II.C | matches | none found | medium |
| [40] Sacépé, Feigel'man, Klapwijk 2020 | Bosonic vs fermionic framing | I, II.B | matches | none found | medium |
| [52] Kosterlitz & Thouless 1973; [53] Hebard & Fiory 1983 | Basis of BKT analysis | II.A | matches | none found | medium |
| [66] Lee & Ramakrishnan 1985 | Weak localization in 2D | II.B | matches | none found | medium |
| [65] Palstra et al. 1988 | Thermally activated dissipation comparison | II.B | matches | none found | low |
| [30] Arora et al. 2020 | Source for symmetry breaking at half filling | II.A | matches | none found | medium |
| [58] F. C. Zhang 2003 | Gossamer superconductor at half filling | II.A | matches | none found | low |
| [33] Bollinger et al. 2011; [38] Yang et al. 2019 | Background: 2D SIT | I | matches | none found | low |
| [1] Doniach; [2] Emery & Kivelson; [16] Hao et al. | Background / device platform | I, II | matches | none found | low |

Background, low priority: [3]-[15], [17]-[29], [31]-[32], [37], [39], [41]-[51] (except [47]), [54]-[57], [59]-[61], [70] (a textbook) were not checked individually (record check: not checked). Several of them carry 2026 dates (for example [23], [28], [32], [43]) and were not examined; no statement in this review rests on them. None of the references that were checked has a mismatching record or a notice. One entry in the lookup list, [71], failed first because the reviewer's DOI guess was wrong, not the paper's; the corrected DOI matched.

**Incomplete or placeholder citations.** [47] "See Supplemental Material at [URL will be inserted by publisher]" is a placeholder; the Supplemental Material is unavailable. The statement "In conventional thin films and oxide interfaces [35,36]" cites two film studies (indium-oxide composite and granular In/InOx), none of which is an oxide interface; a cosmetic mismatch of description.

**Relevant work not cited (named sources, each in the citations table):** Phillips and Dalidovich, Philos. Mag. B (2001), doi:10.1080/13642810108205776, which shows in homogeneously disordered films that the critical resistance tracks the normal sheet resistance RN rather than being fixed at RQ; a reader would expect it where Rc ≈ 0.62 RQ is called universal and bosonic.
