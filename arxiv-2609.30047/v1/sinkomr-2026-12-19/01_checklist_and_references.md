# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, run not interactive). All seven core cards apply. Nothing is dropped, except that the instrument-calibration question (P-5) is kept only for what it can mean here: a current noise floor and the validation of simulations.

Techniques the paper uses: (T1) wafer-level I–V measurement; (T2) self-organizing-map clustering with hand aggregation of neurons into regimes; (T3) kernel-density ratio estimate of "yields" in an eight-dimensional process space, with a marginal sensitivity analysis; (T4) inverse device modelling with a 1D cloud-in-a-cell model, to assign a defect state to each regime; (T5) 2D PIC-MCC plasma simulation with a machine-learned sputter surrogate; (T6) ReaxFF molecular dynamics of Ar⁺ bombardment of a-SiOx. Ad hoc items are written for T2, T3, T4, T5 and T6, which carry the headline claims. T1 is covered by the core cards.

### Core cards

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (the 50,000 I–V curves, cluster labels, yields, simulated profiles) available, with an identifier, or is a reason for withholding given? | C-AVAILABILITY 1 | Data statement p. 30; Methods p. 19–22 |
| P-2 | Is the analysis code available, or is the analysis described closely enough to be rewritten (SOM training, regime aggregation, KDE yield, sensitivity analysis, the inverse step)? | C-AVAILABILITY 2 | Methods pp. 21–25 |
| P-3 | Does each reported quantity (yields, ⟨n_VO⟩, Eq. 1 coefficients, x(r), flux, energy, MD defect densities) carry an uncertainty and a method for it? | C-UNCERTAINTY 1 | Figs. 5–9, Eq. 1 |
| P-4 | Are uncertainties carried into derived quantities: from cluster yields to ⟨n_VO⟩, from the plasma model to x(r), from MD to defect densities? | C-UNCERTAINTY 2 | Fig. 6b, Fig. 7, Fig. 8 |
| P-5 | Is the measurement noise floor and instrument range described (current range 10⁻¹⁰–10⁻¹ A, compliance, step time), and are the simulations validated against anything measured? | C-UNCERTAINTY 3 | pp. 20–21, pp. 26–27 |
| P-6 | Is there a comparison in which the claimed effect should be absent: for example a wafer where the radial gradient is absent, a deposition where only the SiOx step is varied, or a randomized-label clustering? | C-CONTROLS 1 | Sections II B, II C, III |
| P-7 | Were analysis choices (number of regimes, which clustering method, kernel and variables) fixed before the data were seen, or chosen for interpretability after trying alternatives? | C-CONTROLS 2 | p. 21–22 |
| P-8 | For each headline interpretation (stoichiometry gradient as cause of the radial effect; oxygen vacancies as the latent descriptor; Cu coupling; ensemble integration), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Sections II B, II C, III |
| P-9 | Is every processing step between the raw I–V curves and the clusters described (interpolation, excluded window, logarithm, min–max scaling, which sweep branch, which cycle)? | C-PROCESSING 1 | pp. 21–22 |
| P-10 | Are unprocessed curves shown beside the normalized ones for the key regimes? | C-PROCESSING 2 | Fig. 4c |
| P-11 | Do the regimes survive reasonable changes of the processing and clustering choices (scaling, excluded window, SOM size and σ, number of regimes)? | C-PROCESSING 3 | pp. 21–22, Table I |
| P-12 | For the tier-3 claims (latent descriptor, Cu coupling, ensemble integration, multiscale framework), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; Sections II B, III |
| P-13 | Does more than one independent kind of measurement support each headline claim (for example, a measured composition, defect density or Cu distribution, not only simulations and I–V clustering)? | C-EVIDENCE 2 | Abstract; Section II |
| P-14 | Does each concluding statement trace to a result stated no more strongly? | C-EVIDENCE 3 | Abstract; Section IV |
| P-15 | Is any value beyond established limits (for example n_VO up to 6 nm⁻³ against the number density of Si and O sites; SiO₁.₂₅ composition) acknowledged? | C-EVIDENCE 4 | Fig. 6a, Fig. 7a |
| P-16 | Are the same quantities given the same values wherever they appear (50,000 devices vs curves; 35 eV vs 17–28 eV; x range in Fig. 8 caption; n_VO values between papers)? | C-CONSISTENCY 1 | pp. 6, 13, 14, 19, 21 |
| P-17 | Can the quoted numbers be recomputed: Eq. 1 coefficients and the 2.53 % error; ⟨n_VO⟩ from Figs. 5 and 6a; the ion-to-Si flux ratio of "about unity"? | C-CONSISTENCY 2 | Eq. 1, Fig. 6, p. 13 |
| P-18 | Does each figure show what the text says (Fig. 5 text on time and power; Fig. 4a boundary of the capacitive regime; Fig. 7 "decreases linearly")? | C-CONSISTENCY 3 | pp. 7–12 |
| P-19 | Are separate panels separate data (Fig. 6b is derived from Fig. 5; Fig. S3 from Fig. 6b)? | C-CONSISTENCY 4 | Figs. 5, 6, S3 |
| P-20 | Is the number of independent units stated and appropriate (about 50 wafers as the unit for process effects, devices on one wafer not independent)? | C-STATISTICS 1 | pp. 19–24 |
| P-21 | Are conclusions based on effect sizes with uncertainties (the sensitivity ranking in Fig. 9 is a spread across clusters, not a statistical error)? | C-STATISTICS 2 | Fig. 9 |
| P-22 | Were exclusions, hyperparameter searches and the choice among clustering methods disclosed, and how were the examples in Fig. 4c chosen? | C-STATISTICS 3 | pp. 21–22, Fig. 4c |
| P-23 | Is scatter in keeping with the method (the noise in the simulated "capacitive" curve in Fig. 4c; smooth yield curves from kernel smoothing)? | C-STATISTICS 4 | Figs. 4c, 5 |

### Ad hoc items

| Id | Question | Technique and benchmark | Applies to |
|---|---|---|---|
| P-24 | Is the number of regimes (seven) supported by a stability or validity analysis, and are the aggregated boundaries reproducible? | T2. Benchmark: von Luxburg, *Clustering Stability: An Overview* (2010), arXiv:1007.1075; Tibshirani, Walther and Hastie, gap statistic, doi:10.1111/1467-9868.00293 | p. 22 |
| P-25 | A SOM places similar vectors on neighbouring neurons by construction, and a large neighbourhood width smooths the map. Is the claim of a "continuous" state space tested against that, for example by neighbourhood-width variation or a non-topological method? | T2. Benchmark: Kohonen (1982), doi:10.1007/BF00337288 (the paper's own [52]) | Section II A, Table I |
| P-26 | Does the preprocessing keep the features that give each regime its physical label (for example, the non-zero current at V = 0 that the companion paper uses to identify the capacitive response is inside the excluded |V| < 0.1 V window)? | T2. No outside benchmark; unverified judgement | pp. 21–22 |
| P-27 | Is the yield estimate Y(x) = P_cluster(x)/P_total(x) in eight dimensions given with uncertainty, and is its effective sample size sufficient given about 50 wafers? | T3. Benchmark: Nadaraya (1964), doi:10.1137/1109020; Scott, *Multivariate Density Estimation* (2015), doi:10.1002/9781118575574 | pp. 23–24, Fig. 5 |
| P-28 | Does the marginalization in the sensitivity analysis remove confounding between r_wafer and the other variables, or can the variables co-vary across the 50 wafers? Are interactions examined? | T3. No outside benchmark; unverified judgement | Fig. 9 |
| P-29 | Is the inverse step identifiable: is n_VO determined by the I–V shape alone, with the other cluster-specific parameters held fixed, and with an uncertainty? | T4. Benchmark: Raue et al., *Structural and practical identifiability analysis…* (2009), doi:10.1093/bioinformatics/btp358 | Section II B, p. 25 |
| P-30 | Is the "latent descriptor" tested against an independent measurement of vacancy density, composition or Cu distribution? | T4. No outside benchmark; unverified judgement | Section II B, Section III |
| P-31 | Is the plasma simulation validated against a measured quantity (composition, flux, rate), run at the experimental conditions, and its known ten-fold rate error propagated to the stoichiometry? | T5. Benchmarks: Turner et al., *Simulation benchmarks for low-pressure plasmas: Capacitive discharges* (2013), doi:10.1063/1.4775084; Berg and Nyberg (2005), doi:10.1016/j.tsf.2004.10.051 (the paper's [14]) | Section II C, pp. 26–27 |
| P-32 | Is the ReaxFF description validated for sub-stoichiometric SiOx defect energetics and bonding, are protocol effects quantified, and are the MD ion energies those of the plasma simulation? | T6. Benchmarks: Nayir et al. (2019), doi:10.1021/acs.jpca.9b01481 (the paper's [86]); Fogarty et al. (2010), doi:10.1063/1.3407433 (the paper's [87]) | Section II C, pp. 28–30, SI p. 46–47 |
| P-33 | Does the forward chain match the experiment's variables: experimental pressure, O₂ fraction, power, thickness and rate versus the one simulated condition? | T5, T6. No outside benchmark; unverified judgement | pp. 12–13, 19–20, 26–27 |

Benchmarks marked "unverified judgement" have no outside source; they are matters of logic or of the paper's own consistency.

## Part B: Reference triage

Records were looked up through Crossref and arXiv in this run. The paper's reference list gives no titles and, for most entries, no DOI. For entries without a DOI I found the DOI by a Crossref bibliographic search on authors, journal, volume, page and year, and accepted it only when first author, year and volume agreed. A "matches" below therefore means the record exists as cited (first author and year agree; the list has no titles to compare). Titles were compared by hand where useful. No correction, retraction or expression-of-concern notice was found on any record checked. The records not looked up (see the last line) are marked `not checked`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Yarragolla et al., arXiv:2609.10799 | Basis of method (device-level CIC model and the parameter sets for the seven regimes); support for "interplay between deep oxygen-vacancy-related traps and shallower copper trap states" | pp. 17, 25 | matches (arXiv record, title agrees) | none | high |
| [31] Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026), doi:10.1002/adfm.77024 | Basis of method (device characterization); sole support for the Cu "pancake" morphology and for "characteristic defect-correlation scales" and the area-dependence statement | pp. 4, 17, 18, 20, 21 | matches | none | high |
| [60] Yarragolla et al., J. Appl. Phys. 131, 134304 (2022) | Basis of the CIC model | p. 25 | matches | none | medium |
| [30] Lamprecht et al., Adv. Eng. Mater. 27, 2401824 (2025; Crossref gives 2024 online) | Source of the device stack ("introduced most recently") | p. 4 | matches | none | low |
| [24] Zahari et al., J. Vac. Sci. Technol. B 37, 061203 (2019) | Prior work linking sputter parameters to I–V (the novelty claim that the causal link "remains largely unresolved [12, 23, 24]") | pp. 4, 16 | matches | none | medium |
| [12] Marquardt et al., Thin Solid Films 742, 139046 (2022); [13] Cipo et al. (2020) | Same novelty claim; [12] also cited for the sputtering gradients | pp. 3, 4, 16 | matches | none | medium |
| [34] Gul and Efeoglu, Ceram. Int. 43, 10770 (2017); [33] Wu et al., Adv. Electron. Mater. 12, e00644 (2026) | Together support "the oxygen-vacancy density is known to strongly influence the transition between regimes" | p. 11 | matches. The records are ZnO/ZnO₁₋ₓ memristors [34] and TiN/HfO₂/Pt memristors [33], not SiOx | none | medium |
| [43] Bell and Ley, Phys. Rev. B 37, 8383 (1988) | Comparison: composition-driven transition near x ≈ 1.5 | p. 16 | matches | none | medium |
| [38] Šimurka et al., Chem. Pap. 72, 2143 (2018); [39] Bhatt and Chandra, J. Micromech. Microeng. 17, 1066 (2007) | Source of the density and stress ranges used to judge the MD | p. 15 | matches | none | medium |
| [41] Strand and Shluger, Adv. Sci. 11, 2306243 (2024) | Basis for "should not be interpreted as an isolated vacancy density alone"; support for amorphous-oxide defect structure | pp. 14, 17 | matches (Crossref year 2023, online first) | none | medium |
| [44] Lefèvre et al. (2001); [45] Guzman et al. (2015); [46] Celano et al. (2014) | Support for densification regime, Cu transport, filament localization | pp. 16, 17 | matches | none | medium |
| [58] van Hattum et al., Thin Solid Films 494, 13 (2006); [59] Tomozeiu et al. (2002) | Support for "substantially lower oxygen fractions … enable strong tuning of SiOx stoichiometry and, hence, device functionality" | p. 25 | [58] matches; [59] not checked (no DOI) | none | medium |
| [40] Brusa et al.; [37] Ugwumadu et al. | Support for density and Si–Si statements | pp. 14, 15 | matches | none | low |
| [35], [36] Gao et al. | Support for "electron injection can facilitate aggregation of oxygen vacancies" | p. 13 | matches | none | low |
| [85]–[88] ReaxFF and SiO₂ preparation | Basis of method (MD) | p. 28 | matches ([85], [86], [88]); [87] not checked | none | medium |
| [79] Gergs et al. (2021) | Basis of the sputter-yield surrogate | p. 27 | matches (Crossref gives 2022 online) | none | low |

Background references (low priority), record found and matching: [1]–[4], [6], [9], [10], [14], [16], [22], [27], [29], [51], [52]. They give general context for resistive switching, sputtering and methods. None has a record that does not match or carries a notice.

Background references not checked, because the list gives no identifier and the work is a book, a conference item, a software package, a database or an old article that Crossref did not match in this run: [5], [7], [8], [11], [15], [17]–[21], [23], [25], [26], [28], [42], [47]–[50], [53]–[57], [59], [61]–[78], [80]–[84], [87], [89]–[91].

Two relevant outside sources not cited by the paper are used as benchmarks in Part A (von Luxburg; Raue et al.) and are verified in Phase 7. I do not list them as omitted work.

### Incomplete or placeholder citations in the text

- None found. All 91 numbers in the main text have list entries. [32] is cited as an arXiv preprint (arXiv:2609.10799) with a title containing "SiO$ x$" in the list (a typesetting slip).
- The main text says "A sketch illustrating the device design and sensitivity (across scales) in shown in Figure 2" (p. 4), repeating the previous sentence; cosmetic.
- Section references: the Methods (p. 26) say "As discussed in Section III, this process step is most influential"; the sensitivity analysis, not the Discussion, gives that result. Cosmetic.

### Reading list for Phase 4

High priority: [31], [32]. Added because the main outside support for a headline or tier-3 claim: none beyond these. Medium references that can be reached: [24] (abstract), [34] and [33] (abstract or metadata). Publisher pages for most references are not reachable from this session's network, so only [32] can be read in full (arXiv); [31] and the others can be read at the level of the Crossref abstract or the record.
