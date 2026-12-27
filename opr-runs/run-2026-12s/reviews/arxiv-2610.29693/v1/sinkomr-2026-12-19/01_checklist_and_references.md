# Phase 1: Checklist and reference triage

Standard review; no user concerns (intake not asked, run automated).

## Part A: Checklist

Techniques the paper uses: (1) laser-ultrasonic ZGV measurement of f_ZGV(α) and through-thickness c_L; (2) XRD/EBSD texture and ODF-based homogenization (Voigt, Reuss, Hill, FE with KUBC/SUBC) and a dispersion calculation; (3) recovery annealing with a dislocation-contribution interpretation (Granato–Lücke type estimate); (4) a linearised identifiability (SVD sensitivity) analysis. Ad hoc items were written for all four; the XRD/EBSD texture measurement itself got no ad hoc item because the paper gives no detail on it, which is covered by P-9 and P-2. No core-card item was dropped; items that do not apply are answered "not applicable" in Phase 5.

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier? | C-AVAILABILITY 1 | Data availability, p. 11 |
| P-2 | Is code available or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | FE model (App. A), identifiability (App. B), ZGV extraction |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Figs. 5, 7, 9–11, Table 2, Eqs. 2–3 values |
| P-4 | Are uncertainties carried into derived quantities (c_T, L, Δc, rank)? | C-UNCERTAINTY 2 | Sec. 4.3, Sec. 4.4 |
| P-5 | Is calibration of instruments and of thickness/density described? | C-UNCERTAINTY 3 | Sec. 2.1–2.2 |
| P-6 | Is there a control comparison for each main result? | C-CONTROLS 1 | Si wafer; RX annealing control |
| P-7 | Were expectation-protection steps (blinding, randomisation, fixed analysis) used or declared? | C-CONTROLS 2 | Choice of XRD vs EBSD ODF; choice of time window |
| P-8 | Is each headline interpretation's alternative tested by a measurement? | C-CONTROLS 3 | Dislocation interpretation of the FH shift |
| P-9 | Is every processing step from raw signal to plotted frequency described? | C-PROCESSING 1 | Peak extraction, ODF reconstruction, c_L, isotropic velocities |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 4 spectra, Zenodo archive |
| P-11 | Do the features claimed survive reasonable changes to processing choices? | C-PROCESSING 3 | Time window, mesh/extrapolation, ODF source |
| P-12 | Is evidence strong enough for each tier-3 claim? | C-EVIDENCE 1 | No tier-3 claims set; applied to the tier-2 dislocation interpretation |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | f_ZGV and c_L for the FH shift; Table 2 |
| P-14 | Is each conclusion no stronger than the result it rests on? | C-EVIDENCE 3 | Abstract and Sec. 5 |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | c_L, f·h, dislocation densities, L |
| P-16 | Are the same samples and values stated consistently everywhere? | C-CONSISTENCY 1 | FH/RX, annealed samples, Δc values, Fig. 7 vs Fig. 10 |
| P-17 | Can quoted numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | 0.7 %/5 %, 0.3 %, L_T, L_L, Δc_T |
| P-18 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 3, 5, 7, 10, 11 |
| P-19 | Do separate measurements show separate data (no repeated traces)? | C-CONSISTENCY 4 | Fig. 5 curves, Fig. 9, Fig. 10 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | Fig. 5 (n of FH, RX, annealed) |
| P-21 | Are effect sizes given with uncertainties, not only thresholds? | C-STATISTICS 2 | "within bounds", recovery shift |
| P-22 | Were analysis choices that affect the result fixed in advance or disclosed? | C-STATISTICS 3 | XRD ODF choice, extrapolation, singular-value thresholds |
| P-23 | Does scatter match the stated measurement noise? | C-STATISTICS 4 | Fig. 5 scatter vs peak-picking noise |

### Ad hoc items

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is the extracted angular ZGV curve shown to be independent of line length and time window, with a stated frequency uncertainty? | ZGV laser ultrasonics | Kiefer et al. 2023 [C-006]; Clorennec et al. 2007 [C-007]. Unverified judgement at Phase 1 (sources not opened; Phase 7 later read [C-006] in full and the abstract of [C-007]) | Sec. 2.3, Figs. 4–5 |
| P-25 | Is thickness (ZGV frequency scales with 1/h) measured locally with an uncertainty small against the 0.3–0.8 % effects interpreted? | ZGV laser ultrasonics | Clorennec et al. 2007 [C-007]. Unverified judgement | Sec. 2.2, Fig. 5a sample 2 |
| P-26 | Are uncertainties of single-crystal constants, alloy content and density propagated to the predicted f_ZGV so that "within the 0.7 % FE band" is a test with power? | Homogenization | Dever 1972 [C-002] (constants). Abstract only | Sec. 4.1, Figs. 7, 9, 10 |
| P-27 | Is mesh convergence demonstrated with an observed order and checked independently of agreement with experiment? | FE homogenization | Roy 2005 [C-008]. Unverified judgement | Sec. 3.1.2, Fig. 8 |
| P-28 | Is the RVE size (number of grains) varied to show the KUBC/SUBC bounds are statistically converged? | FE homogenization | Huet 1990 [C-009]. Unverified judgement | Sec. 3.1.2, 4.1 |
| P-29 | Was dislocation density (or another independent damage indicator: hardness, XRD profile, residual stress) measured before and after annealing, and were alternatives to dislocation removal tested? | Dislocation interpretation | Williamson and Smallman 1956 [C-005]; Sugiyama et al. 2021 [C-003]. Unverified judgement | Sec. 4.3 |
| P-30 | Are Λ and L in the Granato–Lücke estimate fixed independently, and is the predicted ratio of Δc_T/c_T to Δc_L/c_L matched by data? | Dislocation interpretation | Maurel et al. 2005 [C-001]. Metadata only | Sec. 4.3, Eqs. 2–3 |
| P-31 | Is the "practical" singular-value threshold tied to measurement precision and a parameter prior, and was an inversion of real data attempted? | Identifiability analysis | Tarantola 2005 [C-012]. Unverified judgement | Sec. 4.4, App. B |

## Part B: Reference triage

Numbers are the paper's reference numbers. Record checks come from `verify_citations.py` (Crossref) on the references that have a DOI; results: 37 match, 2 flagged (both artefacts of my transcription of the names, see below), 3 DOIs for software and data archives (Zenodo) not in Crossref.

### Reading list candidates

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [43] Maurel et al., Phys. Rev. B 72, 174111 (2005) | Theoretical basis of the dislocation estimate (Eqs. 2–3) | Sec. 4.3, Sec. 5 | matches | none found | high |
| [40] Sugiyama et al., Materials 14, 895 (2021) | Support for dislocation densities and recovery (30 %, no texture change) | Sec. 4.3 [40, 41, 42] | matches | none found | high |
| [41] Smith et al., ISIJ Int. 44, 1188 (2004) | same | Sec. 4.3 | matches | none found | high |
| [42] Williamson and Smallman, Phil. Mag. 1, 34 (1956) | same (dislocation density from X-ray line profile) | Sec. 4.3 | matches | none found | high |
| [13] Dever, J. Appl. Phys. 43, 3293 (1972) | Source of the single-crystal constants for all models | Sec. 1.3, 3.1 | matches | none found | high |
| [29] Kiefer, Mezil, Prada, Sci. Adv. 9, eadk6846 (2023) | Control experiment reproduces it; sub-peak interpretation | Sec. 1.4, 2.3 | matches | none found | medium |
| [37] Roy, J. Comput. Phys. 205, 131 (2005) | Justification of Richardson-type extrapolation | Sec. 3.1.2 | matches | none found | medium |
| [11] Huet, J. Mech. Phys. Solids 38, 813 (1990) | KUBC/SUBC bounds basis | Sec. 1.2 | matches | none found | medium |
| [8] Hill, Proc. Phys. Soc. A 65, 349 (1952) | Hill average | Sec. 1.2 | matches | none found | medium |
| [22] Clorennec, Prada, Royer, J. Appl. Phys. 101, 034908 (2007) | ZGV used for elastic characterisation; identifiability consistency | Sec. 1.4, 4.4 | matches | none found | medium |
| [20] Watzl et al., Acta Mater. 235, 118097 (2022) | Method for the c_L measurement | Sec. 2.1 | matches | none found | medium |
| [44] Tarantola (2005) | Basis of the identifiability method | Sec. 4.4 | matches | none found | medium |
| [39] Ren et al., Mater. Sci. Eng. A 947 (2025) | Cited for "grain-shape sensitivity ... where the crystallographic texture changes only weakly" together with [1, 17] | Sec. 4.2 | matches (title: hydrogen influence on recrystallization textures in pure iron) | none found | low |
| [6] Rollett et al., book; [3] Ashby et al.; [2] Díaz-Fuentes et al.; [31] Xu and Ferry | Texture background; "RX samples exhibit a more pronounced γ-fibre texture [31, 3]" | Sec. 1, 2.2 | matches (book without DOI not checked) | none found | low |

### Background references (low priority)

[1] Diehl et al.; [4] Inagaki; [5] Kestens and Pirgazi; [7] Hirsekorn; [9] Kamaya; [10] Miehe and Koch; [12] Van Pamel et al.; [14] Spalthoff et al.; [15] Bochud et al.; [16] Hutchinson et al. (no DOI, not checked); [17] Militzer et al.; [18] Bate et al.; [19] Prada et al. 2008; [21] Ryzy et al.; [23] Watzl et al. 2025 (Ultrasonics); [24] Diboune et al. (SSRN, no DOI lookup run); [25] Li and Thompson; [30] Prada et al. 2009; [32] MTEX (no DOI); [33] Bachmann et al.; [34] Quey et al.; [35] Quey and Kasemer; [38] Bunge et al.; [45] Stoklasová et al.; [46] Watzl et al. 2025 (Rev. Sci. Instrum.); [48] Alnæs et al. All records match, except as noted here. Record check flags that I traced to my own input, not to the paper: [17] flagged on first author only because the registry lists the first name "Matthias" for "Militzer"; [48] flagged because I typed "Alnaes" for "Alnæs". Neither is a defect of the paper. [26] GEWTool, [36] DOLFINx and [47] the Zenodo dataset have Zenodo DOIs that Crossref does not hold (not found there; DataCite could not be reached from this environment), so they are marked not checked. [27] Dispersion Calculator and [28] Disperse: no lookup run. No notices on any record that was found.

### Other findings in the reference list and citations

- Incomplete or placeholder citations in the text: none found. The sentence "intragranular fields. [7, 8]" (p. 2) places the citation after the full stop (cosmetic).
- Reference [24] is an SSRN preprint ("Available at SSRN", 2026) and [23] bears the date "May 2024 2025" in the printed list (cosmetic).
- Acknowledgments spell "Prof. Matthias Millitzer", reference [17] spells "Militzer" (cosmetic).
- Text "section 4.3)" with a closing parenthesis only (p. 5, cosmetic); Fig. 1 caption "shon", "anistropic" (cosmetic).
- The recovery numbers in Sec. 4.3 rest on [40, 41, 42] (a pure-iron XRD study, a C-Mn steel study and a 1956 line-profile study); none is an IF steel; this is judged in Phase 3 (D-06, D-07).
- Relevant work the paper does not cite and that a reader would expect: none that I can name and open in this run. The identification of the dislocation-modulus-defect mechanism would normally cite the original Granato–Lücke theory; the paper cites only its generalisation [43]. I recall the original (A. Granato and K. Lücke, J. Appl. Phys. 27, 583 (1956)) but did not open it, so it is not used as a source in this review.
