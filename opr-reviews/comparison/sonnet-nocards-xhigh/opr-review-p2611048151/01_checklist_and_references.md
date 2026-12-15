# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected.** Core cards, all seven: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md (paths relative to the skill's `references/checklists/`). Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all of which count as techniques with no card: (1) low-temperature STM/STS with lock-in detection on a cleaved Bi2212 surface; (2) Josephson STM (JSTM) with a Pb tip, analysed in the phase-diffusive Ivanchenko-Zil'berman picture; (3) a tight-binding plus Wannier-function continuum calculation of the Josephson critical current.

**User concerns.** None (standard review); no items tagged `user`.

**Core items dropped as plainly not applicable.**
- controls/2 (protection against expectation: randomization, blinding): not customary for a single-instrument physical measurement of this kind. The part of it that matters here, how the shown examples were chosen, is kept under P-19.
- evidence/1 (strength of evidence for tier-3 claims): the registry holds no tier-3 claim.
- statistics/2 (effect sizes, not thresholds): the paper uses no significance test or threshold; uncertainty reporting is covered by P-3.

**Items.** Format: question; source; where it applies.

*Core items*

- P-1. Are the data behind the main results available and is their location stated? Source: C-AVAILABILITY/1. Applies: whole paper (no statement).
- P-2. Is the analysis described in enough detail to be repeated, for the experiment (g0 maps, fits) and for the calculation (parameters, mesh, Wannier functions)? Source: C-AVAILABILITY/2. Applies: Methods paragraph; Fig. 1(d); Eq. (1), Fig. 4.
- P-3. Does each reported quantity (g0, Delta_Pb, the fit in Fig. 1d, peak positions) carry an uncertainty and a stated way of obtaining it? Source: C-UNCERTAINTY/1. Applies: Figs. 1 to 3.
- P-4. Are uncertainties carried into derived quantities (slope of Fig. 1d, comparison of the O-to-Cu contrast)? Source: C-UNCERTAINTY/2. Applies: Fig. 1(d), Fig. 2(c,d).
- P-5. Is the calibration described (bias, lateral scale, conductance scale, lock-in modulation, temperature)? Source: C-UNCERTAINTY/3. Applies: Methods; scale bars and axes of Figs. 2 and 3.
- P-6. Is there a control in which the pattern should be absent (for example the same tip on an s-wave superconductor, or the sample above Tc), and is it shown? Source: C-CONTROLS/1. Applies: Figs. 2 and 3; headline claims H2 and H4.
- P-7. For each headline interpretation, is each ordinary alternative tested by a measurement and not only argued? Source: C-CONTROLS/3. Applies: Josephson origin (Fig. 1); the origin of the O-site and Cu-site contrast (Figs. 2 and 3); the diagonal residual conductance.
- P-8. Is every step between raw data and plotted result described (normalization, background subtraction, smoothing, interpolation, map construction, offsets in the stacks)? Source: C-PROCESSING/1. Applies: Figs. 1(c,d), 2, 3.
- P-9. Is unprocessed data shown or available alongside the processed version for the headline results? Source: C-PROCESSING/2. Applies: Figs. 2 and 3.
- P-10. Does the claimed modulation survive reasonable changes in processing choices (modulation amplitude, set-point, map normalization)? Source: C-PROCESSING/3. Applies: Fig. 2.
- P-11. Does more than one independent kind of measurement support each headline claim? Source: C-EVIDENCE/2. Applies: H1, H2, H4.
- P-12. Does each conclusion in the abstract and summary correspond to a specific result, stated no more strongly than that result? Source: C-EVIDENCE/3. Applies: Abstract; Summary paragraph.
- P-13. Does any quoted or plotted value lie beyond established limits (for example Josephson coupling energy against thermal energy, or conductance values against the normal-state conductance)? Source: C-EVIDENCE/4. Applies: Fig. 1(c,d); Fig. 2.
- P-14. Does each quantity keep the same value and units wherever it appears (g0 units; lattice constant; gap values)? Source: C-CONSISTENCY/1. Applies: Figs. 1 to 4 and text.
- P-15. Can the numbers quoted be recomputed (R_J range from set-points; 1/R_J^2 range; coherence-peak energy against Delta0 + Delta_t; set-point 85 nA against the fit)? Source: C-CONSISTENCY/2. Applies: Fig. 1; Fig. 3(e); Fig. 4 caption.
- P-16. Do the figures show what the text says (axes, units, scale bars, legends)? Source: C-CONSISTENCY/3. Applies: all figures.
- P-17. Where panels are presented as separate measurements, do they show different data (the Fig. 2(c) profile along A against the Fig. 3(c,d) line scan along A)? Source: C-CONSISTENCY/4. Applies: Figs. 2(c) and 3(c-g).
- P-18. Is the number of independent units behind each result stated (samples, cleaves, tips, areas, maps)? Source: C-STATISTICS/1. Applies: all results.
- P-19. Are the choices that affect the result disclosed: how the representative sites, paths and the "selected O sites" were chosen; exclusions; how many maps were taken? Source: C-STATISTICS/3. Applies: Figs. 1(b), 2, 3.
- P-20. Is the scatter in the data what the measurement should give, and are calculated curves marked as such? Source: C-STATISTICS/4. Applies: Fig. 1(d); Fig. 2(c,d).

*Ad hoc items (techniques with no card; each names a benchmark source that goes through Phase 7 verification)*

- P-21. (ad hoc, JSTM) Is the Josephson origin of the zero-bias peak established by more than the conductance scaling, for example by the current-voltage characteristic, the temperature or tip-gap dependence, or the response to microwaves? Benchmark: Naaman, Teizer and Dynes, PRL 87, 097004 (2001), which used current-voltage fits and microwave response (citation to be recorded as C-002). Applies: Fig. 1(c,d); claim B-03.
- P-22. (ad hoc, JSTM) Is the junction regime (Josephson energy against kB T, environment impedance, critical current) estimated from the data, so that "phase-diffusive" is shown and not assumed? Benchmark: same source (its Eq. 1 for E_J and its fit parameters Z_env and T_n). Applies: Fig. 1; claims B-03 to B-05.
- P-23. (ad hoc, JSTM maps) Are set-point (tip-height) effects and a non-Josephson background removed or controlled when g0(r) is mapped (normalization by the junction conductance, background subtraction, constant resistance)? Benchmark: Choubey et al., PRB 96, 174523 (2017), on the set-point effect in conductance maps (C-006), and Wei et al., arXiv:2610.38421, whose Bi2212 map subtracts the conductance at +/-140 uV (C-003). Applies: Fig. 2; claims C-01 to C-04.
- P-24. (ad hoc, JSTM) Are tip quality and symmetry characterized, and is the pattern reproduced with other tips, areas or crystals? Benchmark: Hamidian et al., Nature 532, 343 (2016), Methods (several tips; C-010). Applies: Figs. 2 and 3; claims C-02, C-07.
- P-25. (ad hoc, STM registry) Is the lateral registry between the BiO-surface topography and the Cu and O sites of the CuO2 plane stated and justified? Benchmark: Wei et al. (Bi atoms directly above Cu; C-003) and Choubey et al. 2017 (apical O directly above Cu; C-006). Applies: Fig. 2(a,b); claim C-01.
- P-26. (ad hoc, calculation) Can the calculation be repeated from the description (tight-binding parameters, doping, tip height, mesh), is it compared with the data in the same quantity (|Ic|^2 against g0), and is an alternative (sign-preserving) pairing computed for contrast? Benchmark: Choubey and Hirschfeld, PRB 110, 184519 (2024), arXiv:2406.09878, which states its doping, gap, tip height and energy scales (C-001). Applies: Fig. 4; claims D-01 to D-06.
- P-27. (ad hoc, cuprate sample) Is the sample characterized (Tc, hole doping, composition) so that the gap, the tight-binding parameters and the pseudogap statement can be tied to it? Benchmark: Kendziora et al., PRB 56, 14717 (1997), and Liu et al., Chin. Phys. B 28, 077403 (2019), which report Tc and doping for Pb-substituted Bi2212 (C-005, C-016). Applies: Methods; Fig. 3(e); Fig. 4.

## Part B: Reference triage

**Record check method.** The 38 references that carry or could be given a DOI or arXiv number were looked up in one run of `scripts/verify_citations.py` (Crossref for DOIs, arXiv API for arXiv ids; DOIs for references printed without one were found by Crossref query). Result: 38 matches (first author and year agree for every one), 1 without identifier ([43]). No record carries a correction, expression of concern or retraction in Crossref ("updated-by" empty); OpenAlex shows `is_retracted: false` for the references whose abstracts were fetched. References [7] to [13] and [43] have no DOI or arXiv number in the paper and were not checked as records.

### Priority: high

| Ref | Role | Where cited | Record check | Notices | Why |
|---|---|---|---|---|---|
| [38] Choubey and Hirschfeld, PRB 110, 184519 (2024) | Theoretical basis of the calculation and of the sign-cancellation argument; comparison | p. 3 (interference), p. 4 (Eq. 1) | matches (doi:10.1103/PhysRevB.110.184519; arXiv:2406.09878) | none found | Theory behind H3 and H4 |
| [31] Naaman, Teizer, Dynes, PRL 87, 097004 (2001) | Basis of the phase-diffusive picture and the 1/R_J^2 test | p. 2-3 | matches (doi:10.1103/PhysRevLett.87.097004; arXiv:cond-mat/0103229) | none found | Basis of the analysis behind H1 |
| [43] Ivanchenko and Zil'berman, Sov. Phys. JETP 28, 1272 (1969) | Basis of the IZ expression for g0 | p. 3 | not checked (no identifier; searches in Crossref and OpenAlex found no record) | not checked | Cited with [31] for H1 |
| [45] Choubey et al., PRB 96, 174523 (2017) | Source of the Wannier functions | p. 4 | matches (doi:10.1103/PhysRevB.96.174523; arXiv:1706.10007) | none found | Key input of the calculation |
| [44] Drozdov et al., Nat. Commun. 9, 5210 (2018) | Source of the tight-binding parameters | p. 4 | matches (doi:10.1038/s41467-018-07686-w) | none found | Key input of the calculation |
| [46] Wei et al., arXiv:2610.38421 (2026) | Independent report cited in the note added; main outside support for H2 and H4 | p. 5 | matches (arXiv:2610.38421) | none found (preprint) | Corroboration of the headline pattern |

### Priority: medium

| Ref | Role | Where cited | Record check |
|---|---|---|---|
| [42] Liu et al., Chin. Phys. B 28, 077403 (2019) | Pb substitution suppresses the supermodulation; justifies the material choice | p. 2 | matches (doi:10.1088/1674-1056/28/7/077403; arXiv:1907.05683) |
| [32] Li et al., arXiv:2610.34382 (2026) | Precedent for the method on monolayer FeSe; sole support for the FeSe statement | p. 1-2 | matches (arXiv:2610.34382) |
| [39] to [41] Fournier et al.; Chong et al.; Kendziora et al. | Pb substitution and supermodulation, one of several supports | p. 2 | matches (three records: [39] C-035, [40] C-015, [41] C-005) |

### Priority: low (background)

- [1] to [6], [14], [15], [20] to [29]: background statements on d-wave pairing, phase-sensitive experiments, penetration depth, ARPES and STM. All records match; no notices. [29] is a paper on superconducting-tip quasiparticle tunneling [C-033], cited for "complementary approach".
- [16] to [19] (twisted cuprate junctions): background; records match.
- [30], [33] to [37]: prior JSTM experiment and theory, background; records match. [36] (Graham and Morr 2017) is a theory of an s-wave superconductor according to its abstract (see claim E-09).
- [7] to [13]: not checked (no identifier).

**Incomplete or placeholder citations in the text.** None found. Every bracketed number has an entry in the list.

**Relevant work the paper does not cite.**
- H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando and R. C. Dynes, Phys. Rev. B 80, 144506 (2009), arXiv:0909.3112 (the long version of [33]). A reader would expect it because it is the earlier Pb-tip Josephson STM study on Bi2212 and it states that this kind of experiment "relies on coupling to the s-wave component" of the order parameter, an ordinary alternative reason for a finite Josephson signal between an s-wave tip and a d-wave sample (record C-007).
