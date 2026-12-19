# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was done in the main agent.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- T-STM-STS, `references/checklists/physics/condensed-matter/stm-sts.md`: the paper's evidence is STM topography, tunneling spectra and conductance maps.
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md`: the main sample is an MBE-grown monolayer film.
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md`: the headline rests on maps from a few fields, tips and (unstated) films.
- T-IMAGE-ANALYSIS, `references/checklists/physics/methods/image-analysis.md`: the paper extracts periodicities, Fourier peaks and line-cut values from scanned maps.

Considered and not selected: T-CRYOGENICS-THERMOMETRY (no claim depends on the millikelvin temperature value or a temperature dependence), CL-SUPERCONDUCTIVITY (no new superconductor or Tc is claimed; the 58 K gap-closing temperature is characterization), CL-EXOTIC-GROUND-STATES (pairing symmetry of a known superconductor; covered by ad hoc items), T-FIRST-PRINCIPLES-EVIDENCE (the model is a tight-binding/symmetry model, not a first-principles calculation), T-MODEL-FITTING (no fits carry a claim).

Techniques with no card: scanning Josephson tunneling microscopy (Cooper-pair tunneling with a superconducting tip in the dynamical Coulomb blockade regime); tight-binding/Wannier modelling of Ic(r). Ad hoc items P-44 to P-48 cover the first.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 16 |
| P-2 | Is the analysis/model code available or described well enough to rewrite? | C-AVAILABILITY 2 | Model calculations, SM pp. 20–21 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Gap, Tc, x, Δt, g0, modulation depth |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | x from thickness; Δt from Δt+Δs |
| P-5 | Is instrument calibration described (scanner, bias, temperature)? | C-UNCERTAINTY 3 | Methods p. 17 |
| P-6 | Is there a control where the effect should be absent, and is it absent? | C-CONTROLS 1 | Pb/Si(111), bulk Fe(Te,Se), Fig. 5, S9, S10 |
| P-7 | Were steps taken against expectation bias (blind analysis, pre-fixed analysis)? | C-CONTROLS 2 | Whole paper |
| P-8 | Is each ordinary alternative tested by a measurement, not only argued? | C-CONTROLS 3 | Setpoint, junction conductance, harmonics, s± |
| P-9 | Is each processing step described? | C-PROCESSING 1 | FT, g0 subtraction, BSCCO background, normalization |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 2, 3 |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | g0 subtraction; FT |
| P-12 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Pairing-symmetry claims |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | d-wave conclusion |
| P-14 | Does each concluding statement match a result, no stronger? | C-EVIDENCE 3 | Title, abstract, conclusion |
| P-15 | Does any value lie beyond established limits without comment? | C-EVIDENCE 4 | Gap, Tc, Δt, ~100% modulation |
| P-16 | Does each quantity have one value throughout? | C-CONSISTENCY 1 | Coherence length, gap, composition |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 0.14 nm, 0.19 nm, Δt |
| P-18 | Do figures show what the text says, with readable axes and scales? | C-CONSISTENCY 3 | Figs. 1–5, S1–S18 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 vs S13C/S14C; S6 vs S17; Fig. 2D vs S18B |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | Films, tips, fields |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Zero-line depth, modulation amplitude |
| P-22 | Are the choices of which data to show as representative disclosed? | C-STATISTICS 3 | "Typical" spectra and maps |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Line cuts Figs. 2D, S5D, S8E |
| P-24 | Does the paper state what was recorded and justify reading it as the quantity of interest? | T-STM-STS 1 | gJ as Ic² |
| P-25 | Are key results repeated with different tips, and is the tip characterized? | T-STM-STS 2 | Fig. S7, S10 |
| P-26 | Is the measured surface identified and its relation to the bulk addressed? | T-STM-STS 3 | Monolayer top Te/Se; bulk Fe(Te,Se) cleaved surface |
| P-27 | Are setpoints given for every map, and are features shown not to change with them? | T-STM-STS 4 | Figs. 3, S6, S17 |
| P-28 | Are temperature and modulation stated and features resolved at that resolution? | T-STM-STS 5 | Vmod 50 µV vs ±100 µV Josephson peak |
| P-29 | Is the extraction of gaps and energies stated, with spread? | T-STM-STS 7 | Gap >10 meV; Δt; Δs |
| P-30 | Are calibration, drift correction and processing of maps stated, and are features visible before processing? | T-STM-STS 8 | Maps and FTs |
| P-31 | Are growth conditions given well enough to repeat? | T-THIN-FILM-GROWTH 1 | Methods p. 17 |
| P-32 | How was film thickness determined, on the measured films? | T-THIN-FILM-GROWTH 2 | Fig. S2 |
| P-33 | Was composition measured on the film or inferred? | T-THIN-FILM-GROWTH 4 | x ≈ 0.3 |
| P-34 | Is the signal shown to come from the film and not the substrate? | T-THIN-FILM-GROWTH 7 | Monolayer on Nb:STO |
| P-35 | How many samples were made and measured, and how many showed the effect? | T-REPRODUCIBILITY 1 | Films and tips |
| P-36 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | Figs. 3, S6, S7 |
| P-37 | Is variation between samples related to measured properties? | T-REPRODUCIBILITY 3 | Te/Se disorder, defects |
| P-38 | Is sample history (time since growth, transfers) stated? | T-REPRODUCIBILITY 5 | In-situ transfer stated |
| P-39 | Are comparisons with other laboratories made with conditions stated? | T-REPRODUCIBILITY 6 | Bulk Fe(Te,Se) vs ref. 37 |
| P-40 | Is pixel sampling fine enough for the smallest feature (0.19 nm period)? | T-IMAGE-ANALYSIS 3 | Fig. 3 (816 px/nm²); Fig. 5 (unstated) |
| P-41 | Are drift, scan-line and probe-shape effects excluded from the distances and positions used? | T-IMAGE-ANALYSIS 4 | Atom registry for zero lines |
| P-42 | Were filtering or Fourier masking applied, and do features survive without them? | T-IMAGE-ANALYSIS 5 | Maps, FTs |
| P-43 | How were fields of view chosen, how many analysed? | T-IMAGE-ANALYSIS 7 | All maps |
| P-44 | Is the Josephson signal shown to be in the regime where gJ ∝ Ic² (e.g. gJ scaling with the square of the normal-state junction conductance)? | ad hoc; benchmark Naaman et al. 2001 [C-009], Cho et al. 2019 [C-005] | Fig. 1E–F, S3 |
| P-45 | Are Josephson maps normalized by (or shown independent of) the normal-state junction resistance, so that tip-height variations do not create pattern? | ad hoc; benchmark Cho et al. 2019 [C-005] | Fig. 3, S6 |
| P-46 | Is the superconducting tip characterized on a known s-wave reference with the same tip or recipe? | ad hoc; benchmark Cho et al. 2019 [C-005] | Fig. S10 |
| P-47 | Is the symmetry of the junction (tip apex, tunneling matrix element) that the zero-line argument requires established? | ad hoc; benchmark Choubey and Hirschfeld 2024 [C-001] | Discussion pp. 8–9 |
| P-48 | Is the pairing-symmetry conclusion reconciled with conflicting experiments on the same system? | ad hoc; benchmark Fan et al. 2015 [C-008] | Discussion; ref. 14 |

Dropped card items that do not apply: T-STM-STS 6 (tip-induced band bending; samples are metallic); T-THIN-FILM-GROWTH 3 (no RHEED-based claims), 5 (no strain claims), 6 (no interface-width claim), 8 (no ALD); T-REPRODUCIBILITY 4 (covered by P-31), 7 (no round robin); T-IMAGE-ANALYSIS 1, 2, 6, 8 (no optical/electron detector images, segmentation or learned pipelines).

## Part B: Reference triage

`scripts/verify_citations.py` was run on 59 references with a DOI (DOIs found through Crossref by bibliographic query or from the APS identifier pattern; all printed records then compared). Result: 59 matches, no mismatches. Two notices. Ref. 32 has a Publisher Correction (https://www.nature.com/articles/s41567-022-01708-7) that fixes a typographical error in the x-axis label of its Fig. 1b; it does not touch anything the paper uses. Ref. 48 carries a Crossref "correction" update record (dated 2019-01-07) that points to its own DOI, which suggests an in-place correction; its content was not determined. Ref. 30 (Ivanchenko and Zil'berman, Sov. Phys. JETP 1969) has no DOI and was not checked. Ref. 33 is "See Supplementary Materials", a pointer, not a source.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 44 | Choubey and Hirschfeld, PRB 110, 184519 (2024) | Theoretical basis (Eq. 1; s-tip on d-wave pattern) | p. 8; SM pp. 17–20 | matches | none found | high |
| 48 | Eugenio and Vafek, PRB 98, 014503 (2018) | Theoretical basis (classification; B2g, A1g; nodeless) | pp. 8; SM p. 19 | matches | correction record (in place, 2019-01-07) | high |
| 39 | Wei et al., CPL 42, 027404 (2025) | Source of a number (coherence length 1.7 nm); same system, intra-unit-cell modulation | pp. 4, 8 | matches | none found | high |
| 18 | Agterberg et al., PRL 119, 267001 (2017) | Theoretical basis (nodeless d-wave; SOC < gap) | pp. 8 | matches | none found | high |
| 51 | Zhang et al., PRL 117, 117001 (2016) | Sole support for SOC smaller than gap | p. 8; SM p. 19 | matches | none found | high |
| 37 | Cho et al., Nature 571, 541 (2019) | Comparison (bulk Fe(Te,Se) SJTM) | pp. 4, 10; SM p. 23 | matches | none found | high |
| 32 | Karan et al., Nat. Phys. 18, 893 (2022) | Basis of method (phase sensitivity via channel interference) | p. 2 | matches | Publisher Correction (doi:10.1038/s41567-022-01708-7): a typo in a Fig. 1b axis label | high |
| 26 | Naaman et al., PRL 87, 097004 (2001) | Basis of method (fluctuation-dominated pair tunneling) | pp. 2–3 | matches | none found | medium |
| 14 | Fan et al., Nat. Phys. 11, 946 (2015) | Background (but reports the opposite conclusion for FeSe/STO) | p. 2 | matches | none found | medium |
| 55 | Huang et al., PRB 93, 125129 (2016) | Source of the tight-binding model | SM p. 20 | matches | none found | medium |
| 34 | Li et al., PRB 91, 220503 (2015) | Source of thickness–composition calibration | p. 3; SM p. 17 | matches | none found | medium |
| 47 | Cvetkovic and Vafek, PRB 88, 134510 (2013) | Notation and symmetry basis | p. 8; SM p. 19 | matches | none found | medium |
| 17, 54 | Gao et al. PRB 2016; Yin et al. Nat. Phys. 2014 | Competing (s±) proposals | p. 2; SM p. 18 | matches | none found | medium |
| 27, 28, 38, 40 | Randeria 2016; Hamidian 2016; Liu 2021; Deng 2024 | Comparison for novelty | pp. 3, 6, 7 | matches | none found | medium |
| 29, 31 | Ingold et al. 1994; Jäck et al. 2016 | gJ, Im ∝ Ic² in the DCB regime | p. 3 | matches | none found | medium |
| 3 | Wollman et al., PRL 71, 2134 (1993) | Comparison (SQUID phase test) | SM p. 21 | matches | none found | medium |

Background, low priority (record checked, matches, no notice): refs. 1, 2, 4–13, 15, 16, 19–25, 35, 36, 41–43, 45, 46, 49, 50, 52, 53, 56–61. Not checked: ref. 30 (no identifier).

### Incomplete or placeholder citations

- Ref. 33 ("See Supplementary Materials") is used as a citation for the B2g identification and the calculations; the material is present in the PDF, so nothing is missing.
- No "[ref]" placeholders and no in-text numbers without an entry were found.

### Relevant work not cited

- R. Li et al., "Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry", arXiv:2610.34382 (submitted 25 Oct 2026, three days before this paper): an independent SJTM study of monolayer FeSe/STO with a Nb tip reporting the same intra-unit-cell pattern and interpretation. A reader would want it compared, both as independent corroboration and for the "first" claims. It was posted too close to this paper for the authors to be expected to cite it; it is recorded as [C-010].

## Reading list for Phase 4 (fixed after Phase 2)

Refs. 44, 48, 39, 18, 51, 37, 32 (high), and ref. 14 (the main outside source bearing on the conflict noted in P-48).
