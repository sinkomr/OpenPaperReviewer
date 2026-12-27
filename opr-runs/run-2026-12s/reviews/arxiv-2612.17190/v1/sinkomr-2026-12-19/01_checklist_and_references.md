# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) four-probe resistive transitions and the H50 upper-critical-field analysis (linear GL and WHH); (2) field–temperature shift (T*) collapse of R(H,T) curves; (3) thermally-activated-flux-flow (Arrhenius) analysis of the resistive tail; (4) superconducting-fluctuation estimates (AL, BKT) for the resistance above Tc; (5) Cooper-limit proximity modelling of Tc; (6) x-ray reflectivity and diffraction strain analysis against elastic theory (data in Ref. [1]); (7) unpatterned-film four-point geometry corrections. Ad hoc items were written for techniques 1, 3, 5, 6 and 7 (marked below). No concerns were given (standard review), so no `user` items.

### Core-card items

| Item | Question (card id and item) | Applies to |
|---|---|---|
| P-1 | Are the data behind the main results available, and where? (C-AVAILABILITY 1) | Data availability statement, p. 8 |
| P-2 | Is the analysis code available or the analysis precise enough to repeat? (C-AVAILABILITY 2) | Secs. III–IV, S3–S8 |
| P-3 | Does each reported quantity carry an uncertainty, with its derivation? (C-UNCERTAINTY 1) | Tables I–II; c, ρ, d*, ε0d, U0 |
| P-4 | Are uncertainties carried into derived quantities (D, ξ(0), ρ, ε0d, η, Tc0)? (C-UNCERTAINTY 2) | Eqs. 2, 7; S5, S7 |
| P-5 | Is the calibration of thermometry, field and the geometric factor described? (C-UNCERTAINTY 3) | Sec. II; S1 |
| P-6 | Is there a comparison where the claimed effect should be absent, and is it absent? (C-CONTROLS 1) | 122 Å film as comparison; 49–75 Å films; Pd cap |
| P-7 | Protection against expectation: ordering, blinding, analysis fixed in advance? (C-CONTROLS 2) | Choice of window, H_ref, 0.2 Rn cut, 3 mΩ floor |
| P-8 | Is each headline interpretation tested by a measurement, not only argued against? (C-CONTROLS 3) | TAFF vs correlated inhomogeneity; proximity vs lower Tc0; hydrogen |
| P-9 | Is each step from raw data to plotted/quoted result described? (C-PROCESSING 1) | Rn, H_x, interpolation, R_shift, T*, widths |
| P-10 | Are unprocessed data shown or available for the key results? (C-PROCESSING 2) | Figs. 2–4 |
| P-11 | Do the features survive reasonable changes of processing parameters? (C-PROCESSING 3) | Widths (interpolation), U0 (window), S (criterion, fit range) |
| P-12 | For tier-3 claims, is the evidence stronger than for routine ones? (C-EVIDENCE 1) | No tier-3 claims; checked for any headline claim of unusual size |
| P-13 | Does more than one independent measurement support each headline claim? (C-EVIDENCE 2) | Headline claims 3–8 |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? (C-EVIDENCE 3) | Abstract, Sec. V |
| P-15 | Does any value lie beyond an established limit or far beyond others' values? (C-EVIDENCE 4) | Tc, H50(0), RRR, Pauli limit, d* < d_V |
| P-16 | Are the same samples and values named everywhere, with data for each sample named? (C-CONSISTENCY 1) | Abstract/Intro/Table I/Sec. IV sample lists; "73 Å" film |
| P-17 | Can quoted statistics and derived numbers be recomputed? (C-CONSISTENCY 2) | D, ξ, d*, ρ, AL, ε0d, Eq. 7 values, a_0, hop energies |
| P-18 | Does each figure show what the text says, with readable axes? (C-CONSISTENCY 3) | Figs. 1–6 |
| P-19 | Do separately presented measurements show different data? (C-CONSISTENCY 4) | Figs. 2a,b, 3a,b, 6a,b (H99 and H50 are separate lines of the same scans) |
| P-20 | Number of independent samples per result, and what counts as one? (C-STATISTICS 1) | One film per thickness |
| P-21 | Are conclusions based on effect sizes with uncertainties? (C-STATISTICS 2) | Widths (mK), U0, S, g |
| P-22 | Are analysis choices that affect the result fixed in advance or disclosed? (C-STATISTICS 3) | Windows, H_ref, which scans shown |
| P-23 | Does the scatter fit the measurement (neither too large nor too small)? (C-STATISTICS 4) | Figs. 2–4 scatter; Arrhenius linearity; smooth Fig. 2c |

Dropped core items: none (all cards apply; C-PROCESSING applies because the figures show processed data).

### Ad hoc items (each names a benchmark source; sources are verified in Phase 7)

| Item | Question | Technique | Source |
|---|---|---|---|
| P-24 | Is the Hc2 analysis consistent with the WHH dirty-limit form (initial slope, 0.693 S Tc) and is the criterion dependence of S stated? | Resistive Hc2 | WHH [28] (C-001, abstract only) |
| P-25 | Does the thermally-activated-flux-flow description (Ohmic response, drive energy ≪ kBT) apply at the measuring current, and was the current dependence in field tested? | TAFF/Arrhenius | Kes et al. [22] (C-002, abstract only); Anderson–Kim [37] (unverified judgement) |
| P-26 | Over the fitted window, can an Arrhenius form be distinguished from other smooth exponentials, and do a distribution of local Tc and a spatial variation of the local slope give the same apparent U0? | TAFF/Arrhenius | Caprara et al. [35] (C-003, abstract only) |
| P-27 | Is the Cooper-limit expression used within its conditions (layers thinner than the coherence length, transparent interface), and is the coupling factor η independently constrained? | Proximity modelling | Fominov and Feigel'man [17] (C-004, abstract only); de Gennes [15] (C-005, abstract only) |
| P-28 | Is the elastic coherent-film prediction of c based on the right elastic constants and a measured in-plane parameter, and is the uncertainty of c stated? | XRD strain | Bolef et al. [51] (C-006, abstract only); Birch et al. [55] (unverified judgement) |
| P-29 | Do the geometric factors for a collinear four-point row on a finite unpatterned square hold in a nonlinear regime, and is a second geometry used as a check? | Contact geometry | Ravensburg et al. [30] (cited by the paper; unverified judgement) |

## Part B: Reference triage

All 55 reference entries were examined. Record checks: 49 reference records that carry a DOI were looked up with `scripts/verify_citations.py` on a list built from the paper's reference text (identifiers found by a Crossref search on the cited details, then compared with the first author, year and title). All 49 match. Four of them (Refs. 20, 21, 28, 34) are flagged only because the title contains a chemical formula or math that the plain text match cannot compare; the Crossref records agree with the cited authors, venue, volume, pages and year. No correction, expression of concern or retraction was reported for any. Not looked up: [1] (master's thesis), [6] and [7] (textbooks), [29] (the Supplemental Material), [49] (a Soviet journal not indexed by Crossref: a title and author search returned only a different 1988 paper), [44] (book). Citation ids C-001 and following are assigned in the order they are first used from Phase 3.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Backlund, master's thesis (2025) | Sole source for the c(d_V) series, XRR thicknesses, critical thickness, Laue oscillations, NRA | Intro; Sec. II; Sec. IV; Fig. 1b; S8 | not checked (no identifier; not found in public search) | none known | high |
| [6] Kittel | Source of θ_D = 380 K, γ_V, γ_Pd, N_Pd/N_V, N_V | Sec. IV; S7 | not checked (textbook) | — | high (numbers) |
| [10] Ishizuka et al. | Source of the Tc–pressure coefficient used to dismiss the lattice contribution | Intro; S8 | matches | none found | high (key number) |
| [15] de Gennes | Theoretical basis of the Cooper limit, Eq. (7) | Sec. IV | matches | none found | high (theory basis) |
| [17] Fominov & Feigel'man | Basis for interface-resistance reduction of coupling; Cooper limit | Sec. IV; S7 | matches | none found | high (theory basis) |
| [22] Kes et al. (with [21], [38]) | Basis of the TAFF/Arrhenius method, Eq. (4) | Sec. I, III C | matches | none found | high (basis of method) |
| [34] Orlando et al. | Basis of the dirty-limit D from S, Eq. (2) | Sec. III A | matches | none found | high (basis of method; feeds many numbers) |
| [50] Radebaugh & Keesom | Source of bulk Tc = 5.4 K, used as Tc0 | Sec. IV | matches | none found | high (key number) |
| [51] Bolef et al. | Source of C11, C12 for the elastic prediction c = 3.078 Å | Sec. IV; S8 | matches | none found | high (key number) |
| [26] Toft-Petersen et al. | Support for "the vortex lattice by neutron scattering [26]" in bulk V | Sec. I | matches | none found | medium |
| [49] Fogel' et al. (1985) | Support for surface-layer steps in R(H) of thick V films | Sec. III D | not found (not indexed) | not checked | medium |
| [13], [14] Koorevaar; Aarts | Support for "Tc decreases as the V layers become thinner" | Sec. I | matches | none found | medium |
| [28] WHH | Basis of WHH form, Hc2(0) = 0.693 S Tc | Sec. III A; S3 | matches | none found | medium |
| [35] Caprara et al. | Support that tails arise from a bimodal/distributed local Tc | Sec. III B | matches | none found | medium |
| [43], [44], [47], [48] AL, Larkin–Varlamov, Maki, Thompson | Basis of the fluctuation estimate | Sec. III D | matches ([44] book not checked) | none found | medium |
| [45], [46] Beasley et al.; Halperin–Nelson | Basis of the BKT estimate | Sec. III D; S6 | matches | none found | medium |
| [18] Finkel'stein | Support that homogeneous disorder lowers Tc by ≲ 1% | Sec. IV; S8 | matches | none found | medium |
| [40], [41] Blatter et al.; Feigel'man et al. | Basis of 2D lattice, ε0 d, plastic creep | Sec. III C; S5 | matches | none found | medium |
| [9] Wei et al.; [11], [12] Rietschel–Winter, Gibson–Meservey; [24], [25] Usui, Van Gurp | Support for introductory statements | Sec. I | matches | none found | low (abstracts opened in Phase 3/4 where a claim uses them) |

Background, low priority, record matches and no notice found: [2], [3], [4], [5], [8], [16], [19], [20], [23], [27], [30], [31], [32], [33], [36], [37], [38], [39], [42], [52], [53], [54], [55], [S-series entries that repeat the main list]. No record mismatches.

### Incomplete or placeholder citations

- [29]: "See Supplemental Material at [URL will be inserted by publisher]". The supplement is in the arXiv PDF, so this is a preprint-state placeholder only.
- No citation without a list entry was found. In S6, "[S6]" is cited for a Tinkham factor of 2.65, which is Ref. [7] in the main list (same book).

### Relevant work not cited

None named. I did not search for uncited literature beyond what the claims needed.
