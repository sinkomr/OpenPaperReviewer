# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) electrostatic Schrödinger-Poisson / Thomas-Fermi device simulation; (2) an exhaustive forward-model search that inverts six observables to a source position and dipole (inverse problem by interval consistency); (3) validation with synthetic fluctuators; (4) point-charge two-site model of a TLF; (5) RF-reflectometry charge sensing and a detailed-balance extraction of the detuning lever arm (not done in this paper: taken from Ref. [15]).

Ad hoc items were written for techniques 2, 1 and 4 (the ones the headline localization rests on). Technique 3 is covered by an inverse-crime item under technique 2. Technique 5 belongs to Ref. [15]; its reading is Phase 4 work, not a checklist item.

Core-card items dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding: the work is one calculation against one dataset); C-STATISTICS item 4 (scatter against measurement noise: no scattered data are shown, only simulated regions). All other core items are kept.

### C-AVAILABILITY

- **P-1.** Are the data behind the main results (the six experimental numbers) available, and does the paper say where and in what form? Applies: Appendix A, p. 3 (values quoted from Ref. [15]), whole paper (no availability statement). Source: C-AVAILABILITY 1.
- **P-2.** Is the analysis code (simulation, interpolation, search) available, or is the analysis described in enough detail to write it again? Applies: pp. 2 to 3, App. C. Source: C-AVAILABILITY 2.

### C-UNCERTAINTY

- **P-3.** Does each reported quantity carry an uncertainty, and how was it obtained (the region, the 3 to 4 eÅ, the 200 µV, α_P = 0.053 eV/V)? Applies: Abstract, p. 3, p. 4, App. A. Source: C-UNCERTAINTY 1.
- **P-4.** Are uncertainties propagated into the derived quantities (the localization region, dipole range), including those from calibration (α_P, T_eff) and from model assumptions (εr, electron number, geometry)? Applies: p. 3 to 4, App. B. Source: C-UNCERTAINTY 2.
- **P-5.** Is the calibration of each quantitative measurement described (plunger lever arm, reflectometry conversion, T_eff in the detailed-balance fit)? Applies: p. 3. Source: C-UNCERTAINTY 3.

### C-CONTROLS

- **P-6.** Is there a comparison in which the claimed effect should be absent and is shown to be absent (a known-position TLF, a case in which the method returns no localization)? Applies: whole paper, Figs. 3, 7. Source: C-CONTROLS 1.
- **P-7.** For each headline interpretation (bulk-oxide origin, vertical orientation, charge trap ruled out), is every ordinary alternative tested by a calculation or measurement and not only argued? Applies: Abstract 4 to 5, App. A. Source: C-CONTROLS 3.

### C-PROCESSING (applies to the lever arms and shift taken from Ref. [15], and to the interpolation of simulated observables)

- **P-8.** Is each step between raw data and the quoted lever arms described well enough to repeat (detailed balance, T_eff, tunnel coupling, linear fit, interval construction)? Applies: p. 3. Source: C-PROCESSING 1.
- **P-9.** Are the unprocessed data shown or available for the results that carry the headline? Applies: Fig. 1(b), (c) are schematics only. Source: C-PROCESSING 2.
- **P-10.** Do the features the localization rests on survive reasonable changes in processing choices (grid spacing, interpolation order, interval-overlap rule, uncertainty inflation)? Applies: pp. 2 to 4, App. C. Source: C-PROCESSING 3.

### C-EVIDENCE

- **P-11.** For each tier-3 claim (here the 1 nm localization), is the evidence strong enough to exclude ordinary explanations? Applies: Abstract 4, p. 4. Source: C-EVIDENCE 1.
- **P-12.** Does more than one independent kind of measurement support each headline claim? Applies: whole paper (one TLF, one device, one method). Source: C-EVIDENCE 2.
- **P-13.** Does each conclusion in the abstract and conclusion correspond to a specific result, stated no more strongly? Applies: Abstract, Conclusion, p. 5. Source: C-EVIDENCE 3.
- **P-14.** Does any quoted or plotted value lie beyond an established limit (dipole 3 to 4 eÅ, λ_P = −5.6 µeV/mV, 200 µV shift)? Applies: pp. 3 to 4. Source: C-EVIDENCE 4.

### C-CONSISTENCY

- **P-15.** Does each quantity have the same value everywhere (the region, 3 to 4 eÅ, uncertainties 50/20 µV, 1/0.1 µeV/mV)? Applies: Abstract, Intro, Results, captions. Source: C-CONSISTENCY 1.
- **P-16.** Can the derived numbers be recomputed from the values given (200 µV × 0.053 eV/V, region sizes, unit conversions)? Applies: pp. 3 to 4. Source: C-CONSISTENCY 2.
- **P-17.** Does each figure show what the text says, with axes, units, scales and legends that allow checking? Applies: Figs. 2 to 8. Source: C-CONSISTENCY 3.
- **P-18.** Where panels are presented as separate results, do they show different data? Applies: Figs. 2, 3, 7. Source: C-CONSISTENCY 4.

### C-STATISTICS

- **P-19.** Is the number of independent units stated with what counts as one (one TLF in one device; four plus one synthetic TLFs)? Applies: whole paper, App. D. Source: C-STATISTICS 1.
- **P-20.** Are conclusions based on sizes of effects with intervals, and not only on pass/fail thresholds (consistent / not consistent)? Applies: pp. 3 to 4. Source: C-STATISTICS 2.
- **P-21.** Are analysis choices that affect the result disclosed (grid, orientations, search box, which gates, how the displayed example was chosen)? Applies: p. 2 to 3, p. 4. Source: C-STATISTICS 3.

### Ad hoc

- **P-22 (ad hoc; inverse problem).** Is the stated localization region given a stated joint confidence, obtained by combining the experimental and model uncertainties of all six observables, and not only by intersecting separate intervals? Applies: pp. 3 to 4, Abstract 4. Benchmark: JCGM 101:2008, Supplement 1 to the GUM (propagation of distributions by a Monte Carlo method), BIPM. Status: benchmark to be verified in Phase 7.
- **P-23 (ad hoc; inverse problem).** Is the inversion validated with data generated by a model different from the one used to invert, or with perturbed model parameters, and with a coverage statistic over many synthetic cases, so that agreement is not an artefact of using one forward model for both ("inverse crime")? Applies: Figs. 3, 7, App. D. Benchmark: A. Wirgin, The inverse crime, arXiv:math-ph/0401050 (2004). Status: benchmark to be verified in Phase 7.
- **P-24 (ad hoc; simulation).** Is the sensitivity of each simulated observable to the uncertain device inputs (geometry, layer thicknesses, dielectric constants, charge occupancy, Thomas-Fermi approximation for few-electron dots) shown over the search domain and not along one linecut? Applies: App. B, Fig. 6. Benchmark: A. Saltelli et al., Global Sensitivity Analysis: The Primer (Wiley, 2008). Status: benchmark to be verified in Phase 7.
- **P-25 (ad hoc; simulation).** Is the oxide dielectric constant used consistent with reported values for ALD alumina? Applies: p. 2, App. B (εr = 10, with 8 tested). Benchmark: J. D. Groner et al., Electrical characterization of thin Al2O3 films grown by atomic layer deposition on silicon and various metal substrates, Thin Solid Films 413, 186 (2002). Status: benchmark to be verified in Phase 7.
- **P-26 (ad hoc; TLF model).** Is the assumed TLF model (two-site monopole, dipole 1 to 10 eÅ, orientation along coordinate axes) consistent with what is known about two-level defects in amorphous dielectrics, including dipole magnitudes and that a real defect may have an oblique dipole? Applies: pp. 2, 4, App. A. Benchmark: C. Müller, J. H. Cole, J. Lisenfeld, Towards understanding two-level-systems in amorphous solids: insights from quantum circuits, Rep. Prog. Phys. 82, 124501 (2019). Status: benchmark to be verified in Phase 7.

## Part B: Reference triage

References cited in the text are [1] to [18]. The reference list also holds [19] to [36], which no sentence in the paper cites (see "Incomplete citations" below). Record checks of [1] to [18] and [22] were run with `scripts/verify_citations.py` on DOI or arXiv identifiers found by a Crossref search on the printed bibliographic data (the paper prints no DOI). All 19 records match the reference text: first author, year and title agree (for [8] and [22] the printed reference has no title, so title agreement was not tested; the journal, volume, page and year agree). Notices come from the Crossref records returned in the same search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ye et al., PRB 110, 235305 (2024) | Source of every experimental input: the gate-referred shift, five detuning lever arms, the device, the occupancy | p. 2 (×3), p. 3 (×6), App. A, B | matches (doi:10.1103/physrevb.110.235305) | none found | high |
| [3] Rojas-Arias et al., PRL 136, 027001 (2026) | Prior-art statement that noise-correlation location estimates depend on dipole orientation, magnitude and depth; comparison for novelty | p. 1, p. 2 | matches (doi:10.1103/glp5-bb5b) | none found | medium |
| [14] Asaad et al., Nature 579, 205 (2020) | Sole support for "Related electrostatic triangulation methods have also been used to locate individual donors in silicon" | p. 1 | matches (doi:10.1038/s41586-020-2057-7) | none found | medium |
| [16] Kępa et al., APL 123, 034005 (2023) | Basis of the point-charge two-site TLF treatment; prior use of chemical-potential shifts | p. 2 (×2) | matches (doi:10.1063/5.0151029) | none found | medium |
| [17] Sarabi et al., PRL 116, 167002 (2016) | Basis of the monopole-moving-between-two-locations treatment | p. 2 | matches (doi:10.1103/physrevlett.116.167002) | none found | medium |
| [18] Hung et al., PRApplied 17, 034025 (2022) | Source of the "range consistent with what has been measured experimentally" for the dipole displacement (1 to 10 Å) | p. 2 | matches (doi:10.1103/physrevapplied.17.034025) | none found | medium |
| [2] Connors et al., PRB 100, 165305 (2019) | One of several supports for the sensor-flank measurement of the gate-referred shift; thin gate dielectric and charge noise; TLF-dominated noise | p. 1, p. 3 | matches (doi:10.1103/physrevb.100.165305) | an erratum to the paper is on its record: PRB 102, 039902 (2020), doi:10.1103/physrevb.102.039902 (reason not read) | medium |
| [8] Ye, Ellaboudy, Nichol, PRApplied 23, 044063 (2025) | Stabilisation of individual fluctuators; sensor measurement technique | p. 1, p. 3 | matches (doi:10.1103/physrevapplied.23.044063) | none found | low |

Background, low priority, one line: [1] Yoneda 2018, [4] Dumoulin Stuyck 2024, [5] Reed 2016, [6] Russ 2015 (an erratum is on its record, PRB 92, 239905), [7] Shim 2016, [9] Paquelet Wuetz 2023 (an Author Correction is on its record: Nat. Commun. 14, 2023, doi:10.1038/s41467-023-37548-z), [10] Varley 2023, [11] Hua 2005, [12] Lee 2003, [13] Simoen 2006. All records match as cited. [9] supports a background sentence only ("improved structural quality achieved by reducing the silicon quantum well thickness"); no claim leans on it for a result.

### Incomplete or placeholder citations

- References [19] to [36] have list entries and no citation anywhere in the text. Their records were not checked, because no statement leans on them, except [22], which matches arXiv:2311.00084 ("NoMoPy: Noise Modeling in Python", first author Albrecht, 2023). The text may be a trimmed version of a longer one.
- Of these, [35] (JCGM 100:2008, the GUM) is printed with its title; the text never invokes it, and the uncertainty budget in App. B cites no uncertainty-evaluation standard.
- No "[ref]" placeholders were found in the text.

### Relevant uncited work

- C. Müller, J. H. Cole, J. Lisenfeld, Rep. Prog. Phys. 82, 124501 (2019): the standard review of two-level defects in amorphous solids, with defect dipole moments and models; a reader would expect it for the TLF model and the dipole range. Status: to verify (P-26).
- A. Wirgin, arXiv:math-ph/0401050: standard statement of the "inverse crime" for the synthetic-validation design (P-23).
No other specific source is named.

Phase 1 summary: 26 checklist items (21 core, 5 ad hoc); 19 record checks run, all matching; 8 references with a deep-dive candidate; notices: two errata and one author correction on background or medium references, none on the paper itself.
