# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (I–V curves, wafer maps, cluster labels, process parameters) available, and where? | C-AVAILABILITY 1 | Data availability, p. 30 |
| P-2 | Is the analysis code (SOM, regime aggregation, KDE yields, CIC, PIC-MCC, MD analysis) available, or described in enough detail to rewrite? | C-AVAILABILITY 2 | Sec. V, pp. 19–30 |
| P-3 | Does each reported quantity carry an uncertainty (yields, ⟨n_VO⟩, Eq. 1 coefficients, deviations, MD densities)? | C-UNCERTAINTY 1 | Figs. 5, 6, 8, 9; Eq. 1 |
| P-4 | Are uncertainties carried from yields and CIC parameter sets into ⟨n_VO⟩ and the forward–reverse comparison? | C-UNCERTAINTY 2 | Fig. 6b, Sec. II C |
| P-5 | Is the electrical measurement described, including protocol differences that enter as covariates? | C-UNCERTAINTY 3 | p. 20 |
| P-6 | Is there a comparison in which the claimed process–function link should be absent (e.g., a parameter that should not matter, or wafers of known uniform thickness)? | C-CONTROLS 1 | Sec. II B, Fig. 9 |
| P-7 | Were analysis choices (regime aggregation, CIC parameter sets) fixed independently of the expected outcome? | C-CONTROLS 2 | p. 22; [32] |
| P-8 | Is each ordinary alternative to the plasma-gradient interpretation (thickness and Cu-loading non-uniformity, O− bombardment, measurement drift, unrecorded variables) tested by measurement? | C-CONTROLS 3 | Secs. II B–C, III |
| P-9 | Is each step from raw I–V to cluster label described with parameters (interpolation, exclusion window, log, min-max)? | C-PROCESSING 1 | p. 21 |
| P-10 | Are unprocessed data shown alongside processed (absolute currents, raw wafer maps)? | C-PROCESSING 2 | Fig. 4c, Fig. S2 |
| P-11 | Do the features survive reasonable changes in processing (normalization, SOM size, number of regimes, KDE bandwidths, smoothing of MD maps)? | C-PROCESSING 3 | Tables I–II, p. 30 |
| P-12 | Is the evidence proportional to the claims (framework "established", "shift the perspective")? | C-EVIDENCE 1 | Abstract, Conclusion |
| P-13 | Does more than one independent kind of measurement support each headline claim (e.g., composition or thickness measured across the wafer)? | C-EVIDENCE 2 | Secs. II B–C |
| P-14 | Does each abstract/conclusion sentence correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. IV |
| P-15 | Does any value lie beyond established limits without comment? | C-EVIDENCE 4 | Figs. 7, 8 |
| P-16 | Are the same samples, values and units used throughout (device counts, x range, gas ratio, energies)? | C-CONSISTENCY 1 | Throughout |
| P-17 | Can quoted numbers be recomputed (Eq. 1, 5√n_data, ⟨n_VO⟩ from yields, MD cell density)? | C-CONSISTENCY 2 | pp. 9, 10, 22, 28 |
| P-18 | Does each figure show what the text says (Fig. 5 trends, Fig. 6b onsets, Fig. 8 caption)? | C-CONSISTENCY 3 | Figs. 5–9 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4c, S2 |
| P-20 | Is the number of independent units (wafers, not devices) stated for each result, with the unit named? | C-STATISTICS 1 | Figs. 5, 6b, 9 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 5, 9 |
| P-22 | Are the analysis choices disclosed (rejected clustering methods, how 200 example curves and example wafers were chosen, aggregation)? | C-STATISTICS 3 | pp. 21–22, Fig. S2 |
| P-23 | Is the scatter consistent with the measurement (e.g., smooth yield surfaces from ~50 wafers)? | C-STATISTICS 4 | Fig. 5, Fig. 6b |

None of the core items was dropped: every card applies to this paper.

### Ad hoc items

Techniques used that matter to the headline: self-organizing-map clustering of I–V curves; kernel-density yield estimation on observational (non-designed) process data; regime-wise "inverse" parameterization of a 1D cloud-in-a-cell device model; 2D PIC-MCC plasma simulation with surface model; reactive (ReaxFF) MD of ion bombardment. Items were written for all five.

| Item | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Is the cluster structure (number of regimes, continuity) tested against a null or with a stability measure (e.g., resampling, SOM on synthetic discrete classes), given that a SOM imposes topological smoothness? | ad hoc | C-005 (Kohonen 1990), unverified judgement | Sec. II A, p. 22 |
| P-25 | For data with wafer-level structure, were cross-validation folds grouped by wafer (or date), so that within-wafer correlation does not leak between folds? | ad hoc | C-006 (Roberts et al. 2017), abstract read in Phase 7 | pp. 22, 24 |
| P-26 | Is the inverse step identifiable: are the per-regime model parameters unique, fitted with a stated objective, and given uncertainties? | ad hoc | C-001 ([32] states its own sets were "chosen"), judgement | pp. 9, 25–26 |
| P-27 | Is the plasma/surface model validated against measured deposition-rate and composition profiles across the wafer, and run at more than one power? | ad hoc | C-007 (Berg & Nyberg 2005), unverified judgement | pp. 11–13, 26–27 |
| P-28 | Does the MD use the ion energies and fluxes the plasma model predicts, with replicas to estimate statistical scatter, and are energetic O− ions considered? | ad hoc | C-004 (Mráz & Schneider 2006, O− energies at target potential) | pp. 13, 28–29 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Yarragolla et al., arXiv:2609.10799 | Basis of the method: CIC model and the per-regime parameter sets behind Fig. 6a and Eq. 1 | pp. 5, 17, 25 | matches | none found | high |
| [31] Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026) | Sole support for Cu pancake morphology and for weak area dependence; fabrication details | pp. 4, 17, 18, 20, 21 | matches (doi:10.1002/adfm.77024; title "Mimicking Silent Synapse Recruitment…") | none found | high |
| [60] Yarragolla et al., J. Appl. Phys. 131, 134304 (2022) | Basis of the CIC framework | p. 25 | matches | none found | medium |
| [30] Lamprecht et al., Adv. Eng. Mater. 27, 2401824 (2025) | Introduces the device stack; background to thickness effects | p. 4 | matches | none found | medium (relevant to alternative explanations) |
| [33] Wu et al., Adv. Electron. Mater. 12, e00644 (2026) | Support that V_O density drives regime transitions | p. 11 | matches | none found | medium |
| [34] Gul & Efeoglu, Ceram. Int. 43, 10770 (2017) | Same | p. 11 | matches | none found | medium |
| [38] Šimurka et al., Chem. Pap. 72, 2143 (2018) | Benchmark for density and stress | p. 15 | matches | none found | medium |
| [39] Bhatt & Chandra, J. Micromech. Microeng. 17, 1066 (2007) | Benchmark for stress | p. 15 | matches | none found | medium |
| [43] Bell & Ley, Phys. Rev. B 37, 8383 (1988) | Comparison for the x ≈ 1.5 transition | p. 16 | matches | none found | medium |
| [45] Guzman et al., J. Appl. Phys. 117, 195702 (2015) | Support for Cu transport depending on SiO2 structure | p. 17 | matches | none found | medium |
| [58] van Hattum et al., Thin Solid Films 494, 13 (2006) | Support that low O2 fractions tune stoichiometry | p. 25 | matches | none found | medium |
| [59] Tomozeiu et al., J. Optoelectron. Adv. Mater. 4, 513 (2002) | Same | p. 25 | not checked (no identifier; a Crossref search returned a different paper by the same group) | not checked | medium |
| [14] Berg & Nyberg, Thin Solid Films 476, 215 (2005) | Basis of the surface-coverage model; gradients in reactive sputtering | pp. 4, 16, 27 | matches | none found | medium |
| [86] Nayir et al., J. Phys. Chem. A 123, 4303 (2019) | ReaxFF potential for Si/SiO2 defects | pp. 28–29 | matches | none found | medium |
| [79] Gergs et al., J. Vac. Sci. Technol. B 40, 012802 | ML sputtering surrogate | p. 27 | matches | none found | medium |
| [37], [40], [41], [44] | Support for statements on SiOx network structure | pp. 14–17 | matches | none found | medium |
| [35], [36] | Electron injection and V_O aggregation | p. 13 | matches | none found | low |

Background, low priority: [1]–[13], [15]–[29], [42], [46]–[57], [61]–[78], [80]–[91]. Records checked by DOI lookup for [4], [5], [6], [9] (Crossref search), [10], [12], [24], [46], [52], [88]: all match. [12] matches by volume and article number; its title concerns niobium-nitride films, which is consistent with its use as general background on deposition–property correlation. The others carry no identifier in the paper and were not checked. No notices found on any reference checked.

### Incomplete or placeholder citations

- [53] MiniSom (2018) and [69], [70] (LXCat databases) have no identifier or URL beyond a database name; acceptable for software/data but not checkable.
- [16], [22], [27], [29], [30], [51], [88] carry "eprint:" URLs that are publisher landing pages, not preprints: cosmetic.
- p. 26: "As discussed in Section III, this process step is most influential" — an internal cross-reference to an argument not found in Sec. III (Q-23).

### Relevant work not cited

- Energetic negative oxygen ions in reactive magnetron sputtering, accelerated by the target potential, are a recognised source of substrate bombardment and of position-dependent damage in sputtered oxides. Mráz & Schneider, J. Appl. Phys. 100, 023503 (2006) (C-004) report O− populations "with energies corresponding to the target potential". The paper simulates O− (p. 26) but does not report its flux or energy at the substrate. A reader would expect this channel to be discussed next to the Ar+ results.

## Reading list for Phase 4 (provisional)

High: [32], [31]. Medium and relevant to the headline mechanism: [30] (thickness dependence in the same stack, as an alternative). Added by this review: Mráz & Schneider 2006 (C-004).
