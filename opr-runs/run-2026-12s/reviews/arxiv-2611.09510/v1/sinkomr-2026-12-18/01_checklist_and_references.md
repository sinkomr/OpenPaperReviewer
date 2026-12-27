# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards (all seven apply; none dropped)

Every item of the seven core cards in `references/checklists/INDEX.md` is kept. C-PROCESSING applies because every MC curve, every α(T) and every R(T) regime was processed after acquisition (field symmetrisation, normalisation, fitting). C-STATISTICS applies because three superconducting samples and one control are compared.

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; p. 7 |
| P-2 | Is analysis code available, or is the analysis described well enough to redo? | C-AVAILABILITY 2 | Eqs. 1–18; Figs. 1, 2 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Tc, T_BKT, τ, τφ, ℓφ, α′, D, C |
| P-4 | Are uncertainties carried into derived quantities (ℓφ, D, B_c2, T/Tc)? | C-UNCERTAINTY 2 | Eqs. 13, 18; Fig. 2b–g |
| P-5 | Is the calibration of each instrument (thermometry, field, current) described? | C-UNCERTAINTY 3 | p. 7; Figs. 1–3 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | WAL-like MC; Fig. S5 |
| P-7 | Were steps taken against expectation shaping the data (blinding, fixed analysis, ordering)? | C-CONTROLS 2 | fit windows, regime boundaries |
| P-8 | For each headline interpretation, is every ordinary alternative tested by measurement? | C-CONTROLS 3 | SF vs WAL vs inhomogeneity vs heating |
| P-9 | Is every step from raw to plotted data described well enough to repeat? | C-PROCESSING 1 | normalisation, symmetrisation, fits |
| P-10 | For the headline results, are unprocessed data shown or available? | C-PROCESSING 2 | MC, Hall, I–V |
| P-11 | Do the features a claim rests on survive reasonable changes of processing parameters (fit windows, bounds)? | C-PROCESSING 3 | Figs. 1d, 2b–g; Fig. S3 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | SF dominance; QI subordinate |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | SF/WAL/BKT |
| P-14 | Does each abstract and conclusion statement match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any quoted or plotted value lie beyond a limit set by established theory? | C-EVIDENCE 4 | ΔG vs G; ℓφ; α′; D, B_c2 |
| P-16 | Wherever they appear, are the same samples, values and units given? | C-CONSISTENCY 1 | Tc, T_BKT, t, deposition parameters |
| P-17 | Can the quoted statistics and derived numbers be recomputed? | C-CONSISTENCY 2 | ℓφ = √(Dτφ); T/Tc; D–B_c2 |
| P-18 | Does each figure show what the text says, with axes allowing checking? | C-CONSISTENCY 3 | Figs. 1d, 2e–g, 3b; S2f, S6 |
| P-19 | Where two panels are presented as separate measurements, are the data different? | C-CONSISTENCY 4 | Figs. 2b–g; S2; S4 |
| P-20 | Is the number of independent samples stated, with what counts as one? | C-STATISTICS 1 | 3 SC samples + 1 control |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | α′, ℓφ, T_BKT |
| P-22 | Were analysis choices (windows, which curves shown) fixed in advance or disclosed? | C-STATISTICS 3 | fit windows; selected isotherms |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Figs. 2e–g, S2a, S6b |

### User concerns

None. The run is automated and a standard review was requested; no concerns were given.

### Ad hoc items

Techniques the paper uses and whether items were written: Hikami–Larkin–Nagaoka weak-(anti)localisation fits (items written); Gaussian superconducting-fluctuation (AL/MT/DOS) analysis of R(T) and MC (items written); BKT analysis by Halperin–Nelson R(T) fit and V ∝ I^α (items written); Hall measurement near Tc (items written); XRD/TEM/AFM sample characterisation, four-point delta-mode transport and sputter deposition (no items: routine, and nothing in a headline depends on a technique-specific standard beyond the core cards).

Each item names a benchmark source. Benchmarks are verified in Phase 7. An item whose benchmark could not be opened is marked "unverified judgement".

| Id | Question | Source tag | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | In an HLN fit, is the prefactor of the expected sign and size for WAL (single channel α = −1/2 in the convention Δσ = α e²/πh [Ψ − ln]), and does the sign convention of Eq. 9 agree with the sign of the fitted ΔG? | ad hoc (HLN) | Eq. 9; Fig. 2e–g | Lu, Shi, Shen, PRL 107, 076801 (2011) [C-004], opened; Hikami–Larkin–Nagaoka (1980) [C-008], record only |
| P-25 | Does the fitted ℓφ decrease monotonically as T rises (dephasing grows with T), and does the fit range extend well beyond B_φ = ħ/4eℓφ²? | ad hoc (HLN) | Fig. 2e–g | unverified judgement (standard dephasing behaviour; no source opened) |
| P-26 | Is ℓφ larger than the film thickness in the regime where a 2D formula is applied? | ad hoc (HLN) | Fig. 2e–g; p. 4 | unverified judgement (standard 2D condition ℓφ > t; no source opened) |
| P-27 | Are fit parameters of the SF model few enough and constrained enough, and its Gaussian validity regime (R/R_N close to 1) respected? | ad hoc (SF) | Eqs. 3–6, 10–17; Figs. 1d, 2b–d | Yadav et al., Nanoscale 16, 20319 (2024) [C-005], opened for how an SF+WL MR analysis is done |
| P-28 | Is an inhomogeneity (distributed Tc) explanation of a broad transition and of nonlinear I–V tested? | ad hoc (SF/BKT) | Figs. 1d, 1e, 1f | Venditti et al., PRB 100, 064506 (2019) [C-003], opened |
| P-29 | Is the I–V exponent taken in the low-current limit, free of heating, and is T_BKT from α = 3 corroborated by a second method without free parameters? | ad hoc (BKT) | Fig. 1e, f | Weitzel et al., PRL 131, 186002 (2023) [C-002], opened |
| P-30 | Is a sign change of R_xy near Tc interpreted as a change of carrier density, or as a fluctuation or vortex contribution to σ_xy? | ad hoc (Hall) | Fig. 3b; p. 6 | Zhao et al., PRL 122, 247001 (2019) [C-001], opened |

Core items dropped: none. The seven benchmark references named inside the core cards are not used as separate sources by this review (their text is not needed to judge items that rest on logic and on the paper's own numbers).

## Part B: Reference triage

The paper's reference list (56 entries, pp. 7–9) gives no DOI or arXiv identifier. For the entries below I looked for the arXiv or DOI record myself and ran `verify_citations.py` on the identifiers found (7 entries: 5 matches; 2 flagged for "year", which is the arXiv posting year (2018, 2020) against the journal year (2019, 2021) the paper cites: not a paper error). Entries without an identifier could not be looked up by identifier and are marked not checked.

Duplicate entries: refs. 6 and 7 are the same paper (Wang et al., Nano Lett. 22, 792 (2022)); refs. 8 and 43 are the same paper (Hikami, Larkin, Nagaoka 1980).

### Reading list (high and medium priority)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [52] Zhao et al. PRL 122, 247001 (2019), sign-reversing Hall effect in thin BSCCO | one of several supports; basis for interpreting the Hall sign reversal | p. 6 (Hall sign reversal "attributed to vortex dynamics governed by the Lorentz force and pinning effects") | matches (arXiv:1809.06944; posting year 2018) | none found | high (sole cited basis for how the Hall reversal is read) |
| [25] He et al. PRX 11, 031068 (2021), SF in overdoped Bi2212 | sole cited support (with [26]) for the claim that SF in BSCCO have only been measured spectroscopically | p. 2 | matches (arXiv:2009.10932; posting year 2020) | none found | high (a claim of novelty rests on it) |
| [41] Venditti et al. PRB 100, 064506 (2019), nonlinear I–V: BKT vs inhomogeneity | basis of the I–V method | p. 4 (I–V "provide critical insights", [41, 24]) | matches (arXiv:1905.01221) | none found | high (basis of the method behind the BKT claim) |
| [24] Weitzel et al. PRL 131, 186002 (2023), BKT sharpness in NbN | sole cited support for "a crossover from WAL/WL-like feature to a rapidly growing SF contribution … in … NbN [24]"; also cited for I–V method and α ≈ 1 | pp. 2, 4 | matches (arXiv:2303.10639; arXiv title says "ultrathin", PRL title says "disordered") | none found | high |
| [5] Yadav et al. Nanoscale 16, 20319 (2024), SF and WL in TiN | support for the crossover claim, and the source of the "C" coefficient practice | pp. 2, 4, 6 | matches (arXiv:2410.05950) | none found | medium |
| [18] Zareapour et al. Nat. Commun. 3, 1056 (2012), proximity superconductivity in Bi2Se3/Bi2Te3 | one of three supports for BSCCO's "strong electronic correlations, pronounced anisotropy, and a complex Fermi surface" | p. 2 | matches (arXiv:1211.0288) | none found | medium (a mismatch between source and statement is visible in the title) |
| [34] Truccato et al., J. Phys.: Condens. Matter 18, 8295 (2006), MT in Bi-2212 whiskers | source of τ, τφ ranges; also bears on the novelty claim on p. 2 | pp. 3, 6 | not checked (no identifier; not found by arXiv search) | not checked | medium |
| [8]/[43] Hikami, Larkin, Nagaoka (1980) | basis of the HLN model | pp. 1, 4, 6 | matches (doi:10.1143/PTP.63.707; Crossref record only) | none found | medium (theory basis; read via a secondary opened source [C-004]) |
| [47] Harris et al., PRMaterials 2, 041801 (2018), BaPb1−xBixO3 | source of the MC formulas (Eqs. 10, 14) | pp. 5–6 | not checked (no identifier) | not checked | medium (the formulas are used for the headline SF fits; the paper is not open-access to this run) |
| [48],[49] Wang et al. Science 299 (2003); Zavaritsky et al. Physica B (2001) | source of B_c2(0) = 50–150 T used to bound D | p. 6 | not checked | not checked | medium |

### Low-priority background

Refs. 1–4, 9–17, 19–23, 26–33, 35–40, 42, 44–46, 50, 51, 53–56 are background, theory or method references (AL/MT/DOS theory, Halperin–Nelson, Kosterlitz–Thouless, HLN, textbook) and are low priority; their records were not checked by identifier because the paper gives none. Mismatches noted from the titles alone: ref. 6 duplicates ref. 7; ref. 8 duplicates ref. 43; refs. 14 and 15 are about iron-based superconductors and are cited for "high-temperature superconductors provide a fertile platform" (p. 2), not a mismatch; ref. 42 is about kagome superconductors AV3Sb5 and is cited for Fermi-surface reconstruction as a source of MC cusps. None carries a known notice (not checked).

### Incomplete or placeholder citations

None of the form "[ref]". Inconsistent cross-references: Fig. 2(e) is cited for α′ values that are in Figs. 2(f), 2(g) (p. 5); "[43]" and "[8]" both cite HLN; ref. 46 (the authors' own work on topological insulators) is cited for "multiple quantum-coherent transport channels" in BSCCO (p. 5). The SI Table S1 lists works by author, journal and year only, with no reference numbers or full citations (p. 17).

### Relevant work not cited

- Fluctuation magnetoconductivity or MR in Bi-2212 whiskers and crystals that the paper's own Table S1 lists (Heine et al. PRB 1999; Latyshev et al. EPL 1995; Zavaritsky et al. EPL 2000), but which are not cited in the text; this bears on the claim of p. 2 that SF in BSCCO were studied "spectroscopic rather than via electronic transport". The works were not opened; the point rests on the paper's own table.
- Work on how screening and the Pearl length limit BKT physics in thick or large films (named in Ref. [41]'s introduction as the condition that "Λ is of the order of the sample size"), which bears on the 2D/BKT interpretation of 35–100 nm films with Hall bars scribed on 5 mm substrates. Opened through [C-003].
