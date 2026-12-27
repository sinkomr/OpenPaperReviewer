# Phase 1: Checklist and reference triage

Done by one agent, without sub-agents (the tool offered none). Concerns restated from intake: none (standard review).

## Part A: Checklist

### Cards selected

Core cards (all seven): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique cards matched to the paper's methods:

- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): the paper rests on STM topography, tunnelling spectra and conductance maps. Item 6 (voltage drop in semiconductors) dropped: the sample is a metal.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): the signal is a small zero-bias lock-in conductance (973 Hz, 200 µV modulation). Items 1 (grounding) and 7 (harmonics) dropped: nothing here is detected at a harmonic, and grounding is a detail of the instrument not described in a letter of this length; neither bears on a claim. Item 8 kept because absolute nS values are quoted.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the claims rest on one tip, one region of one cleaved crystal as far as the paper says. Items 5 to 7 dropped (ageing, inter-laboratory comparison, round-robin).
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): the Fig. 1(d) line fit supports the phase-diffusive claim. Items 2, 5 and 8 dropped (one fitted parameter, no model comparison, resolution handled under the STM card).
- `references/checklists/physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): the paper uses a Wannier-function-based tight-binding calculation as the interpretive evidence. Items 1, 2, 5, 6 dropped (no functional, convergence, spin-orbit or band-gap comparison in this paper; the DFT step is inherited from [45]).
- Not selected: `superconductivity.md` (CL-SUPERCONDUCTIVITY) applies to claims that a material superconducts or has a new Tc; this paper does not claim that.

Techniques with no card: Josephson scanning tunnelling microscopy (JSTM) and the phase-diffusive (Ivanchenko-Zil'berman) analysis of a vacuum Josephson junction. Ad hoc items P-49 to P-53 cover them.

### Items

Items are questions for Phases 3 and 5. A paper that does not address one has not thereby failed.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Whole paper |
| P-2 | Is analysis code available, or the analysis (including the calculation of Eq. 1) described precisely enough to repeat? | C-AVAILABILITY 2 | Eq. (1), Fig. 4, Fig. 1(d) |
| P-3 | Does each reported quantity carry an uncertainty and a stated method for it (g0, gap values, slopes, site-to-site spread)? | C-UNCERTAINTY 1 | Figs. 1(d), 2(c,d), 3 |
| P-4 | Are uncertainties carried into derived quantities (the 1/R_J² fit, the comparison of experiment with calculation)? | C-UNCERTAINTY 2 | Fig. 1(d), Fig. 4 |
| P-5 | Is calibration described (scanner calibration of a0, lock-in sensitivity, bias offset, conversion to nS)? | C-UNCERTAINTY 3 | Figs. 1 to 3 |
| P-6 | Is there a comparison where the effect should be absent (tip not superconducting, T above the tip Tc, a sign-preserving sample, a Pb-film sample) and is it shown absent? | C-CONTROLS 1 | Claims on the Josephson origin and the sign-change pattern |
| P-7 | Were steps taken against expectation shaping the data (choice of the "selected" O and Cu sites, assignment of the overlay, paths chosen)? | C-CONTROLS 2 | Figs. 2, 3 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement, and not only argued? | C-CONTROLS 3 | Josephson origin; O-site maxima; diagonal minima |
| P-9 | Is every step between raw data and plotted result described (smoothing, offsets in stacks, normalisation, "a.u.")? | C-PROCESSING 1 | Figs. 1(c), 3 |
| P-10 | Is unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 2(b), 3 |
| P-11 | Do the interpreted features survive reasonable changes of processing (colour scale limits, interpolation, line-cut choice)? | C-PROCESSING 3 | Fig. 2 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? (No tier-3 claims were registered; the item is answered as not applicable.) | C-EVIDENCE 1 | n/a |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Josephson origin; sign-change pattern |
| P-14 | Does each abstract and conclusion statement correspond to a specific result stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; summary |
| P-15 | Does any value lie beyond established limits (Ic R_N, Josephson energy against kT, gap values)? | C-EVIDENCE 4 | Fig. 1, Fig. 4 |
| P-16 | Does each quantity have the same value and units everywhere (g0 in nS or µS; setpoints; Δ values)? | C-CONSISTENCY 1 | Figs. 1 to 4, text |
| P-17 | Can quoted numbers be recomputed (R_J range, 1/R_J², setpoint values)? | C-CONSISTENCY 2 | Fig. 1 |
| P-18 | Does each figure show what the text says (zero-bias peak "pronounced" at O sites; "approximately linear")? | C-CONSISTENCY 3 | Figs. 1(d), 2, 3 |
| P-19 | Where panels are presented as separate measurements (paths A and B, spectra at O-1 to O-4), do they show different data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-20 | Is the number of independent samples (tips, crystals, regions) stated for each result? | C-STATISTICS 1 | All experimental claims |
| P-21 | Are effect sizes given with uncertainties (peak heights at O and Cu sites, ratios)? | C-STATISTICS 2 | Figs. 2(c), 3 |
| P-22 | Are choices that affect results (representative spectra, paths, region) fixed in advance or disclosed? | C-STATISTICS 3 | Figs. 1(c), 2, 3 |
| P-23 | Is the scatter what the measurement should give (O-site peak heights, diagonal profiles)? | C-STATISTICS 4 | Fig. 2(c,d) |
| P-24 | Is it stated what was recorded and justified as local density of states or pair-tunnelling signal? | T-STM-STS 1 | g0(r) |
| P-25 | Are results shown to be independent of the particular tip and of tip-sample distance? | T-STM-STS 2 | Figs. 1 to 3 |
| P-26 | Is the surface identified and is the CuO2 layer registry to the BiO surface established? | T-STM-STS 3 | Fig. 2 overlay |
| P-27 | For every spectrum and map: acquisition mode, stabilisation bias and current, and do features survive changes of these? | T-STM-STS 4 | Figs. 1 to 3 |
| P-28 | Are temperature and bias modulation stated and are the features resolved at that energy resolution? | T-STM-STS 5 | Fig. 3 zero-bias peak |
| P-29 | Is the extraction of gaps and energies described, with fit quality and spread over positions? | T-STM-STS 7 | Δ_Pb, ±20 mV peaks |
| P-30 | Are scanner calibration and processing (drift correction, smoothing, offsets) stated, and visible before processing? | T-STM-STS 8 | Figs. 2, 3 |
| P-31 | Is the zero-bias signal shown with the sample response removed (excitation off, or non-superconducting tip) and the reference frequency choice explained? | T-LOW-NOISE 2 | Zero-bias peak |
| P-32 | Are the environment impedance, cable capacitance and bandwidth stated (these set the phase-diffusive response)? | T-LOW-NOISE 3 | Fig. 1(d) |
| P-33 | Is the noise floor at the measurement frequency stated and compared with g0 (a few nS)? | T-LOW-NOISE 4 | Figs. 2, 3 |
| P-34 | Is it stated which lock-in output (X, R) is plotted and the phase setting? | T-LOW-NOISE 5 | Figs. 1 to 3 |
| P-35 | Are lock-in time constant, filter, wait time and sweep rate stated? | T-LOW-NOISE 6 | Figs. 1 to 3 |
| P-36 | Where absolute levels are quoted, was gain calibrated and is rms/amplitude stated? | T-LOW-NOISE 8 | nS scales |
| P-37 | How many tips, crystals, regions were made, measured and showed the effect; is the shown one best or typical? | T-REPRODUCIBILITY 1 | Whole paper |
| P-38 | Do replicates come from independent preparations (separate cleaves, tips) or one cleave and one tip? | T-REPRODUCIBILITY 2 | Whole paper |
| P-39 | Is the variation between regions related to measured properties of each? | T-REPRODUCIBILITY 3 | Whole paper |
| P-40 | Are crystal growth, doping and Tc given well enough to reproduce the sample? | T-REPRODUCIBILITY 4 | Sample description |
| P-41 | Is the fitted functional form (linear through the origin in 1/R_J²) justified, and is an exponent test or background term considered? | T-MODEL-FITTING 1 | Fig. 1(d) |
| P-42 | Is the weighting/error model of the fit stated? | T-MODEL-FITTING 3 | Fig. 1(d) |
| P-43 | Are residuals shown and the fit quality judged beyond the line drawn? | T-MODEL-FITTING 4 | Fig. 1(d) |
| P-44 | Which parameters were fixed or constrained (intercept fixed at zero) and how do results change if freed? | T-MODEL-FITTING 6 | Fig. 1(d) |
| P-45 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | Fig. 1(d) |
| P-46 | Does the structural/electronic model correspond to the sample (Pb-doped crystal, doping, BiO termination, bilayer coupling)? | T-FIRST-PRINCIPLES 3 | Eq. (1), Fig. 4 |
| P-47 | How is correlation handled in the model (one-band Wannier functions, parameters from ARPES at which doping) and does the conclusion hold over a range? | T-FIRST-PRINCIPLES 4 | Eq. (1), Fig. 4 |
| P-48 | Does the calculation test the interpretation (competing pairing states computed with the same settings) or only illustrate it? | T-FIRST-PRINCIPLES 7 | Fig. 4 |
| P-49 | Is the Josephson origin of the zero-bias peak shown by more than a one-position 1/R_J² scaling, for example a fit of the full I-V with the environmental impedance, temperature or field dependence, or a microwave response? | ad hoc; benchmark Naaman, Teizer, Dynes, PRL 87, 097004 (2001) [C-001] | Fig. 1 |
| P-50 | Is the Josephson contribution separated from the quasiparticle background before it is mapped (peak height above floor, or floor measured independently)? | ad hoc; benchmarks [C-001], [C-003] | Figs. 2, 3 |
| P-51 | Is the map controlled for the local normal-state tunnelling conductance and the setpoint (constant-current at 30 mV against fixed-height calculation)? | ad hoc; benchmarks [C-002], [C-004]; marked as unverified judgement beyond what those sources state | Fig. 2 against Fig. 4 |
| P-52 | Does the work show that a sign-preserving pairing state would not give the same map (calculation or a conventional-superconductor reference sample)? | ad hoc; benchmarks [C-002] (symmetry argument), [C-003] (Pb film reference), [C-004] (NbSe2 reference) | Figs. 2, 4 |
| P-53 | Is the registry of the CuO2 lattice to the BiO surface stated and justified? | ad hoc; benchmark [C-003] (supplement states Bi sits above Cu) | Fig. 2 overlay |

No user concerns were given.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 16 references with a DOI or arXiv identifier (all "matches"; for [42], [15], [33], [35], [37] the script could not compare titles because the paper's reference gives none, so the record was compared by hand: titles and venues are consistent with the use). For [38], the journal record (PRB 110, 184519) was confirmed in Crossref, as were [45] (PRB 96, 174523) and [37]. No notice (correction, expression of concern, retraction) was found on any record. Journal version of [31] (PRL 87, 097004) not looked up; the arXiv preprint was read.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Naaman, Teizer, Dynes | Basis of method (phase-diffusive response, g0 ∝ Ic²) | p. 3 | matches (arXiv:cond-mat/0103229) | none found | high |
| [43] Ivanchenko, Zil'berman (1969) | Basis of method (same model) | p. 3 | not checked (no identifier; Soviet journal) | not checked | medium (covered through [31]) |
| [38] Choubey, Hirschfeld | Theoretical basis (Eq. 1; predicted O-site/Cu-site pattern); sole support for "[38]" statements | pp. 1, 2, 4 | matches (arXiv:2406.09878; PRB record confirmed) | none found | high |
| [45] Choubey et al. | Basis of method (Wannier functions) | p. 4 | matches (arXiv:1706.10007; PRB record confirmed) | none found | medium |
| [44] Drozdov et al. | Source of tight-binding parameters | p. 4 | matches | none found | medium |
| [46] Wei et al. | Independent corroboration; "Note added" | p. 5 | matches (arXiv:2610.38421, 2026 preprint) | none found | medium (outside support for the headline pattern) |
| [32] Li et al. | Precedent for JSTM interferometry; same authors' group | p. 1 | matches (arXiv:2610.34382, 2026 preprint) | none found | medium |
| [42] Liu et al. | Sole support for suppressed supermodulation | pp. 2 | matches (record) | none found | medium |
| [36], [37] Graham, Morr | Literature context for what JSTM theory covers | p. 2 | match | none found | low (but read [36], see C-007) |

### Background references (low priority)

[1]-[5], [7]-[13], [16]-[29] (history, d-wave evidence, twisted junctions, ARPES, STM): not individually checked beyond the few listed below. [6], [14], [15] (phase-sensitive experiments): records match. [30] Šmakov et al.: matches. [33], [34], [35] (earlier JSTM on cuprates): records match. [39]-[41] (Pb substitution in Bi2212): not checked (no identifier in the list). Nothing found with a mismatching or missing record; the reference list gives titles for only [7], [32], [46], which makes manual checking harder (cosmetic).

### Incomplete or placeholder citations

None found in the text. [32] and [46] are 2026 arXiv preprints, not peer-reviewed publications; [46] is described as "an independent study".

### Relevant work not cited

- Kimura et al., "Josephson scanning tunneling microscopy: A local and direct probe of the superconducting order parameter", Phys. Rev. B 80, 144506 (2009): a fuller account of JSTM on vacuum-cleaved Bi2212 with a superconducting tip, whose abstract describes the technique and its resolution. The paper cites only the 2008 PRL by the same group; a reader would expect the longer paper. Registered as C-017 (abstract read).
