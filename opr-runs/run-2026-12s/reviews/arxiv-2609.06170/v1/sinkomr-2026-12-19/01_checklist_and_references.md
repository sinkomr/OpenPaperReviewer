# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS). The paper shows processed data (normalized and derived quantities, fits), so C-PROCESSING applies. No core item was dropped. P-7 (blinding, randomization) is expected to come out as not applicable for a materials-measurement paper and is answered as such in Phase 5. No user concerns (standard review).

Techniques the paper uses that matter for its headline: (1) steady-state thermoreflectance (SSTR) and TDTR determination of in-plane thermal conductivity of thin metal films on SiO2/Si; (2) four-point-probe resistivity and the Wiedemann-Franz (WF) estimate of the electronic thermal conductivity; (3) an analytic thickness-scaling model (Matthiessen/Fuchs-Sondheimer-type mean-free-path scaling) for a normalized figure of merit; (4) a series-resistance model of a Cu/Ta stack; (5) the integration claims (barrierless integration, electromigration, adhesion). Ad hoc items were written for all five.

### Core items

| Item | Question (short form; full text in the core card) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; SI |
| P-2 | Is the analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | SI pp. 6-9 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Figs 2b, 3; SI Fig. S5, Table S1 |
| P-4 | Are uncertainties carried into derived quantities (κσ, normalized FOM, κeff σeff)? | C-UNCERTAINTY 2 | Figs 2b, 3 |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | SI pp. 8-10 (γ, beam radius, four-point probe) |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | SSTR and four-point-probe results |
| P-7 | Were randomization or blinding used or stated not used? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | Figs 2b, 3; pp. 3-4 |
| P-9 | Is each processing step between raw data and plotted result described? | C-PROCESSING 1 | normalization (Fig. 2b), κσ, Ta stack (Fig. 3b), fits |
| P-10 | Are unprocessed data shown or available for the key results? | C-PROCESSING 2 | SI Figs S2, S4 only for representative films |
| P-11 | Do the features survive reasonable changes in processing choices? | C-PROCESSING 3 | fit windows, TBR inputs, Ta model |
| P-12 | Is the evidence for each tier-3 claim proportionate? | C-EVIDENCE 1 | none identified as tier 3; applied to tier-2 headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, pp. 3-4 conclusions |
| P-15 | Does any value lie beyond an established limit or far beyond the best known values? | C-EVIDENCE 4 | Fig. 2b (values > 1), Fig. S5 |
| P-16 | Are the same samples and values named alike everywhere? | C-CONSISTENCY 1 | abstract, p. 2, SI p. 5, figures |
| P-17 | Can quoted and derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Eq. 1, Fig. 2a, Ta numbers, Fig. 3b |
| P-18 | Does each figure show what the text says, with axes and units allowing a check? | C-CONSISTENCY 3 | Figs 2b, 3, caption of 3b, text on 3c |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs S2, S4, S5 |
| P-20 | Are the number of independent samples and the unit of replication stated? | C-STATISTICS 1 | all measured films |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | rankings of metals (Figs 2b, 3) |
| P-22 | Are analysis choices (exclusions, which examples shown) disclosed? | C-STATISTICS 3 | Figs S4, S5; SI p. 9 |
| P-23 | Is the scatter consistent with the stated measurement uncertainty? | C-STATISTICS 4 | Fig. 2b non-monotonic points; Fig. S5 |

### User items

None (standard review).

### Ad hoc items

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is the SSTR/TDTR sensitivity to the metal film's in-plane κ at the reported thicknesses (25 nm and up) adequate against the parameters held fixed from the literature (SiO2, Al/Ti transducer, TBR), and is the sensitivity computed at the measured κ values? | SSTR/TDTR | Braun et al., Rev. Sci. Instrum. 90 (2019) [C-004]; Islam et al., Nat. Commun. 15, 9167 (2024) [C-001] | SI pp. 7-10, Fig. S3 |
| P-25 | Are the TBR inputs for the SSTR fit independently determined, and are TDTR and SSTR κ values for the same films consistent? | SSTR/TDTR | Braun et al. [C-004] | SI Table S1, Figs S2, S4, S5 |
| P-26 | Is the claim that total κ exceeds the WF electronic κ statistically supported once the uncertainty of κ_e (from σ and thickness) is included, and is the excess of a size consistent with published phonon contributions? | WF analysis | Tong et al., Phys. Rev. B 100, 144306 (2019) [C-006]; Islam et al., Nat. Commun. [C-001] | SI Fig. S5 |
| P-27 | Does the thickness-scaling model include the scattering that dominates polycrystalline PVD films (grain-boundary scattering, surface specularity), and is it applied only to the part of κ and σ that it describes (electronic)? | size-effect model | Gall, J. Appl. Phys. 127 (2020) [C-003]; Islam et al. 2024 [C-001]; Islam et al., Adv. Funct. Mater. 36 (2026), arXiv:2505.07613 [C-005] | Eq. 1, S4-S9 |
| P-28 | Is the Cu/Ta stack combined in a way that matches the transport geometry the κσ metric is meant to describe (in-plane, current along the liner), and can Fig. 3b be reproduced from the stated inputs? | Ta liner model | unverified judgement (circuit analysis; no source needed beyond the paper's own statement that the liner "occupies an increasingly large fraction of the interconnect cross section") | SI Eqs S10-S14, Fig. 3b |
| P-29 | Are the barrierless-integration, electromigration and adhesion statements supported by direct data or by sources that address the same metal and dielectric? | integration claims | Soulié et al., J. Appl. Phys. 136 (2024) [C-002]; sources opened in Phase 4 | p. 4 |
| P-30 | Is κσ tied to a device-level criterion (RC delay, power, temperature rise, EM lifetime), and are linewidth and cross-section (not only blanket-film thickness) considered? | framework | Soulié et al. [C-002]; Gall (2020) [C-003] | pp. 2-4 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 18 references with a resolvable DOI or arXiv identifier (identifiers found by a Crossref search; only titles and authors were sent). All 18 match, with no correction or retraction reported: [3], [4], [5], [6], [7], [8], [9], [12], [14], [15], [16], [17], [18], [19], [26], [32], [37], [38]. For [15] the record carries 2025 (online) and 2026 (issue year); the paper's 2026 is the issue year.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Islam et al., Nat. Commun. 2024 | source of the Cu data; basis of the Matthiessen model; support for "precipitous rise ... near 25 nm" and for annealing degradation | pp. 1, 3; SI | matches | none found | high |
| [15] Islam et al., Adv. Funct. Mater. 2026 | source of the Ru and W data; source of the WF/Lorenz discussion; support for the SSTR method | p. 3; SI pp. 5, 11 | matches | none found | high |
| [12] Gall, J. Appl. Phys. 2016 | source of every λ_bulk number; theoretical basis of the model | p. 2 | matches | none found | high |
| [5] Soulié et al., J. Appl. Phys. 2024 | joint sole support (with [13]) for "excellent electromigration resistance" and barrierless integration | pp. 1, 4 | matches | none found | high |
| [17], [18] Leśniewska et al., IRPS 2020, 2021 | sole support for "Mo adheres well to dielectric materials ... without requiring adhesion or barrier layers" | p. 3 | match | none found | high |
| [19] Griggio et al., IRPS 2018 | sole support for the statement that Co adhesion and delamination "require further investigation" | pp. 3-4 | matches | none found | high |
| [13] Haynes, CRC Handbook, 2016 | source of melting points and cohesive energy; cited with [5] for electromigration | pp. 1, 4 | not checked (book without identifier) | not checked | medium |
| [8] Gall, J. Appl. Phys. 2020 | comparison/benchmark ("consistent with the electrical resistivity analysis of Gall") | pp. 1-2 | matches | none found | medium |
| [14] Braun et al., Rev. Sci. Instrum. 2019 | basis of the SSTR method and sensitivity formalism | pp. 3; SI | matches | none found | medium |
| [7] Perez et al., Adv. Funct. Mater. 2022; [37] Wen et al., Phys. Rev. B 2020; [38] Tong et al., Phys. Rev. B 2019 | support for a finite phonon contribution in Ir, Mo, Co | SI p. 10 | match | none found | medium |
| [22]-[25], [26]-[31], [32]-[36] | sources of model parameters and method (κ and C of SiO2, Si, Al, Ti, Ir, Mo, Co; TBR; TDTR analysis) | SI Table S1, pp. 8-9 | [26], [32] match; others not checked individually | not checked | low |
| [1], [2], [3], [6], [9], [10], [11], [16], [20], [21] | background | pp. 1, 3; SI | [3], [6], [9], [16] match; [1], [2], [10], [11] (no identifier) and [20], [21] not checked | none found | low |

Background references [1], [2], [10], [11], [20], [21] have no DOI in the list and were not checked; none looks incomplete except [33] (no venue: "Criteria for cross-plane dominated thermal transport in multilayer thin film systems during modulated laser heating. 2010.").

Check of the model-parameter sources against bulk values (calculation): the volumetric heat capacities in Table S1 (Ir 2.94, Mo 2.56, Co 3.76 MJ/m³K) agree with c_p·ρ_mass from standard handbook values (Ir 131 J/kg·K × 22.56 g/cm³ ≈ 2.96; Mo 251 × 10.2 ≈ 2.56; Co 421 × 8.9 ≈ 3.75), so those inputs are unremarkable; they were not traced to the cited sources.

**Incomplete or placeholder citations in the text.** None with a missing entry. The text states "as discussed below" for the microstructural origin of the improved κσ of annealed Ru (p. 3) and no such discussion exists. Fig. 3c is cited in support of "Ru, Mo and Cu" (p. 3) although Cu is not in panel (c).

**Relevant work not cited.** (a) "Electromigration Reliability of Barrierless Ruthenium and Molybdenum for Sub-10 nm Interconnection", ACS Appl. Electron. Mater. (2023), doi:10.1021/acsaelm.3c00070 (first author Kim et al., added in Phase 7 from the record lookup): a direct study of Ru and Mo in the barrierless/EM context that the paper's statements on Mo rest on, whose abstract says Ru and Mo "do not diffuse into SiO2" and concludes feasibility for Ru; a reader would expect it next to [5] for the Mo claims [C-009]. (b) Perez et al. [7] reports in-plane κ of epitaxial Ir of 96-122 W/m·K for 25.5-133 nm films; the paper cites [7] only for the existence of a phonon contribution and does not compare its polycrystalline Ir values (49-60 W/m·K) with it, although the comparison bears on how much of the ranking is film quality.
