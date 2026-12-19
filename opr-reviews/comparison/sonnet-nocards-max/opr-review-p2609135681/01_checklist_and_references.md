# Phase 1: Checklist and reference triage

## Part A: Checklist

**Sources of items.**

1. Core cards: all seven are used (`references/checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md`, `statistics.md`). Their benchmark sources are not relied on for any verdict in this review and are therefore not entered in the citations table.
2. Technique and claim cards: **no technique cards installed (ablation)**. None selected. The techniques used in the paper, all of which therefore count as techniques with no card, are: (a) reactive dc sputtering with nitrogen ion-beam assistance (end-Hall source) to grow thin films; (b) four-probe dc transport in a PPMS, with a dilution refrigerator for some films; (c) θ–2θ X-ray diffraction; (d) cross-section SEM with a column-width measurement; (e) extraction and model fitting of the upper critical field Hc2(T); (f) analysis of R(T) as variable-range hopping (Mott, Efros–Shklovskii, Arrhenius); (g) profilometer thickness.
3. User concerns: none. The request said to do a standard review, so there is nothing to restate and no item is tagged `user`.

**Items dropped as not applicable:** none dropped from the list, so that every item gets an answer in Phase 5. Two are kept in a changed form and say so: P-7 (randomisation and blinding do not apply in their usual sense to a growth-and-transport study; the item is kept for the analysis choices that can be made after seeing the data) and P-12 (the paper has no tier-3 claim, so the answer will be "not applicable").

The `ad hoc` items cover the three techniques on which the headline claims turn: the hopping analysis (P-24 to P-26), the upper-critical-field analysis (P-27 to P-29) and the growth and composition of the films (P-30 to P-32). Each names a benchmark source from the citations table. Every benchmark source named here (C-001, C-002, C-003, C-005, C-008, C-009, C-010, C-011, C-019) was opened in this run, to the access level shown in the citations table (full text for C-001, C-002, C-003, C-010 and C-011; abstract for C-005, C-008, C-009 and C-019), so none of these items is an unverified judgement.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–8 available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Whole paper; no statement |
| P-2 | Is the analysis (Tc and Hc2 criteria, T0 extraction, fit windows, smoothing, column-width measurement) described precisely enough to be repeated? | C-AVAILABILITY 2 | Secs. II–III; Figs. 3–8 |
| P-3 | Does each headline quantity (R□, Tc, T0, n, µ0Hc2(0), ξ(0), column width, peak position) carry an uncertainty, and is its derivation stated? | C-UNCERTAINTY 1 | Figs. 1–8; abstract |
| P-4 | Are uncertainties carried into derived quantities (ξ(0) from Hc2(0); T0 from slopes; extrapolated Hc2(0); lattice spacing from peak angle)? | C-UNCERTAINTY 2 | Sec. III; Figs. 2, 4, 7 |
| P-5 | Is calibration described: thermometry (PPMS and dilution refrigerator), sheet-resistance geometry, profilometer thickness, XRD zero and alignment, SEM scale? | C-UNCERTAINTY 3 | Sec. II; Figs. 1–3 |
| P-6 | Is there a control comparison for each main result: a film grown without the ion beam, a reference for XRD peak position, a comparison of alternative functional forms for R(T) and Hc2(T)? | C-CONTROLS 1 | Intro; Figs. 2, 4, 5 |
| P-7 | Were fit windows, representative films and exclusions fixed in advance or disclosed (changed form: randomisation and blinding as such do not apply to this design)? | C-CONTROLS 2 | Figs. 4–8 |
| P-8 | For each headline interpretation (disorder-driven localization; decoupling of Tc from localization; non-WHH Hc2; no structural change), is every ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | Abstract; Sec. III; Conclusion |
| P-9 | Is every step from raw data to plotted result described: normalisation, the "midpoint" criterion, the definition of Tc, the smoothing of "ZrN15", T0 fit windows? | C-PROCESSING 1 | Figs. 1, 4–8 |
| P-10 | Is the unprocessed data shown or available next to the processed version for the headline results (R(T) curves, Hc2 transitions, XRD scans)? | C-PROCESSING 2 | Figs. 2, 4–6 |
| P-11 | Do the features the claims rest on survive reasonable changes in processing: T0 against fit window (5–50 K and 15–50 K), Hc2 against the transition criterion, the function used for Hc2? | C-PROCESSING 3 | Figs. 4, 5, 7, 8 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim in the registry |
| P-13 | Does more than one independent kind of measurement support each headline claim (hopping regime; localization; decoupling; Hc2(0); ξ)? | C-EVIDENCE 2 | Headline claims |
| P-14 | Does each sentence of the abstract and of the Conclusion correspond to a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any quoted or plotted value lie beyond an established limit (extrapolated Hc2(0) against the Pauli paramagnetic limit; T0 against typical VRH values; resistivity against epitaxial ZrN) and is it discussed? | C-EVIDENCE 4 | Fig. 4b; Fig. 7; Sec. III |
| P-16 | Does each quantity have the same value wherever it appears (power density, deposition temperature, base temperature, T0 fit window, power labels in Figs. 7 and 8, range of R□)? | C-CONSISTENCY 1 | Sec. II; Table I; Figs. 1–8 |
| P-17 | Can the derived numbers be recomputed (ξ(0) from Hc2(0); R² values; spans in R□ and T0)? | C-CONSISTENCY 2 | Sec. III; abstract |
| P-18 | Does each figure show what the text says (Fig. 4a against 4b; Fig. 6 against the text on VRH ranges; Fig. 7 against the "superconducting samples" statement; Fig. 3 scale bars)? | C-CONSISTENCY 3 | Figs. 3, 4, 6, 7 |
| P-19 | Where panels or figures are presented as separate measurements (Figs. 2 traces, 3a–c, 5 against 6, 7 against 8), do they show different data? | C-CONSISTENCY 4 | Figs. 2, 3, 5–8 |
| P-20 | Is the number of independent samples behind each result stated, with the unit of replication (films in Figs. 2, 3d, 7, 8; one film in Figs. 4–6)? | C-STATISTICS 1 | All figures |
| P-21 | Are conclusions based on effect sizes with uncertainties (strength of the T0–R□ correlation; absence of Tc–T0 correlation; n, Hc2(0), ξ(0)) and not only on visual impression or R²? | C-STATISTICS 2 | Figs. 4, 7, 8 |
| P-22 | Are the analysis choices that affect the result (which films are shown, fit windows, models compared, films left out of Fig. 8) disclosed? | C-STATISTICS 3 | Figs. 4–8 |
| P-23 | Is the scatter what the measurement should give (T0 at fixed R□; Tc values clustered at a few levels; smoothness of curves)? | C-STATISTICS 4 | Figs. 5–8 |
| P-24 | Is the fitted window one in which ln R varies by a large factor with T0 ≫ T, as the Mott derivation for exponentially varying resistances requires, and are the fitted T0 values of the size reported in VRH studies? | ad hoc; benchmark C-010 (Meir), C-011 (Jenderka et al.) | Figs. 5–7; abstract |
| P-25 | Is the exponent 1/4 tested against other exponents and forms (free exponent, logarithmic, 1/2, power law, local-slope analysis) over the window, and is the 15–50 K window justified? | ad hoc; benchmark C-011, C-019 (Baturina et al.) | Fig. 5; Sec. III |
| P-26 | Are T0 and the localization length it implies consistent with the film's microstructure (column width ≈ 25 nm, ξ(0) ≈ 7 nm), and with the claim that hopping occurs across intercolumnar boundaries? | ad hoc; benchmark C-011 (T0 = 21.2/(kB a³ N(EF))) | Figs. 3, 7; Sec. III |
| P-27 | Is the Hc2 criterion applied consistently, with the transition curves shown so that the criterion can be checked against the plotted Hc2(T)? | ad hoc; benchmark C-001 (same-group IBAS TiN study) | Fig. 4a, 4b |
| P-28 | Before concluding that WHH does not describe the data, was the full WHH form with Pauli paramagnetism and spin-orbit scattering fitted or at least compared with the Pauli limit? | ad hoc; benchmark C-008 (WHH III) | Eq. (2); Fig. 4b |
| P-29 | Does the fitted range (T/Tc ≥ 0.64, fields ≤ 5 T) discriminate between models whose zero-temperature extrapolations differ by a factor of two, and are parameter uncertainties and correlations reported? | ad hoc; benchmark C-009 (Helfand–Werthamer II) | Fig. 4b; abstract |
| P-30 | Is film composition (N/Zr ratio, oxygen content) measured and related to nitrogen flow, power and substrate temperature, given that ZrNx properties are governed by nitrogen content? | ad hoc; benchmark C-003 (Chen et al.) | Secs. II–III; Conclusion |
| P-31 | Is the effect of the ion beam separated by a control grown without it under otherwise identical conditions, before attributing structure or Tc to IBAS? | ad hoc; benchmark C-001, C-002 (IBAS against conventional sputtering in TiN and NbN) | Intro; Conclusion |
| P-32 | Is the dependence on each growth parameter (nitrogen flow, power, deposition temperature) separated from the others, with enough films at fixed other parameters and unlabelled series identified? | ad hoc; benchmark C-005 (May et al.) | Figs. 1, 6–8; Table I |

## Part B: Reference triage

Record check method: the 34 distinct references that carry a DOI were checked with `scripts/verify_citations.py` (Crossref records). Result: all 34 match on first author, year and title; the only notice found is the erratum attached to [23]. The output is kept in the work folder (`web/paper_refs_verify.json`).

### References leaned on by a claim, a number, a method or the theory

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Potjan et al., Appl. Phys. Lett. 123, 172602 (2023) | comparison or benchmark; source of the number "7 nm reported for reactively sputtered ZrN" | Sec. III, ξ(0) paragraph; also in the group [7–10] in the Introduction | matches (doi:10.1063/5.0176060) | none found | high |
| [26] Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | theoretical basis of Eq. (2) and of the WHH comparison | Sec. III, before Eq. (2) | matches | none found | high |
| [27] Helfand and Werthamer, Phys. Rev. 147, 288 (1966) | theoretical basis of Eq. (2) | Sec. III, before Eq. (2) | matches | none found | high |
| [24] Bardeen, Cooper, Schrieffer, Phys. Rev. 108, 1175 (1957) | theoretical basis: cited for the parabolic "BCS/Gorter–Casimir interpolation" of Eq. (1) | Sec. III, after Eq. (1) | matches | none found | high |
| [25] Gorter and Casimir, Physica 1, 306 (1934) | theoretical basis of Eq. (1) | Sec. III, after Eq. (1) | matches | none found | high |
| [23] Anders, Thin Solid Films 518, 4087 (2010) | basis of a method: the structure-zone diagram used to classify the SEM images | Sec. III, SEM paragraph (cited in the text as "Anders, 2009") | matches; year 2009 in the text, 2010 in the list | erratum: "Corrigendum to “A structure zone diagram including plasma-based deposition and ion etching” [Thin Solid Films 518 (2010) 4087–4090]", Thin Solid Films 808, 140574 (Nov 2024), doi:10.1016/j.tsf.2024.140574 (Crossref "update-to", type erratum, source publisher); the stated reason was not reachable | high |
| [4] Draher et al., Sci. Rep. 13, 6315 (2023) | one of several supports: IBAS Tc increase and "texture"; justification of the choice of IBAS | Introduction [4–6] and [4,18]; Sec. III [4,18] (three places) | matches | none found | medium |
| [18] Polakovic et al., APL Mater. 6, 076107 (2018) | one of several supports: same statements | Introduction [4,18]; Sec. III [4,18] | matches | none found | medium |
| [28] May et al., AIP Adv. 14, 125327 (2024) | one of several supports for "lower deposition temperatures lead to more insulating behavior" | Sec. III, after Fig. 6 | matches | none found | medium |
| [29] Chen et al., Sci. Bull. 68, 674 (2023) | one of several supports for the same statement | Sec. III, after Fig. 6 | matches | none found | medium |
| [19] and [20] Liang and Dai, Scanning 2023, 3604077 | one of several supports for "nitrogen-rich ZrNx films with enhanced disorder" ([20] is a duplicate entry of [19] with a URL added) | Sec. III, two places [19–22] | matches | none found | medium |
| [21] Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001) | one of several supports (a TiN study) | Sec. III [19–22] | matches | none found | medium |
| [22] Pilloud et al., Surf. Coat. Technol. 174-175, 338 (2003) | one of several supports; same paper as [1] | Sec. III [19–22] | matches | none found | medium |
| [15] Dobrev, Thin Solid Films 92, 41 (1982); [16] Hibbs et al., Thin Solid Films 122, 115 (1984); [17] Hirsch and Varga, Thin Solid Films 69, 99 (1980) | sole support for the statement that IBAS improves densification, adhesion, voids and texture; justification of the choice of IBAS | Introduction, paragraph 3 | match (all three) | none found | medium |

### Background references (one line, low priority)

[1]–[3], [5]–[7], [9]–[14]: background on industrial uses of nitrides, TiN devices and ZrN as conductor or dielectric; all records match and none carries a notice. ([1] is the same paper as [22], which is listed above.) [30]–[36] are in the reference list but are never cited in the text; their records all match and none carries a notice.

### Incomplete or placeholder citations

- No "[ref]" placeholder and no citation without an entry in the list.
- [19] and [20] are the same paper; [1] and [22] are the same paper.
- [30]–[36] (seven entries) are never cited in the text, although [32] (conduction mechanisms in ZrNx), [33] (electronic inhomogeneity in room-temperature ZrNx) and [34] (hopping conduction in zirconium oxynitride) bear directly on the hopping and inhomogeneity discussion.
- The text cites "Anders, 2009" while the list gives 2010.
- The paper cites no theory source for Mott or Efros–Shklovskii hopping, for the interpretation of T0, or for the grain-boundary-scattering statement.

### Relevant work the paper does not cite

Each is a specific source that a reader would expect, and each went through the same verification as every other source (abstract opened; see the citations table).

1. Ivry et al., Phys. Rev. B 90, 214515 (2014), arXiv:1407.5945 (C-018): universal scaling of Tc with sheet resistance and thickness in thin films near the superconductor–insulator transition, including NbN. The paper relates Tc only to T0 and never plots Tc against R□ or compares with this scaling; the authors' own earlier paper [4] cites it (the text of C-001 uses the scaling to analyse Tc against sheet resistance).
2. Baturina et al., JETP Lett. 88, 752 (2008), arXiv:0810.4351 (C-019): R(T) of a TiN film near the disorder-driven superconductor–insulator transition crosses from logarithmic to activated behaviour with variable-range hopping only "squeezing in between"; relevant to which functional forms must be excluded before a Mott exponent is assigned.
3. Beloborodov et al., Rev. Mod. Phys. 79, 469 (2007), arXiv:cond-mat/0603522 (C-020): review of granular metals in which the intergranular coupling tunes a system from metal to insulator and, for superconducting grains, through a superconductor–insulator transition; relevant to the proposed picture of Tc set inside columns and hopping set at the boundaries.
4. Chen et al. [29] (C-003) is cited, but for deposition temperature; its principal result, that nitrogen content tunes ZrNx from a superconducting dome to a strongly insulating phase, is the closest earlier demonstration of the paper's tunability claim and is not discussed.
5. Meir, Phys. Rev. Lett. 77, 5265 (1996) (C-010) and Jenderka et al., Phys. Rev. B 88, 045111 (2013) (C-011) are not "uncited relevant work" in the sense of an expected citation; they are the benchmark sources this review uses for the hopping items P-24 to P-26 because the paper cites none.
6. Mott and Efros–Shklovskii theory: the original sources were not opened in this run and are therefore not named as verified; no verdict rests on them.

### Reading list for Phase 4 (fixed here, extended after Phase 2)

High: [8], [23], [24], [25], [26], [27]. Medium, read because a verdict rests on them: [4], [18], [19], [28], [29]. Sources not reachable are recorded as such in Phase 4 (see the "Could not access" verdicts); [15]–[17] and [22] could not be opened.
