# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (automated standard review). Core cards from `references/checklists/INDEX.md` were applied. Dropped as not applying: C-EVIDENCE item 1 (no tier-3 claim in this paper) and C-CONTROLS item 2 (randomization and blinding of an experimenter: not a meaningful design element for a deterministic materials measurement; the relevant protection against bias here is the pre-specification of the analysis, covered by P-22). Techniques used by the paper: spark plasma sintering, SEM image analysis of grain size, XRD/Rietveld, Archimedes density, laser-flash diffusivity, Neumann-Kopp heat capacity (with DSC/LFA check), Van der Pauw resistivity, Wiedemann-Franz decomposition, Drude mean-free-path estimate, linear regression and Spearman correlation. Ad hoc items were written for the four techniques the headline claims rest on: laser flash (with Cp), Wiedemann-Franz, mean-free-path/grain-boundary argument (two items). None was written for SPS or XRD, whose results are only used to establish that the series exists.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (diffusivity, resistivity, grain-size distributions, XRD) available, and does the paper say where? | C-AVAILABILITY 1 | all; no statement in the paper |
| P-2 | Is the analysis (Cp fit, κ, WF split, Drude estimate, regression) described well enough to be repeated? | C-AVAILABILITY 2 | Eqs. 1-3, pp. 8-10, 18 |
| P-3 | Does each reported quantity (grain size, density, D, κ, ρ, κe, κph, Cp) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Table 1; Figs. 3-6; Fig. S1 |
| P-4 | Are uncertainties carried into derived quantities (κ from D·ρ·Cp; κph from κ − κe; the 58-68% fraction), including the uncertainty of the Neumann-Kopp Cp and of the Lorenz number? | C-UNCERTAINTY 2 | pp. 9-10, 17-19 |
| P-5 | Is the calibration of each instrument described (LFA reference, thickness measurement, Van der Pauw geometry, DSC sapphire run)? | C-UNCERTAINTY 3 | pp. 8-10 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there? For a null result, is there a positive control showing the measurement could detect an effect of the expected size? | C-CONTROLS 1 | the whole null-result design |
| P-7 | For each headline interpretation (intrinsic disorder controls transport), is every ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | pp. 17-21 |
| P-8 | Is each step between raw data and plotted result described (Cp quadratic fit, κ calculation, regression, error-bar derivation)? | C-PROCESSING 1 | pp. 8-10, 14 |
| P-9 | Is the unprocessed data (individual flashes, raw Van der Pauw voltages, individual grain measurements) shown or available? | C-PROCESSING 2 | Figs. 4-6; Table 1 |
| P-10 | Do the features a claim rests on survive reasonable changes in processing choices (Cp source, Lorenz number, temperature chosen for "room temperature")? | C-PROCESSING 3 | pp. 14, 17-19; Fig. 6b |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | κ vs D vs ρ; mfp argument |
| P-12 | Does each conclusion in the abstract and the last section correspond to a specific result, stated no more strongly than it? | C-EVIDENCE 3 | abstract; pp. 21-22 |
| P-13 | Does any value lie beyond established limits or far from values reported for similar materials, and is it discussed? (Candidates: resistivity of 150-180 µΩ cm with a mean free path below the lattice parameter; the 34% difference from an earlier specimen of the same nominal processing.) | C-EVIDENCE 4 | Fig. 6; p. 18 |
| P-14 | Are the same samples and values given consistently in abstract, text, tables, figures, supplement and preprint listing? | C-CONSISTENCY 1 | Table 1; Figs. 4-6; abstract vs p. 21 |
| P-15 | Can the quoted statistics and derived numbers be recomputed from the values given (κ = Dρ Cp; κe = LT/ρ; fractions; le; Spearman p)? | C-CONSISTENCY 2 | Eqs. 1-3; Table S1 |
| P-16 | Does each figure show what the text says, with axes, units, error bars explained? | C-CONSISTENCY 3 | Figs. 3-6; Fig. S1 |
| P-17 | Where figures present separate measurements, do they show different data? Do the data of one figure coincide with data shown elsewhere (including in the cited earlier work)? | C-CONSISTENCY 4 | Figs. 4-5; ref. [10] |
| P-18 | Is the number of independent specimens per condition stated and used correctly as the unit of replication? | C-STATISTICS 1 | p. 9; Table S1 |
| P-19 | Are conclusions based on effect sizes with uncertainties, and not only on whether a threshold was passed? Can the experiment bound the effect it reports as absent? | C-STATISTICS 2 | pp. 15-16, 21 |
| P-20 | Were analysis choices (temperatures analysed, "room-temperature" definition, exclusion of points) fixed in advance or disclosed? | C-STATISTICS 3 | Table S1; Fig. 6 |
| P-21 | Is the scatter what the measurement should give: error bars not narrower than specimen-to-specimen differences, not wider than the data allow? | C-STATISTICS 4 | Fig. 4-6 error bars |
| P-22 | (Statistics, tied to P-20.) Were the regression tests at six temperatures treated as independent, and was multiplicity addressed? | C-STATISTICS 3 | Table S1 |
| P-23 | Does laser-flash practice match the standard: specimen thickness measured and given, pulse-width/heat-loss correction identified, coating, repeatability and accuracy stated? (ad hoc, benchmark: Parker et al. 1961, C-007 for the method; the ASTM E1461 standard itself cited by the paper was not opened) | ad hoc: laser flash | p. 9 |
| P-24 | Is the heat capacity used in κ validated against measurement with a stated uncertainty, and how much does the choice change κ and the electron fraction? (benchmark: NIST-JANAF tables, the paper's ref. [25], not opened: unverified judgement) | ad hoc: Neumann-Kopp Cp | pp. 8-9, 14; Fig. 3; Fig. S1 |
| P-25 | Is the Lorenz number justified for this alloy, and what is the effect of a deviation on κe and κph? (benchmark: Kim et al. 2015, C-008, which reports deviations of the Lorenz number from 2.44 × 10⁻⁸ W Ω K⁻² for non-degenerate and scattering-dependent cases) | ad hoc: Wiedemann-Franz | p. 10, 19 |
| P-26 | Is the carrier density behind the Drude mean free path measured or assumed, and is the semiclassical picture valid at that resistivity (mean free path near the lattice spacing, Ioffe-Regel limit)? (benchmark: Gunnarsson, Calandra and Han 2003, C-009) | ad hoc: Drude / mean free path | p. 18-19 |
| P-27 | Is the size of the grain-boundary effect expected at 9-29 µm estimated (thermal boundary resistance), so that the null result can be read as informative or not? (benchmark: Swartz and Pohl 1989, C-010, abstract read in Phase 7; values used in B-05 are assumptions) | ad hoc: grain-boundary resistance | pp. 2-3, 19-21 |

## Part B: Reference triage

Record lookup: 24 references with an identifier (DOI or arXiv id; ids found by title search where the paper gave none) were run through `verify_citations.py` on a list of the paper's references. All 24 records match the reference text (first author, year and title agree). Ref. [22] has an erratum on its record (doi:10.1016/j.actamat.2024.120309); it is background only. Refs. [24] (GIMP software) and [25] (a book without DOI) were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Sarikhani et al., Grain growth kinetics, arXiv:2604.08961 | Source of the specimens' microstructure and of the claim that elemental distributions are homogeneous for all densification temperatures | p. 3 (grain growth established), p. 13 ("Our previous study confirmed...") | matches | none found | high |
| [10] Sarikhani et al., J. Eur. Ceram. Soc. 46, 118347 | Same composition and processing; thermophysical properties already reported; origin of the S1950 comparison; Neumann-Kopp method | p. 3, p. 4, p. 12 | matches (arXiv preprint 2510.13130 read as the open copy) | none found | high |
| [26] Rost et al., Acta Mater. 196, 231 | Comparison benchmark for the electron mean free path "similar to another report for a high entropy carbide" | p. 19 | matches | none found | medium |
| [12], [13] Schwind et al.; Brune et al. | Basis for Lorenz-number choice; "emphasizing the roles of chemical disorder, defect chemistry, and electronic contributions" | p. 2, p. 10 | match | none found | medium |
| [25] Chase, NIST-JANAF | Source of the Cp numbers for TaC and the elements | p. 8 | book, not checked | not checked | medium |
| [15], [16] Gheribi and Chartrand; Schrade et al. | Support for "reducing grain size can reduce thermal conductivity through increased boundary scattering" | p. 3 | match | none found | medium |
| [17], [18] Slack; AlShaikhi and Srivastava | Grain-boundary scattering depends on mean free paths | p. 3 | match | none found | low |

Background, low priority, records match: [1]-[8], [11], [14], [19]-[23] (all record-matched; [22] has an erratum notice on its record). [24] not checked.

Incomplete or placeholder citations in the text: none found. A typographical capital in "Vacancy fraction of 0.13" (p. 5) is cosmetic. The reference to the supplementary material (Fig. S1, Table S1) resolves.

Relevant work the paper does not cite, where a specific source can be named: Swartz and Pohl, Thermal boundary resistance, Rev. Mod. Phys. 61, 605 (1989) (doi:10.1103/RevModPhys.61.605), which a reader would expect when the argument depends on how large a grain-boundary effect is at 10-30 µm (checklist P-27); Gunnarsson, Calandra and Han, Rev. Mod. Phys. 75, 1085 (2003) (doi:10.1103/RevModPhys.75.1085), for the validity of a mean-free-path argument at resistivities near saturation (P-26).
