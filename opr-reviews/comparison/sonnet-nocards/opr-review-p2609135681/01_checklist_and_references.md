# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards: the seven core cards (`checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md`, `statistics.md`). No technique cards installed (ablation). No user concerns (standard review, nothing stated in the request).

Techniques used in the paper, all of which count as techniques with no card: reactive dc sputtering with a neutralized nitrogen ion beam; four-probe low-temperature transport (PPMS, partly dilution refrigerator); X-ray diffraction; cross-sectional SEM and grain-width measurement; variable-range-hopping analysis of R(T); upper-critical-field extraction and fitting; Ginzburg-Landau coherence-length estimate; structure-zone classification.

Items dropped as plainly not applicable: Controls item 2 (randomization and blinding of allocation, a design feature of biomedical studies; recorded under C-CONTROLS-2 as not applicable in the close-out rather than dropped from the list). No other core item is dropped.

### Core items

| Item | Question (short form) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (or code available)? | C-AVAILABILITY 2 | fits in Figs. 4-8 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | n, Hc2(0), xi(0), T0, Tc, grain width |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Hc2(0) to xi(0); T0 |
| P-5 | Is calibration of instruments (thermometry, XRD, profilometer, SEM scale) described? | C-UNCERTAINTY 3 | all measurements |
| P-6 | Is there a control comparison in which the claimed effect should be absent? | C-CONTROLS 1 | IBAS versus no ion beam; Tc versus T0 |
| P-7 | Were steps taken against expectation bias (randomization, blinding, preset analysis)? | C-CONTROLS 2 | VRH window and fit choices |
| P-8 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | decoupling, disorder, Hc2 |
| P-9 | Is every step between raw data and plotted result described (smoothing, normalisation, fitting)? | C-PROCESSING 1 | Fig. 6 smoothing, midpoint criterion, VRH fits |
| P-10 | Are unprocessed data shown or available for headline results? | C-PROCESSING 2 | R(T), XRD |
| P-11 | Do features survive reasonable changes of processing parameters (windows, criteria)? | C-PROCESSING 3 | T0 window, Hc2 range |
| P-12 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | decoupling claim |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | VRH, decoupling, Hc2(0) |
| P-14 | Does each abstract or conclusion statement match a specific result, no more strongly? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Does any value exceed an established limit or best previous value, and is it discussed? | C-EVIDENCE 4 | Tc against earlier ZrN; Hc2 against Pauli limit; T0 values |
| P-16 | Does each quantity have one value wherever it appears? | C-CONSISTENCY 1 | power density, deposition temperature, fit windows, ranges |
| P-17 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | xi(0), orders of magnitude, T0 from slopes |
| P-18 | Do figures show what the text says, with labelled axes and scale bars? | C-CONSISTENCY 3 | Figs. 2, 5, 6, 7, 8 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 5, 6, 2 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes with uncertainties used, not only thresholds or visual trends? | C-STATISTICS 2 | Fig. 3d, Fig. 7, Fig. 8, R^2 comparisons |
| P-22 | Were analysis choices (exclusions, which samples are shown) fixed or disclosed? | C-STATISTICS 3 | Fig. 8 selection of superconducting films |
| P-23 | Is scatter in keeping with the measurement? | C-STATISTICS 4 | Figs. 4b, 5, 7 |

### Ad hoc items for techniques that matter to the headline (no card)

Benchmark sources go through verification in Phase 7 (C-ids in `citations.json`).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | VRH analysis: does the fit window satisfy the VRH conditions (fitted T0 well above the measuring temperatures, so that the hopping length exceeds the localization length), and is the T^-1/4 law distinguished from the T^-1/2 Efros-Shklovskii law and activation by a quantitative test over a wide enough temperature range (for example a log-derivative plot)? | ad hoc; benchmark: Efros and Shklovskii 1975 (C-007) for the T^-1/2 law; the T^-1/4 validity condition is a reviewer judgement, unverified | Figs. 5, 6, 7; claims C-04, C-05, C-10 |
| P-25 | Is the extracted T0 meaningful, with a localization length, density of states and a consistency check (hopping length against film thickness)? | ad hoc; unverified judgement (no source opened) | Fig. 7 |
| P-26 | Hc2 analysis: is the model comparison made with equal numbers of free parameters, does the fit cover enough of the reduced-temperature range to constrain Hc2(0), are spin-paramagnetic and spin-orbit terms (included in the WHH theory) considered, and are uncertainties given? | ad hoc; benchmark: Werthamer, Helfand and Hohenberg 1966 (C-008) | Fig. 4b; claims E-01 to E-05 |
| P-27 | Granular or columnar superconducting films: is the relation between Tc, the intergranular coupling and the normal-state resistance considered (global phase coherence depends on the coupling between grains)? | ad hoc; benchmark: Beloborodov et al. 2007 (C-006) | claims D-03, D-04 |
| P-28 | Structure: are XRD peak positions, widths, lattice parameter and instrument details reported with uncertainties, and is texture quantified (for example by rocking curve)? | ad hoc; unverified judgement (no source opened) | Fig. 2; claims B-01, B-02, B-06 |

## Part B: Reference triage

Record check: 32 references with a DOI (and ref 11 separately) were looked up with `verify_citations.py` (Crossref): all 32 match on first author, year and title (refs 26, 27: first author and year match; title compared by hand, agrees). References 20 and 22 are repeats (20 = 19, 22 = 1) and were not looked up separately. Ref 11 (Galiullin et al., Physics of Complex Systems 5, 177, 2024) was matched by a separate Crossref query (doi:10.33910/2687-153x-2024-5-4-177-186; author, year, title, volume and pages agree). Notices: reference 23 (Anders 2010) has a corrigendum on its record (doi:10.1016/j.tsf.2024.140574, Thin Solid Films, Nov. 2024; title only read, content not opened). No other notice reported.

### Reference triage table

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 Draher et al. 2023 | one of two supports for "IBAS increases Tc of NbN and TiN"; basis of the method | Intro; Results ("texture ... in NbN and TiN") | matches | none | high |
| 18 Polakovic et al. 2018 | same; basis of method | Intro; Results | matches | none | high |
| 8 Potjan et al. 2023 | comparison benchmark ("agreement with the 7 nm reported for reactively sputtered ZrN") | Results, coherence length | matches | none | high |
| 26 WHH 1966 (III); 27 Helfand-Werthamer 1966 (II) | theoretical basis of Eq. 2 | Results, Hc2 | matches | none | high |
| 19 Liang and Dai 2023 (also 20, duplicate) | sole or main support for "elevated nitrogen partial pressure produces ... enhanced disorder and reduced crystalline coherence" | Results | matches | none | high |
| 28 May et al. 2024; 29 Chen et al. 2023 | support for "lower deposition temperatures lead to more insulating behavior" | Results | matches | none | medium |
| 15 Dobrev 1982; 16 Hibbs et al. 1984; 17 Hirsch and Varga 1980 | support for "IBAS ... enhance[s] film densification ... improve[s] crystalline texture compared to conventional reactive magnetron sputtering" | Intro | matches | none | medium |
| 21 Patsalas and Logothetidis 2001; 1 and 22 Pilloud et al. 2003 | support (with 19) for disorder-driven transport evolution in nitride films | Results | matches | none | medium |
| 23 Anders 2010 | basis of the structure-zone classification | Results | matches | corrigendum 2024 (content not opened) | medium |
| 11-14 (ZrN as dielectric) | support for "ZrN ... as a dielectric or insulating layer"; refs 12 and 14 are first-principles papers on ZrN4 and Zr3N4 by title | Intro | 11, 12, 13, 14 match | none | low |
| 33-36 (hopping in ZrNx and ReSi) | cited in the reference list; no in-text citation found in the extracted text | list only | match (33-36); | none | low |

Background references, low priority, record matches and no notices: 1 (also cited as 22), 2, 3, 5, 6, 7, 9, 10, 24, 25 (Gorter-Casimir 1934, pre-DOI, not checked), 30, 31, 32. Reference 25 has no DOI and was not checked.

Incomplete or placeholder citations in the text: references 19 and 20 are the same paper (20 carries a URL); reference 22 repeats reference 1; references 30 to 36 are listed but the extracted text contains no in-text citation to them (they may be cited in the part of the text the extraction lost, but a search of the extracted text for superscripts 30 to 36 found none, apart from 28 and 29); "Anders, 2009" in the text against 2010 in the list; "Fig. 4a" and "3(a)" style inconsistencies.

Relevant work the paper does not cite: Beloborodov et al., Granular electronic systems, Rev. Mod. Phys. 79, 469 (2007) (C-006): the paper's argument about columns and boundaries is a granular-superconductor argument, and that review treats how intergranular coupling sets global phase coherence and the superconductor-insulator crossover. Reason a reader would expect it: the proposed Tc/T0 decoupling mechanism needs it.

### Reference reading list for Phase 4

Refs 4, 18, 8, 19, 28 are read (full text for 4 and 18; abstract for 8, 19, 28; ref 8's full text is paywalled). Refs 29, 15, 16, 17, 23 were reachable only as metadata; 26 as abstract.
