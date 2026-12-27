# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: powder XRD with Le Bail refinement; EDS/SEM; ZFC/FC magnetization and M(H) (two of four samples); low-field M(H) determination of Hc1 with demagnetization correction (two samples); specific heat (Debye–Sommerfeld fit, equal-entropy Tc, α-model fit); four-probe resistivity, midpoint Tc, resistive Hc2; derived-parameter analysis (inverted McMillan λ, DOS, GL ξ, λ, κ, Hc, Pauli limit). Ad hoc items were written for the XRD/EDS phase-purity evidence, for the magnetization and Hc1 analysis, for the specific-heat analysis, for the resistive transition and for the derived parameters. No ad hoc items were written for the Debye–Sommerfeld lattice fit or the GL Hc2 interpolation beyond what is included below.

Source key: card id and item number (for example C-UNCERTAINTY.1), `ad hoc`, or `user` (none: standard review). Core-card items that do not apply are listed at the end.

### Core-card items

| Item | Question | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY.1 | Data availability, p. 9 ("upon reasonable request") |
| P-2 | Is the analysis described precisely enough to repeat (fit ranges, constraints, the α-model implementation, how Hc1, N and Hc2 were obtained)? | C-AVAILABILITY.2 | pp. 3–7 |
| P-3 | Is an uncertainty stated for each measured or derived quantity that a conclusion uses (Tc, Hc2, γn, ΘD, λe-ph, ΔC/γnTc, κ, Hc), and what does it include? | C-UNCERTAINTY.1 | Table I, pp. 3–8 |
| P-4 | Are uncertainties carried through the chain γn, β3 → ΘD → λ → DOS and Hc1, Hc2 → ξ, λ, κ, Hc? | C-UNCERTAINTY.2 | pp. 4–7 |
| P-5 | Is calibration described (thermometry, addenda, sample mass, resistivity geometry, magnetometer, N)? | C-UNCERTAINTY.3 | pp. 2–4 |
| P-6 | Is there a comparison in which each effect should be absent (normal-state data in field for γn; a non-superconducting reference; background subtraction)? | C-CONTROLS.1 | pp. 4–5 |
| P-7 | For each headline interpretation (resistive Tc excess, bulk superconductivity, weak coupling, σ-phase stability/VEC, SOC trend) is each ordinary alternative excluded by a measurement? | C-CONTROLS.3 | pp. 6–9 |
| P-8 | Is every processing step described (Cel subtraction, N correction, Hc1 onset, Tc constructions)? | C-PROCESSING.1 | pp. 3–5 |
| P-9 | Are unprocessed data available (raw M, C, ρ)? | C-PROCESSING.2 | p. 9 |
| P-10 | Are the results robust to processing choices (fit range of C/T, Tc criterion, Hc1 criterion, GL extrapolation range)? | C-PROCESSING.3 | pp. 3–7 |
| P-11 | Is the strength of evidence in proportion to the size of each claim (single sample per composition; "establish", "demonstrate", "model system")? | C-EVIDENCE.1 | abstract, p. 9 |
| P-12 | Are there independent lines of evidence for bulk superconductivity, gap structure and the Tc differences? | C-EVIDENCE.2 | pp. 3–8 |
| P-13 | Are conclusions matched to results (for all compounds vs. two of four samples)? | C-EVIDENCE.3 | abstract, p. 9 |
| P-14 | Are quoted values beyond established limits or benchmarks (BCS ratios; Hc2 versus Pauli field; Debye temperatures)? | C-EVIDENCE.4 | pp. 5–7 |
| P-15 | Are the same samples and values named and numerically identical wherever they appear (Tc, Hc1, Hc2, VEC)? | C-CONSISTENCY.1 | whole paper |
| P-16 | Can the derived numbers be recomputed from the inputs? | C-CONSISTENCY.2 | Table I, Eqs. 1–7 |
| P-17 | Do the figures show what the text says (labels, axes, panel values vs. text)? | C-CONSISTENCY.3 | Figs. 2–6 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY.4 | Figs. 3–4, 6 |
| P-19 | Are sample size and the unit of replication stated and adequate (one sample per composition; three EDS points)? | C-STATISTICS.1 | pp. 2–3 |
| P-20 | Are effect sizes and not only thresholds given (differences of Tc between probes, with spread)? | C-STATISTICS.2 | pp. 6, 8 |
| P-21 | Is scatter in the data consistent with the stated measurement noise and stated fit uncertainties? | C-STATISTICS.4 | Figs. 3–4 |

### Ad hoc items

Source labels C-001 to C-005 refer to the citations table (`citations.json`); they were opened in this run in Phase 4. C-006 is a source whose record was checked but whose content was not read.

| Item | Technique | Question | Benchmark source |
|---|---|---|---|
| P-22 | XRD / EDS phase purity | Does the evidence (lab XRD, Le Bail, EDS on three spots) support "single-phase" and a "narrow" σ-phase window, and is the V content of the MEA consistent with the stated 6 at.% window? | C-001 (Re–Mo σ-phase synthesis and phase purity reported with Rietveld refinement, annealing and EDX; Re loss during arc melting) |
| P-23 | XRD / EDS | Is a stated stability range of the σ phase supported by off-composition samples or phase-diagram data shown or cited? | C-001; the paper's own refs. [2, 27–30] (not opened; see Part B) |
| P-24 | Magnetization | Is the shielding fraction independent of the choice of N, and is N given from the sample geometry? | C-005 (effective demagnetizing factors from sample shape) |
| P-25 | Hc1 determination | Is the onset-of-flux-penetration method (Ref. [32]) used within the regime it was demonstrated in (negligible demagnetization, single crystals), and are demagnetization and pinning effects on a polycrystal with N ≈ 0.5 handled? | C-003 |
| P-26 | Hc1 / GL parameters | Is the penetration depth formula the same as the one in the cited source (with or without the + ½ term), and are Hc1, Hc2, ξ, λ, κ and Hc mutually consistent with the thermodynamic Hc from γn and Tc? | C-003; weak-coupling BCS condensation energy (calculation in Phase 3) |
| P-27 | Specific heat | Do the fits reach low enough T/Tc and describe the data near Tc, so that the gap structure and ΔC/γnTc are determined by data and not by the model? | C-001 (low-temperature electronic specific heat and equal-entropy Tc for Re–Mo alloys); C-002 (α-model fits of Re-based alloys) |
| P-28 | Specific heat | Is the transition width, and so the possibility of a Tc distribution or a minority volume fraction, quantified (ΔC/γnTc below 1.43)? | C-001, C-002 |
| P-29 | Resistive Tc | Can surface superconductivity raise the zero-field Tc above the bulk Tc? | C-004 (Saint-James–de Gennes limit Hc3 = 1.695 Hc2) |
| P-30 | Resistive Tc | Is a minority or filamentary phase excluded by a measurement (microstructure, EDS maps, magnetization of that phase, volume fraction)? | none needed: matter of logic (C-CONTROLS.3) |
| P-31 | Derived parameters | Is λe-ph, derived from Tc by inverting McMillan with an assumed μ*, treated as independent evidence of coupling strength or of a Tc trend? | inverted McMillan formula (the paper's Ref. [34], record checked only: C-006) |
| P-32 | VEC argument | Does a VEC correlation with Tc hold across the samples quoted, and is the comparison with Refs. [52, 53] like-for-like (structure type, VEC range)? | C-002; C-012 |

Items from the core cards dropped as not applicable: C-CONTROLS.2 (protection against expectation: randomization/blinding does not apply to measurements of a fixed material sample; no human or animal subjects, and no analysis choice depends on an outcome label); C-STATISTICS.3 (analysis choices disclosed: folded into P-2 and P-10 because no hypothesis testing is used).

## Part B: Reference triage

The paper has 53 references. Records: 34 references have a DOI that was derived from the hyperlinks in the PDF and the lookup (Crossref) was run on them; all 34 match first author, year and (where the record gave one) title. (Two lookups initially mismatched because the reviewer swapped two DOIs, [16] and [41], when preparing the list; after correcting the swap both match.) No correction or retraction notice was returned for any of them. References [9, 11, 15, 17, 18, 19, 21, 22, 26, 28, 30, 33, 35, 36, 39, 40, 42, 44, 48] have no derived identifier and were not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Shang et al., Re1−xMox alloys, PRMaterials 3, 024801 (2019) | one of several supports for σ-phase superconductivity; implicit comparison for "comparatively little attention" | p. 1 (twice), p. 6 | matches | none found | high (context of a novelty claim: it reports a β-CrFe Re–Mo alloy) |
| [53] Li et al., SST 38, 055010 (2025) | comparison/benchmark for VEC–Tc trend | p. 9 | matches | none found | high (VEC discussion supports a headline interpretation) |
| [52] Chen et al., Acta Mater. (2025) | comparison/benchmark for VEC–Tc trend | p. 9 | matches | none found | medium (opened in Phase 7: C-012) |
| [32] Xu et al., PRB 105, 214526 (2022) | basis of the Hc1 method | p. 3 | matches | none found | high (supplies the method behind Hc1, λ, κ, Hc) |
| [46]–[48] surface superconductivity (Han et al.; Tsindlekht et al.; Kushwaha et al.) | sole support for the surface-superconductivity explanation of the higher resistive Tc | p. 6 | [46], [47] match; [48] not checked | none found | high for [46] (main support for a headline interpretation); medium for [47], [48] |
| [2, 27–30] Joubert; Jorda and Müller; Bucher et al.; Knapton; Roberts | support for the narrow σ-phase windows and for Tc "reported in literature" | p. 1, p. 4 | [2], [27], [29] match; [28], [30] not checked | none found | medium (not obtainable in full text, see Phase 4) |
| [34] McMillan, PR 167, 331 (1968) | basis of the λe-ph calculation | p. 4 | matches | none found | medium |
| [36] Padamsee et al., J. Low Temp. Phys. | basis of the α-model fit | p. 5 | not checked | – | medium |
| [45] Cohen et al., PRL 19, 840 (1967) | explanation of the negative resistivity slope | p. 6 | matches | none found | medium |
| [31] Klimczuk and Cava, PRB 70, 212514 (2004) | Tc definition for magnetization | p. 3 | matches | none found | low |
| [35] Tinkham; [51] Klimczuk et al., PRL 99, 257004 | GL relations (ξ, λ, κ, Hc) | pp. 5–7 | [51] matches; [35] not checked | none found | medium (formulas; recomputed in Phase 3) |
| [49, 50] Chandrasekhar; Clogston (Pauli limit) | Pauli limit formula | p. 7 | match | none found | low |
| [37] BCS | weak-coupling ratio 1.74 | p. 5 | matches | none found | low |

Background (low priority, records match unless stated): [1, 3–8, 10, 13–14, 16, 20, 23–25, 38, 41, 43]; not checked: [9, 11, 15, 17–19, 21, 22, 26, 28, 30, 33, 39, 40, 42, 44, 48].

Incomplete or placeholder citations in the text: none found. Reference [26] is printed with a truncated author list in the PDF text layer ("Pavan Kumar Meena, Arushi, … Singh").

Relevant work not cited (only where a specific source can be named): none added; no source was named for this review beyond those opened in Phase 4 (C-004 for the surface-superconductivity limit, C-005 for demagnetization).

## Reading list for Phase 4 (set after Phase 2)

[12] (C-001), [53] (C-002), [32] (C-003), [46] (attempt; C-007), plus the opened sources C-004 (Hc3 limit) and C-005 (demagnetization), which support Phase 3 judgements. Roberts [30] and Jorda–Müller [27] are attempted as the supports for "Tc in good agreement with literature" and the narrow stability range; if they cannot be opened they remain unverified.
