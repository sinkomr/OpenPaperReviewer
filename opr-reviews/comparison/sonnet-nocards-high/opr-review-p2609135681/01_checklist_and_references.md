# Phase 1: Checklist and reference triage

## Part A: Checklist

Concerns from intake: none (standard review, stated in the request).

Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all of which count as techniques with no card: ion-beam-assisted reactive dc sputtering of ZrN; four-probe transport in a PPMS (R(T), R(T,H)); theta-2theta X-ray diffraction; cross-section SEM with column-width measurement; analysis of R(T) with 3D Mott variable-range hopping, Efros-Shklovskii and Arrhenius forms; fitting of Hc2(T) with parabolic, WHH and power-law forms and extraction of a Ginzburg-Landau coherence length.

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS (all seven in `skill/references/checklists/core/`). Items dropped as plainly not applicable: C-CONTROLS item 2 only in its blinding/randomization wording (kept as a question about whether growth order and sample selection are disclosed). No other core item was dropped.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described well enough to redo it (fit windows, definitions of Tc, R, T0)? | C-AVAILABILITY 2 | Figs. 4-8 |
| P-3 | Does every headline quantity carry an uncertainty, and how was it obtained (n, Hc2(0), xi, T0, Tc, R)? | C-UNCERTAINTY 1 | Abstract; Figs. 4, 7, 8 |
| P-4 | Are uncertainties carried into derived quantities (xi from Hc2(0); T0 from slope; extrapolation)? | C-UNCERTAINTY 2 | Sec. III p4-5 |
| P-5 | Is calibration of thermometry, field, thickness and XRD described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a comparison in which the claimed effect should be absent (conventional sputtering ZrN without ion beam; Al-pad-free contacts)? | C-CONTROLS 1 | IBAS claims; Fig. 1 low-T data |
| P-7 | Are growth order, film selection and exclusions disclosed (selection of films for Figs. 4, 5, 8)? | C-CONTROLS 2 | Figs. 4, 5, 8 |
| P-8 | For each interpretation (disorder-driven localization; decoupling; confinement within columns) is every ordinary alternative tested by measurement? | C-CONTROLS 3 | Secs. III, IV |
| P-9 | Is every step from raw data to plotted result described (smoothing, normalization, fit ranges)? | C-PROCESSING 1 | Figs. 1, 4-8 ("ZrN15 data was smoothed") |
| P-10 | Is unprocessed data shown for key results (R(T) over 2-300 K)? | C-PROCESSING 2 | Secs. III p4 |
| P-11 | Do the features claimed survive reasonable changes of the fit windows and models? | C-PROCESSING 3 | Figs. 4, 5, 6, 7 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | decoupling claim |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | VRH; disorder; ξ |
| P-14 | Does each conclusion in Abstract and Conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does any quoted value lie beyond an established limit (e.g. Hc2(0) against the Pauli limit; T0 against the validity of the model)? | C-EVIDENCE 4 | Hc2(0), T0 |
| P-16 | Does each quantity have the same value in text, tables, captions and figures? | C-CONSISTENCY 1 | power density, temperatures, windows |
| P-17 | Can derived numbers be recomputed (xi, WHH slope, orders of magnitude)? | C-CONSISTENCY 2 | Sec. III |
| P-18 | Do figures show what the text says (axes, scale, labels; Fig. 5 window; Fig. 6 panel labels)? | C-CONSISTENCY 3 | Figs. 1-8 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1 (4 vs 6 sccm) |
| P-20 | Is the number of independent samples per condition stated? | C-STATISTICS 1 | all figures |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only R-squared or "no clear dependence"? | C-STATISTICS 2 | Figs. 4, 7, 8 |
| P-22 | Are analysis choices disclosed (which films shown, exclusions, windows)? | C-STATISTICS 3 | Figs. 5, 7, 8 |
| P-23 | Is scatter in keeping with the measurement (noise, smoothing, calculated curves marked)? | C-STATISTICS 4 | Figs. 2, 5, 6 |

### Ad hoc items (techniques with no card)

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is the VRH analysis self-consistent: T0 much larger than the measurement temperatures (hopping length a ~ 0.4 xi (T0/T)^1/4 exceeding xi), and does R change enough across the window to discriminate T^-1/4, T^-1/2 and 1/T? Benchmark: C-009 | ad hoc | Figs. 5-7 |
| P-25 | Is the localization length implied by T0 (T0 related to N(EF) and xi) physically sensible for 200 nm films? Benchmark: C-009 | ad hoc | Fig. 7 |
| P-26 | Is the extrapolated Hc2(0) compared with the Pauli paramagnetic limit (1.84 Tc) and are spin-paramagnetic and spin-orbit effects considered in WHH fits? Benchmark: C-008 | ad hoc | Fig. 4b |
| P-27 | Is Hc2(0) obtained from data reaching low enough T/Tc, or by the near-Tc slope relation, with the group's usual WHH practice stated? Benchmark: C-002 (same method, TiN) | ad hoc | Fig. 4b |
| P-28 | Is the "disorder" independently measured (composition, mean free path, Hall data), given that nitrogen flow also changes stoichiometry? Benchmark: C-006 (insulating Zr3N4, expanded lattice) and C-004 (nitrogen-rich phase change) | ad hoc | Secs. III-IV |

No ad hoc item rests on an unverified benchmark.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on the 34 references that have a DOI (identifiers found by Crossref bibliographic search and then checked against the printed reference text); records for all matched the printed references. The DOI for reference 7 was supplied from my own guess of the publisher pattern and the script then confirmed the record matched the printed reference. Reference 20 is a duplicate of 19 and reference 22 a duplicate of reference 1 (same work listed twice).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Potjan et al., APL 123, 172602 (2023) | comparison/benchmark: "the 7 nm reported for reactively sputtered ZrN" | Sec. III p4 | matches | none | high |
| 4 Draher et al., Sci. Rep. 13, 6315 (2023) | one of several supports (IBAS raises Tc of TiN); basis of method | Intro p1; Sec. III p2-3 | matches | none | medium |
| 18 Polakovic et al., APL Mater. 6, 076107 (2018) | same, for NbN | Intro; Sec. III | matches | none | medium |
| 19/20 Liang and Dai, Scanning 2023, 3604077 | one of several supports for "nitrogen-rich ZrNx films with enhanced disorder" and "established reports of disorder-driven transport evolution" | Sec. III p2 | matches (listed twice) | none | medium |
| 21 Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001) | one of several supports for the same statements (a TiN paper) | Sec. III p2 | matches | none | medium |
| 1/22 Pilloud et al., Surf. Coat. Technol. 174-175, 338 (2003) | one of several supports; background (listed twice) | Intro; Sec. III | matches | none | medium |
| 28 May et al., AIP Adv. 14, 125327 (2024) | support for "lower deposition temperatures lead to more insulating behavior" | Sec. III p5 | matches | none | medium |
| 29 Chen et al., Sci. Bull. 68, 674 (2023) | support for the same statement (title concerns nitrogen concentration) | Sec. III p5 | matches | none | medium |
| 14 Ching et al., PRB 66, 235106 (2002) | one of four supports for ZrN as dielectric (Zr3N4, theory) | Intro p1 | matches | none | medium |
| 15 Dobrev (1982); 16 Hibbs et al. (1984); 17 Hirsch and Varga (1980) | together the support for "IBAS has been shown to enhance film densification, ... compared to conventional reactive magnetron sputtering" | Intro p1 | matches (all three) | none | medium |
| 23 Anders, Thin Solid Films 518, 4087 (2010) | basis of the zone classification | Sec. III p3 | matches (paper cites "2009"; record year 2010) | an erratum notice exists (doi:10.1016/j.tsf.2024.140574); content not reachable | medium |
| 26, 27 Werthamer et al.; Helfand and Werthamer (1966) | theoretical basis of Eq. 2 | Sec. III p3-4 | match | none | medium |
| 24 Bardeen et al. (1957); 25 Gorter and Casimir (1934) | theoretical basis of Eq. 1 | Sec. III p3 | match | none | medium |

Background, low priority, record matches and no notice found: 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 30, 31, 32, 33, 34, 35, 36. None has a mismatched or missing record.

Incomplete or placeholder citations in the text: none found as placeholders. References 30-36 appear in the reference list but are not cited anywhere in the text (the text cites up to 29). References 19 and 20, and 1 and 22, are duplicates of each other. Reference 23 is cited as "Anders, 200923" in the text while the record says 2010. One typographic gap: "Between approximately 150 K 50 K" (missing word); "l1 ocalization"; "is observe".

Relevant work not cited: (1) the paper's own claim that IBAS enhances texture and Tc rests on TiN and NbN comparisons (refs. 4 and 18, C-002, C-003) which compared IBAS with conventional reactive sputtering under the same conditions; the present paper has no such comparison for ZrN, although reactively sputtered ZrN films with Tc up to 7.32 K are reported in its own reference 8 (C-001). (2) The review names no further uncited source it could open.
