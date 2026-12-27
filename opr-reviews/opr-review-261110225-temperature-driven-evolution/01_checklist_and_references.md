# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

- Core (all): `plugin/skills/open-paper-reviewer/references/checklists/core/availability.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/uncertainty.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/controls.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/processing.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/evidence.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/consistency.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/statistics.md`.
- T-SPIN-RESONANCE `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/spin-resonance.md` (FMR g-factor, damping, anisotropy).
- T-MAGNETOMETRY `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/magnetometry.md` (VSM M(T), M(H), Ms used for KU).
- T-CRYSTAL-GROWTH `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/crystal-growth.md` (CVT single crystal; homogeneity and single-grain questions bear on the second mode).
- T-COMPOSITION-ANALYSIS `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/composition-analysis.md` (Co level stated, taken from another study's EDS).
- CL-PHASE-TRANSITIONS `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/phase-transitions.md` (TC assigned; T* "crossover" vs transition).
- T-MODEL-FITTING `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/model-fitting.md` (lineshape fits, two-component fits, Kittel fits with correlated parameters).
- T-REPRODUCIBILITY-ACROSS-SAMPLES `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/reproducibility-across-samples.md` (one crystal; comparison with other laboratories' damping values).

Considered and not selected: T-LOW-NOISE-ELECTRONICS (lock-in detection is routine here and no claim rests on phase, harmonics or noise floor); T-SAMPLE-ENVIRONMENT (no claim rests on sweep-direction hysteresis or FC/ZFC); T-ANALYTICAL-EM (EDS was done in ref. 15, not in this paper; covered by T-COMPOSITION-ANALYSIS); T-VAN-DER-WAALS (bulk crystal, not thin layers or stacks).

Techniques without a card: none that matter to the headline (broadband CPW FMR is covered by T-SPIN-RESONANCE). No ad hoc items.

### Items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-5 available, with a data-availability statement? | C-AVAILABILITY 1 | all results |
| P-2 | Is the analysis (fit windows, frequency ranges per temperature, fixed/free parameters) described well enough to repeat? | C-AVAILABILITY 2; C-PROCESSING 1 | Figs. 2, 4, 5 |
| P-3 | Does every reported quantity (g_eff, α, 4πMeff, KU, ΔH0, TC) carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Figs. 2, 5, S2, S4 |
| P-4 | Are uncertainties carried into derived quantities (KU from Ms and Meff; α from slope and g)? | C-UNCERTAINTY 2 | Fig. 5(b,d), S2 |
| P-5 | Is the field axis and frequency calibrated (g-factor standard or field calibration)? | C-UNCERTAINTY 3; T-SPIN-RESONANCE 1 | g_eff |
| P-6 | Is there a control showing the second mode is a property of the sample, not of the CPW, mounting, or a sample artefact (e.g. a second crystal, a different mounting, a reference film)? | C-CONTROLS 1 | H-4, H-8 |
| P-7 | Are ordinary alternatives to the second mode (magnetostatic or edge modes in a bulk crystal, standing spin waves, eddy-current/skin-depth effects, inhomogeneous Co or stacking disorder, misoriented grains) tested by measurement and not only argued? | C-CONTROLS 3 | H-4, H-7, H-8 |
| P-8 | Do processing choices (normalization and interpolation of the map, fit windows) create or move the features claimed? | C-PROCESSING 3 | Fig. 3(a), 4 |
| P-9 | Are raw spectra shown for the key results? | C-PROCESSING 2 | Figs. 3, S3 |
| P-10 | Does more than one independent technique support the "dynamical crossover" (e.g. magnetometry along other axes, susceptibility, specific heat, transport)? | C-EVIDENCE 2 | H-6, H-7 |
| P-11 | Do abstract and conclusions match the scope of the body (e.g. "persists to 25 K", "two-mode", "genuine dynamical excitation")? | C-EVIDENCE 3 | H-4, H-8, H-12 |
| P-12 | Are any values beyond established limits (g < 2 in an Fe/Co metal, α ≈ 0.15–0.19) acknowledged and accounted for? | C-EVIDENCE 4 | Fig. 5(a,b) |
| P-13 | Does each quantity have the same value and units across abstract, text, figures and SI? | C-CONSISTENCY 1 | 4πMeff, α, S5 values |
| P-14 | Can derived numbers be recomputed from the values given (KU, α from slope, Kittel consistency)? | C-CONSISTENCY 2 | Figs. 2, 5, S2 |
| P-15 | Do figures show what the text says (frequency of Fig. 4 stated, error bars present, axis labels)? | C-CONSISTENCY 3 | Figs. 3(b), 4, S4, S5 |
| P-16 | Are separately labelled panels different data (Fig. 3(a) vs S3, Fig. 2 vs Fig. 4 at 300 K)? | C-CONSISTENCY 4 | Figs. 3, S3, 2, 4 |
| P-17 | How many independent samples carry each result, and is the "reproducible over thermal cycles" statement backed by data? | C-STATISTICS 1; T-REPRODUCIBILITY 1, 2 | all |
| P-18 | Are analysis choices (which frequencies enter the linewidth fit; which spectra shown) disclosed? | C-STATISTICS 3 | Fig. 2(d), 5 |
| P-19 | Is the scatter consistent with the stated error bars (Fig. 5(b) "error bars smaller than symbol")? | C-STATISTICS 4 | Fig. 5(b), 2(d) |
| P-20 | Are microwave power, modulation amplitude and frequency stated, and is modulation small compared with linewidth, with no saturation? | T-SPIN-RESONANCE 2 | all spectra |
| P-21 | Is the lineshape appropriate for a conducting bulk sample (Dysonian / mixed), and is ΔH defined (FWHM vs peak-to-peak)? | T-SPIN-RESONANCE 4 | Eq. 2, Fig. 2(b) |
| P-22 | Over what frequency and field range was the Kittel relation fitted, with which parameters free, and are g, Meff shown not to depend on the fitting range (and are g and Meff separately determined)? | T-SPIN-RESONANCE 5; T-MODEL-FITTING 2 | Fig. 2(c), 5(a,c,d) |
| P-23 | Is damping taken from a broad frequency range, and are inhomogeneous, two-magnon, radiative and eddy-current contributions separated? | T-SPIN-RESONANCE 6 | Fig. 2(d), 5(b) |
| P-24 | Are sample dimensions, orientation, mounting and normalization to emu/cm3 (density, mass) given? | T-MAGNETOMETRY 1, 5 | Ms, KU |
| P-25 | Are sample shape and demagnetizing effects stated where the internal field matters (in-plane M(T) at 200 Oe; Kittel thin-film geometry for a bulk crystal)? | T-MAGNETOMETRY 6 | Fig. 1(b), Eq. 3 |
| P-26 | Is the definition and measuring field for TC stated? | T-MAGNETOMETRY 7 | Fig. 1(b) |
| P-27 | Was the composition of the measured crystal itself measured, and its homogeneity and single-grain character shown? | T-CRYSTAL-GROWTH 5, 6, 7, 8; T-COMPOSITION-ANALYSIS 1, 6 | sample; H-4 alternatives |
| P-28 | Could residues of the transport agent or minority phases contribute a resonance? | T-CRYSTAL-GROWTH 3, 4 | H-4 |
| P-29 | Is T* a transition or a crossover, and is there a bulk thermodynamic signature? | CL-PHASE-TRANSITIONS 2, 3 | H-6, H-7 |
| P-30 | Is the width/onset of the T* feature intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | H-4 |
| P-31 | Is the number of fitted components justified (two vs more), and was a model comparison made? | T-MODEL-FITTING 1, 5 | Fig. 4(a), 3(b) |
| P-32 | Are residuals shown for lineshape and Kittel fits? | T-MODEL-FITTING 4 | Fig. 2, 4(a) |
| P-33 | How were fitted uncertainties obtained (covariance, window shifts)? | T-MODEL-FITTING 7 | Figs. 4, 5 |
| P-34 | When comparing α with values from other laboratories, is the comparison like-for-like (bulk vs film, geometry, extraction method)? | T-REPRODUCIBILITY 6 | H-10 |

Dropped card items: C-CONTROLS 2 (blinding; not customary in this field — noted, no verdict effect); C-STATISTICS 2 (no significance testing used); T-SPIN-RESONANCE 3, 7, 8 (no spin counting, spin pumping or voltages); T-MAGNETOMETRY 2, 3, 4 (bulk ferromagnet, moment far above background and contamination levels); T-CRYSTAL-GROWTH 2 (no solid-state reaction); T-COMPOSITION-ANALYSIS 2-5, 7 (no ICP/EPMA/light-element claims); CL-PHASE-TRANSITIONS 1, 4, 5, 6 (no order parameter, order, exponents or QCP claimed); T-MODEL-FITTING 3, 6, 8 (folded into P-22/P-33; resolution not limiting); T-REPRODUCIBILITY 3, 4, 5, 7.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 38 references with DOIs found via Crossref (ref. 19 has no DOI; its record was not checked). Result: 38 matches; no corrections, expressions of concern or retractions reported. Titles reported by the script as "not found in the reference text" were compared by hand (MathML/subscript formatting differences only).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] May et al., PRMaterials 4, 074008 (2020) | Source of the sample's growth recipe, batch and Co content (EDS); source for easy-plane anisotropy at x≈0.28, TC enhancement, suppressed 120 K anomaly, Co site preference and stacking | pp. 3, 4, 6, 10 | matches (doi:10.1103/physrevmaterials.4.074008) | none | high |
| [8] Alahmed et al., 2D Mater. 8, 045030 (2021) | Benchmark: damping of bulk Fe5GeTe2 (0.035 at 300 K, 0.007 low T); Fe-site complexity | pp. 2, 15 | matches | none | high |
| [25] Shaw et al., J. Appl. Phys. 114, 243906 (2013) | Basis of the g–Meff correlation caveat; "typical g ≈ 2.1 for 3d metals" | pp. 8, 13 | matches | none | high |
| [16] Sampaio et al., Nano Lett. 25, 14341 (2025) | Sole support for statements about Co-doped F5GT static magnetization and the easy-plane state | p. 3 | matches | none | high (sole support of cited statements) |
| [18] Tian et al., APL 116, 202402 (2020) | One of two supports for TC enhancement by Co | p. 6 | matches | none | medium |
| [6] May et al., ACS Nano 13, 4436 (2019) | Source of 310 K TC for undoped F5GT; easy-plane sign convention; three Fe sites | pp. 2, 6, 8, 16 | matches | none | medium |
| [22] Kalarickal et al., JAP 99, 093909 (2006) | Basis of Eq. 4 and ΔH0 interpretation | p. 8 | matches | none | medium |
| [21] Harder et al., PRB 84, 054423 (2011) | Basis of the lineshape Eq. 2 | p. 8 | matches | none | low (method background) |
| [29] Jiang et al., PRB 113, 184437 (2026) | Cited for g_eff values / SOC explanation | pp. 13, 14 | matches (doi:10.1103/2m8k-qvrz) | none | medium |
| [30] Wu et al., APL 123, 192403 (2023) | Cited for damping comparison with other vdW systems | p. 15 | matches | none | medium |
| [31] Shen et al., JMMM 528, 167772 (2021) | Cited for damping comparison; relevant to multimode FMR | p. 15 | matches | none | low |
| [32]-[37] permalloy, CoFeB, Cr2Ge2Te6 damping values | Comparison benchmarks | p. 15 | all match | none | low |
| [27], [28] McMichael 2003; Dąbrowski 2021 | Named alternatives for multiple modes | p. 10 | match | none | low |
| [39] Ni et al., Adv. Mater. (2026) | Cited for magnetic energy landscape and low-T reconstruction | p. 16 | matches | none | low |

Background, low priority: [1]-[5], [7], [9]-[14], [17], [19], [20], [23], [24], [26], [38]. All with identifiers match; [19] (Landau-Lifshitz 1935) not checked (no DOI; Crossref returns only a later reprint).

### Incomplete or placeholder citations

None found. All bracketed citations [1]-[39] have entries. The SI cites none.

### Relevant work not cited

- Tian et al. [18] is cited, but its abstract's TC values (parent 276 K, x = 0.20: 337 K) are not used. No further specific uncited work is listed; a search of arXiv for FMR on Co-substituted Fe5GeTe2 returned no prior FMR study of this compound (search, not a proof of absence).
