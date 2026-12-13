# Phase 1: Checklist and reference triage

Run as a single agent: no sub-agent tool was available in this session, so the cards were selected and the checklist written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `references/checklists/core/uncertainty.md`, `references/checklists/core/controls.md`, `references/checklists/core/processing.md`, `references/checklists/core/evidence.md`, `references/checklists/core/consistency.md`, `references/checklists/core/statistics.md`.

Technique and claim cards :
- T-TRANSPORT `references/checklists/physics/condensed-matter/transport.md` (four-probe R(T), sheet resistance, magnetoresistance)
- CL-SUPERCONDUCTIVITY `references/checklists/physics/condensed-matter/superconductivity.md` (Tc, Hc2 from resistance)
- T-THIN-FILM-GROWTH `references/checklists/physics/condensed-matter/thin-film-growth.md` (sputtered films, growth-parameter claims)
- T-XRD `references/checklists/physics/condensed-matter/xrd.md` (phase, texture, peak shift)
- T-ELECTRON-MICROSCOPY `references/checklists/physics/condensed-matter/electron-microscopy.md` (SEM cross sections, column widths)
- T-IMAGE-ANALYSIS `references/checklists/physics/methods/image-analysis.md` (column widths extracted from SEM)
- T-MODEL-FITTING `references/checklists/physics/methods/model-fitting.md` (Hc2 model comparison by R², VRH linearisation, T0 extraction)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md` (single Hc2 sample, sample series)

Considered and not selected: CL-PHASE-TRANSITIONS (the paper speaks of a "crossover" and mentions the superconductor–insulator transition only as motivation; no transition or critical point is claimed); T-COMPOSITION-ANALYSIS (no composition measurement is reported; the gap is covered by T-THIN-FILM-GROWTH item 4); T-CRYOGENICS-THERMOMETRY (only Fig. 1's 4 and 6 sccm curves go below 1.7 K, and no headline claim rests on them).

Techniques with no card: hopping (variable-range-hopping) conduction analysis; upper-critical-field model analysis (partly covered by CL-SUPERCONDUCTIVITY 5 and T-MODEL-FITTING). Ad hoc items are given below.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–8 available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits of Eqs. 1–3, VRH fits, smoothing of "ZrN15", column-width extraction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4–7 |
| P-3 | Do Tc, T0, Hc2(0), n, ξ, column widths and R□ carry uncertainties, and how obtained? | C-UNCERTAINTY 1 | Figs. 3, 4, 7, 8; abstract numbers |
| P-4 | Are uncertainties propagated (e.g. Hc2(0) → ξ; model-dependence of extrapolation)? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | Is there a control in which the claimed effect should be absent (e.g. conventional sputtering vs IBAS; stoichiometric reference film)? | C-CONTROLS 1 | IBAS claims, Introduction, p. 2 |
| P-6 | Is each ordinary alternative to the headline interpretations tested by a measurement (weak localization / e–e interaction corrections vs Mott VRH; composition or secondary phase vs "disorder"; Pauli limiting vs non-WHH behaviour; percolation/inhomogeneity vs intra-column pairing)? | C-CONTROLS 3 | Figs. 4–8, p. 5 |
| P-7 | Is every processing step (normalisation, smoothing, fit windows, Tc criterion) described? | C-PROCESSING 1 | Figs. 1, 4–8 |
| P-8 | Do the features claimed survive changes in processing (fit window 5–50 K vs 15–50 K; Hc2 criterion other than midpoint)? | C-PROCESSING 3 | Figs. 4, 7, 8 |
| P-9 | Does each conclusion correspond to a body result, stated no more strongly? ("confirms", "establish", "no measurable change") | C-EVIDENCE 3 | Abstract, Conclusion |
| P-10 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE 2 | H-4 to H-9 |
| P-11 | Does any extracted value lie beyond a limit set by established theory (Mott T0 ≪ T; Hc2(0) above the Pauli limit), and is that addressed? | C-EVIDENCE 4 | Figs. 4, 7 |
| P-12 | Does each quantity have the same value everywhere (power density, deposition temperature, fit window, R□ range)? | C-CONSISTENCY 1 | Table I, text, Figs. 7–8 |
| P-13 | Can derived numbers be recomputed (ξ from Hc2(0); orders of magnitude of R□ and T0)? | C-CONSISTENCY 2 | p. 4, p. 2, p. 5 |
| P-14 | Do figures show what the text says (labels, panel identification, units of p(N2), which samples are superconducting)? | C-CONSISTENCY 3 | Figs. 6, 7, 8 |
| P-15 | Are Fig. 7 and Fig. 8 the same sample set, and are counts consistent? | C-CONSISTENCY 4 | Figs. 7, 8 |
| P-16 | Is the number of samples per result stated, and what is one sample? | C-STATISTICS 1 | Figs. 3, 4, 7, 8 |
| P-17 | Are correlations (Fig. 3d linear, Fig. 7 monotonic, Fig. 8 "no dependence") quantified with effect sizes or tests, and is the scatter consistent with measurement error? | C-STATISTICS 2, 4 | Figs. 3d, 7, 8 |
| P-18 | Is the choice of the representative sample for Fig. 4 and Fig. 5 disclosed? | C-STATISTICS 3 | Figs. 4, 5 |
| P-19 | Contact configuration and ohmicity stated? | T-TRANSPORT 1 | Methods |
| P-20 | How was R converted to R□ (geometry factor, temperature of R□)? | T-TRANSPORT 2 | Methods; Figs. 2, 3, 7 |
| P-21 | Excitation current and heating checks, especially at the lowest temperatures? | T-TRANSPORT 6 | Fig. 1 (6 sccm saturation) |
| P-22 | Does R reach zero with stated resolution? | CL-SUPERCONDUCTIVITY 1 | Figs. 1, 4a |
| P-23 | Is the Tc criterion stated for each Tc (Fig. 1, Fig. 8, "3.2 K")? | CL-SUPERCONDUCTIVITY 4 | Figs. 1, 2, 8 |
| P-24 | Is the Hc2 criterion stated, and is the field orientation given? | CL-SUPERCONDUCTIVITY 5 | Fig. 4 |
| P-25 | Is the superconducting phase identified as ZrN (vs other phases)? | CL-SUPERCONDUCTIVITY 6 | Figs. 1–2 |
| P-26 | Growth conditions complete, including substrate temperature measurement and deposition rate? | T-THIN-FILM-GROWTH 1 | Methods, Table I |
| P-27 | Thickness measured on the reported films? | T-THIN-FILM-GROWTH 2 | Methods |
| P-28 | Composition measured on the film (N/Zr, O), or assumed? | T-THIN-FILM-GROWTH 4 | whole paper; "disorder" interpretation |
| P-29 | Every XRD peak assigned to a reference pattern? | T-XRD 1 | Fig. 2 |
| P-30 | Detection limit for secondary phases (e.g. Zr3N4, oxide, amorphous)? | T-XRD 2 | Fig. 2, abstract XRD claim |
| P-31 | Peak shift: angular calibration and specimen displacement accounted for? | T-XRD 4 | p. 2–3 (111) shift |
| P-32 | Crystallinity/order claim based only on a symmetric 2θ scan? | T-XRD 8 | abstract XRD claim |
| P-33 | How many columns/regions measured for widths, and how chosen? | T-ELECTRON-MICROSCOPY 5; T-IMAGE-ANALYSIS 7 | Fig. 3d |
| P-34 | SEM conditions stated (voltage, signal, coating)? | T-ELECTRON-MICROSCOPY 6 | Fig. 3 |
| P-35 | How were column boundaries identified (segmentation rule)? | T-IMAGE-ANALYSIS 6 | Fig. 3d |
| P-36 | Is the model and number of free parameters matched to what the data resolve (Eq. 3 with three parameters on T/Tc ≈ 0.63–1)? | T-MODEL-FITTING 1 | Fig. 4b |
| P-37 | Are fit residuals shown, and is fit quality judged by more than R²? | T-MODEL-FITTING 4 | Figs. 4b, 5 |
| P-38 | Which criterion compares models with different numbers of parameters? | T-MODEL-FITTING 5 | Fig. 4b, Fig. 5 |
| P-39 | How were fitted-parameter uncertainties obtained? | T-MODEL-FITTING 7 | n, Hc2(0), T0 |
| P-40 | Are the Fig. 4 results from one film, and is that film typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | Fig. 4 |
| P-41 | Is sample-to-sample spread related to measured properties (composition, thickness, column width)? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | Figs. 7, 8 |
| P-42 | Is the fitted Mott T0 large compared with the temperatures of the fit window, so that the hopping length exceeds the localization length (the condition under which VRH applies)? | ad hoc; benchmark: Bosisio et al., arXiv:1403.7475 (VRH regime defined by the hopping length exceeding ξ, i.e. T below the Mott temperature) | Figs. 5, 7; p. 5 |
| P-43 | Can a linearisation of a ~14 % resistance change over a factor ~3 in temperature distinguish hopping exponents p = 1/4, 1/2, 1, or a disordered-metal power law? Is a derivative (reduced activation energy) analysis given? | ad hoc; unverified judgement (no benchmark opened) | Fig. 5 |
| P-44 | Is the localization length implied by T0 (with a stated density of states) smaller than the film thickness, as a 3D treatment requires? | ad hoc; unverified judgement (no benchmark opened) | Fig. 7 |
| P-45 | Is the Pauli (Clogston–Chandrasekhar) limit, Hp ≈ 1.84 T/K × Tc for weak-coupling BCS, compared with the extrapolated Hc2(0), and is spin paramagnetism considered as the cause of the flattening of Hc2(T)? | ad hoc; benchmark: Chow et al., arXiv:2204.12606 | Fig. 4b |
| P-46 | Is the Hc2 field orientation (perpendicular vs parallel) given, since a 200 nm film with ξ ≈ 7 nm is 3D in either orientation but the WHH comparison assumes an isotropic orbital limit? | ad hoc; unverified judgement | Fig. 4 |

Items dropped as not applicable: T-TRANSPORT 3, 4, 5 (no Hall data; no high-mobility longitudinal-field MR); CL-SUPERCONDUCTIVITY 2, 3 (no magnetisation or heat capacity; noted under P-10 only as missing independent probes, not as a failure, since the paper does not claim bulk superconductivity beyond resistance); T-THIN-FILM-GROWTH 3, 5, 6, 7, 8 (no RHEED, no strain claims, no interface claims, no ALD; substrate contribution negligible for high-resistivity Si); T-XRD 3, 5, 6, 7 (no intensity-ratio quantification, no Scherrer analysis, no refinement, no phase fractions); T-ELECTRON-MICROSCOPY 1–4 (no TEM); T-IMAGE-ANALYSIS 1, 2, 4, 5, 8 (beyond the paper's simple width measurement); T-MODEL-FITTING 2, 3, 6, 8; T-REPRODUCIBILITY-ACROSS-SAMPLES 2, 4–7; C-CONTROLS 2 and C-STATISTICS 3 beyond P-18; C-UNCERTAINTY 3; C-PROCESSING 2 (folded into P-1).

## Part B: Reference triage

Record check: all 34 distinct references were looked up with `scripts/verify_citations.py` (DOIs found through Crossref by bibliographic query; ref. 19's DOI is printed in ref. 20). All 34 matched. One notice: ref. 23 (Anders) has an erratum on its record (doi:10.1016/j.tsf.2024.140574). No retraction or expression of concern on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Potjan et al., APL 123, 172602 (2023), doi:10.1063/5.0176060 | Comparison: ξ ≈ 7 nm "in agreement with the 7 nm reported for reactively sputtered ZrN" | p. 4 | matches | none | high (comparison for headline ξ value) |
| 4 Draher et al., Sci. Rep. 13, 6315 (2023), doi:10.1038/s41598-023-31549-0 | One of two supports: IBAS raises Tc of TiN at room temperature; IBAS enhances texture; columnar (111) growth | pp. 1, 2, 3 | matches | none | medium (justifies method choice; supports tier-2 background claims) |
| 18 Polakovic et al., APL Mater. 6, 076107 (2018), doi:10.1063/1.5031904 | One of two supports: IBAS raises Tc of NbN at room temperature; texture; columnar growth | pp. 1, 2, 3 | matches | none | medium |
| 26 Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966), doi:10.1103/physrev.147.295 | Theoretical basis of Eq. 2 (WHH); note this is paper III, on spin and spin–orbit effects | p. 3–4 | matches | none | high (theoretical basis of a headline comparison) |
| 27 Helfand & Werthamer, Phys. Rev. 147, 288 (1966), doi:10.1103/physrev.147.288 | Theoretical basis of Eq. 2 | p. 4 | matches | none | high |
| 28 May et al., AIP Adv. 14, 125327 (2024), doi:10.1063/5.0242982 | One of two supports: lower deposition temperature → more insulating | p. 5 | matches | none | medium |
| 29 Chen et al., Sci. Bull. 68, 674 (2023), doi:10.1016/j.scib.2023.03.018 | One of two supports for the same | p. 5 | matches | none | medium |
| 19 (= 20) Liang & Dai, Scanning 2023, 3604077, doi:10.1155/2023/3604077 | One of several supports: higher N partial pressure → N-rich, more disordered ZrNx; disorder-driven trend | pp. 2, 3 | matches | none | medium |
| 21 Patsalas & Logothetidis, JAP 90, 4725 (2001) | One of several supports for the same (TiN, not ZrN) | pp. 2, 3 | matches | none | low |
| 1 (= 22) Pilloud et al., Surf. Coat. Technol. 174–175, 338 (2003) | Background; one of several supports for the N-pressure trend | pp. 1, 2, 3 | matches | none | low |
| 23 Anders, Thin Solid Films 518, 4087 (2010), doi:10.1016/j.tsf.2009.10.145 | Basis of method: structure-zone categorisation | p. 3 | matches (cited in text as "Anders, 2009"; published 2010) | erratum (doi:10.1016/j.tsf.2024.140574) | medium |
| 24 BCS, 25 Gorter–Casimir | Theoretical basis of Eq. 1 | p. 3 | matches | none | low (textbook forms) |

Background, low priority, all records match, no notices: refs. 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17. Refs. 30–36 are in the reference list but are never cited in the text (records all match).

### Incomplete or placeholder citations

- Refs. 30–36 appear in the list but not in the text.
- Refs. 1 and 22 are the same work; refs. 19 and 20 are the same work.
- "Anders, 2009" in the text vs 2010 in the list.
- The typo "l1 ocalization" (p. 5) looks like a stray superscript but no reference 1 is relevant there.
- Ref. 23's record carries an erratum; the paper does not mention it (the erratum's content was not opened; impact unknown).

### Relevant work not cited

- The Pauli (Clogston–Chandrasekhar) paramagnetic limit: a reader would expect a comparison of Hc2(0) ≈ 6.4–13 T with Hp ≈ 1.84 T/K × 3.1 K ≈ 5.7 T. Source opened for the formula: Chow et al., arXiv:2204.12606. (Original: Clogston, Phys. Rev. Lett. 9, 266 (1962), not opened.)
- The validity condition of Mott VRH (hopping length > localization length, T below the Mott temperature): source opened: Bosisio et al., arXiv:1403.7475 (treats 1D, with Mott's argument stated generally).
- Haberkorn et al. (ref. 33, listed but not cited) and Guo et al. (ref. 34, hopping in Zr oxynitrides, listed but not cited) are directly relevant to the electronic-inhomogeneity and hopping interpretation; they are in the list but play no role in the text.
