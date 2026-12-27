# Phase 1: Checklist and reference triage

Intake: standard review, no user concerns, so no `user` items. No technique cards installed (ablation). Techniques used in the paper, all without a card: DC reactive sputtering with an end-Hall ion-beam assist; theta-2theta XRD; cross-section SEM grain measurement; four-probe low-temperature resistance in a PPMS; analysis of R(T) by variable-range hopping plots; resistive-midpoint determination of Hc2(T) with model fits; Ginzburg-Landau coherence-length estimate.

## Part A: Checklist

### Core cards (all seven apply; the paper reports measured and derived quantities, processed data, and several headline interpretations)

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it stated where? | C-AVAILABILITY 1 | Whole paper; no data statement |
| P-2 | Is the analysis described well enough to repeat (VRH fits, Hc2 fits, grain-width measurement)? | C-AVAILABILITY 2 | Figs. 3d, 4, 5, 7, 8 |
| P-3 | Does each reported quantity (T0, Tc, n, Hc2(0), xi, grain width, R) carry an uncertainty? | C-UNCERTAINTY 1 | Abstract; Figs. 3, 4, 7, 8 |
| P-4 | Are uncertainties propagated to derived quantities (xi from Hc2(0); T0 from fit windows)? | C-UNCERTAINTY 2 | xi(0); T0; extrapolated Hc2(0) |
| P-5 | Is calibration described (thermometry, field, profilometer thickness, sheet resistance geometry)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control in which the claimed effect should be absent (for example conventional reactive sputtering without ion assist)? | C-CONTROLS 1 | IBAS framing in Intro and Conclusion |
| P-7 | Were steps taken against expectation effects (fit-form choice and fit window fixed beforehand)? | C-CONTROLS 2 | Hc2 fits; VRH windows |
| P-8 | Is each ordinary alternative for each headline interpretation tested by measurement? | C-CONTROLS 3 | VRH versus other low-T mechanisms; composition versus disorder; Pauli limiting; columnar-confinement explanation |
| P-9 | Is every processing step described (smoothing, normalization, fitting range, midpoint criterion)? | C-PROCESSING 1 | Fig. 6 smoothing; Fig. 4 midpoint; Figs. 5, 7 |
| P-10 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 6 (smoothed); Hc2 data |
| P-11 | Do the features claimed survive reasonable changes to processing choices (fit window, fit form)? | C-PROCESSING 3 | T0 windows; Hc2 fit forms |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Decoupling of Tc and T0; Hc2 form; columnar confinement |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Disorder-driven localization; VRH; structure |
| P-14 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does any value lie beyond an established limit or far beyond others' values (Pauli limit; Tc versus other ZrN films)? | C-EVIDENCE 4 | Hc2(0) = 6.4 T; Tc 2-3.8 K |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Power density; deposition temperature; fit windows; R range; T0 range |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | xi(0); T0 from Fig. 5; ion power density |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1, 2, 4b, 5, 6, 7, 8 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1 (4 sccm versus 6 sccm); Fig. 7 versus Fig. 8 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | All figures with film sets |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on thresholds or R2? | C-STATISTICS 2 | Hc2 model comparison by R2; "no correlation" Tc versus T0 |
| P-22 | Are choices that affect the result (which films are shown, exclusions, fit windows) disclosed? | C-STATISTICS 3 | Fig. 8 inclusion; Fig. 6 smoothing |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 1 coincident traces; Fig. 3d; Fig. 4b |

None dropped.

### Technique cards

No technique cards installed (ablation). The techniques listed above all count as techniques with no card.

### Ad hoc items (techniques that matter to the headline and have no card)

Each names its benchmark source. Citation ids refer to the table in Part C.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Hc2(0) extrapolated from data that stop at about 0.65 Tc: is it anchored, and is the model dependence quantified? The Pauli-limited form with spin paramagnetism and spin-orbit scattering is part of the cited WHH theory; is it tried? | ad hoc | WHH papers [C-012], [C-013]; paramagnetic limit [C-014] | Fig. 4; Eqs. 1-3 |
| P-25 | Is the coherence length computed from an Hc2(0) whose uncertainty is carried, and is the film in question identified (R, N2 flow, field orientation)? | ad hoc | [C-012]; comparison value [C-001] | Text after Fig. 4 |
| P-26 | Hopping analysis: is the Mott regime shown to be self-consistent (T0 larger than the measuring temperature, hopping length above the localization length), are other low-temperature mechanisms tried, and is the fitted range stated? | ad hoc | Mott [C-015]; Efros-Shklovskii [C-019] (Mott item unverified judgement: the specific criterion is not in the opened abstract) | Figs. 5-7 |
| P-27 | Is the change from stoichiometric ZrN to nitrogen-rich phases (Zr3N4, oxynitride) excluded by composition or phase analysis when nitrogen flow is the control parameter? | ad hoc | [C-007], [C-004], [C-008] | Figs. 1-3; Conclusion |
| P-28 | Is texture claimed from theta-2theta alone, and are peak position, width and intensity ratios quantified (lattice parameter, coherence length)? | ad hoc | [C-008] (XRD and composition change with N2 ratio in ZrNx) | Fig. 2; Sec. IV |

## Part B: Reference triage

Record check: the records of all 34 references that carry a DOI were looked up with `scripts/verify_citations.py` (Crossref). All 34 match first author, year and, where the reference gives one, title (the three without title agreement flags, refs 26, 27, 32, have shortened titles). Refs 20 and 22 duplicate refs 19 and 1 respectively, so 36 list entries correspond to 34 distinct works. Ref 23 carries a corrigendum (doi:10.1016/j.tsf.2024.140574, Thin Solid Films 808, Nov 2024); its content was not opened.

### Reading list candidates (priority high or medium)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Potjan et al. 2023 | Source of a number: the 7 nm ZrN coherence length the paper says it agrees with | After the xi(0) equation | matches | none found | high |
| 26 Werthamer, Helfand, Hohenberg 1966 | Theoretical basis of the WHH comparison (Eq. 2) | Before Eq. 2 | matches | none found | high |
| 27 Helfand, Werthamer 1966 | Theoretical basis of Eq. 2 (orbital WHH) | Before Eq. 2 | matches | none found | high |
| 10 Ishii et al. 2025 | One of several supports for "ZrN ... as a dielectric or insulating layer" (refs 11-14) | Intro | matches | none found | medium (alternative-explanation source: metallic ZrN versus dielectric Zr3N4) |
| 12 Yao et al. 2023 | same | Intro | matches | none found | medium |
| 14 Ching et al. 2002 | same | Intro | matches | none found | medium |
| 11 Galiullin et al. 2024; 13 Tsai et al. 2016 | same | Intro | matches | none found | medium (11: abstract read; 13: no abstract reachable) |
| 19 Liang, Dai 2023 (and duplicate 20) | One of several supports for "elevated nitrogen partial pressure produces nitrogen-rich ZrNx films with enhanced disorder and reduced crystalline coherence" (19-22) | Sec. III | matches | none found | medium |
| 21 Patsalas, Logothetidis 2001 | same (TiN, not ZrN) | Sec. III | matches | none found | low |
| 28 May et al. 2024 | One of two supports for "lower deposition temperatures lead to more insulating behavior" | Sec. III | matches | none found | medium |
| 29 Chen et al. 2023 | same | Sec. III | matches | none found | medium (no abstract reachable) |
| 4 Draher et al. 2023; 18 Polakovic et al. 2018 | Basis of the method choice (IBAS raises Tc in TiN and NbN) | Intro; Sec. III | matches | none found | medium |
| 15 Dobrev 1982; 16 Hibbs 1984; 17 Hirsch, Varga 1980 | Support for "IBAS has been shown to enhance film densification ... compared to conventional reactive magnetron sputtering" | Intro | matches | none found | medium (no abstract reachable) |
| 5 Wallraff et al. 2004; 6 Baselmans et al. 2007 | Support for "Titanium nitride has received particular attention due to ... superconducting properties" (4-6) | Intro | matches | none found | low |
| 23 Anders 2010 | Basis of the structure-zone assignments | Sec. III | matches (text says 2009; list says 2010) | corrigendum, Nov 2024 (content not opened) | medium |

### Background, low priority

Refs 1 (duplicate of 22), 2, 3, 7, 9, 24, 25, 30, 31, 32, 33, 34, 35, 36: background or general theory; records match. Refs 30-36 are listed but not cited anywhere in the text.

### Incomplete or placeholder citations

- No placeholders such as "[ref]". Duplicate entries: refs 19 and 20 (same paper); refs 1 and 22 (same paper).
- Refs 30-36 appear in the list but are not cited in the text.
- The text cites "Anders, 200923", the list gives 2010.
- The "3D Mott VRH", "Efros-Shklovskii" and "Arrhenius" analyses of Figs. 5-7 carry no citation to the theory (Mott, Efros-Shklovskii) and none to prior VRH studies in nitrides, although refs 34 and 36 are hopping papers that are not cited.
- "ZrN exhibits its highest Tc with a well defined (111) phase ... as seen in other TMNs" cites only refs 4 and 18 (TiN and NbN) for a ZrN statement.

### Relevant work the paper does not cite

- Mott (1969), Conduction in non-crystalline materials III [C-015]: the source of the 3D VRH law, and with it the validity condition for the regime (T0 larger than T). The review expects it because the whole of Figs. 5-7 rests on it.
- Efros and Shklovskii (1975) [C-019]: source of the T^-1/2 law the paper compares against.
- Clogston (1962) [C-014]: the paramagnetic (Pauli) limit on Hc2, relevant to extrapolating an Hc2(0) of 6.4 T for a Tc near 3 K.

## Part C: Citation ids used in this review (sources opened or looked up in this run)

C-001 Potjan 2023 (ref 8); C-002 Draher 2023 (ref 4); C-003 Polakovic 2018 (ref 18); C-004 Ching 2002 (ref 14); C-005 Yao 2023 (ref 12); C-006 Galiullin 2024 (ref 11); C-007 Ishii 2025 (ref 10); C-008 Liang and Dai 2023 (ref 19); C-009 Patsalas 2001 (ref 21); C-010 May 2024 (ref 28); C-011 Wallraff 2004 (ref 5); C-012 Werthamer 1966 (ref 26); C-013 Helfand 1966 (ref 27); C-014 Clogston 1962; C-015 Mott 1969; C-016 Hibbs 1984 (ref 16); C-017 Chen 2023 (ref 29); C-018 Baselmans 2007 (ref 6); C-019 Efros and Shklovskii 1975; C-020 Dobrev 1982 (ref 15); C-021 Hirsch and Varga 1980 (ref 17); C-022 Anders 2010 (ref 23); C-023 Tsai 2016 (ref 13). Access levels and quotations are in `citations.json` and the Phase 4 files.
