# 01 Checklist and reference triage

Single agent: this run had no tool for spawning sub-agents, so Part A and Part B were both written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (always): `references/checklists/core/availability.md` (C-AVAILABILITY), `core/consistency.md` (C-CONSISTENCY), `core/controls.md` (C-CONTROLS), `core/evidence.md` (C-EVIDENCE), `core/processing.md` (C-PROCESSING), `core/statistics.md` (C-STATISTICS), `core/uncertainty.md` (C-UNCERTAINTY).

Technique and method cards:
- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): the paper shows STM topographs, tunnelling spectra and current maps.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): double-Lorentzian gap fits, Gaussian fits to histograms, proportional fit Im versus gJ, quadratic gJ versus GN on Pb.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the claim rests on one crystal and a few fields of view, presented as reproduced "in different sample regions".
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): the key signal is a sub-pA current and a few-nS lock-in conductance, and "almost vanishes" is a statement about the noise floor.
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): the site assignment extracts lattice positions from scanning-probe images.

Cards considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim that a material superconducts or report a new Tc); CL-EXOTIC-GROUND-STATES (no new ordered state claimed; pairing symmetry of a known superconductor); T-CRYOGENICS-THERMOMETRY (measurements are at 40–106 mK, but no claim depends on the temperature value); T-SCANNING-PROBE (covers AFM-type probes; STM has its own card).

Techniques used with no card: scanning Josephson tunnelling microscopy (Josephson current or zero-bias pair conductance as a local probe). Ad hoc items P-36 to P-39 cover it.

### Items

| ID | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs 3–4 and ED Figs 3–6 available, and where? | C-AVAILABILITY 1 | Data statement p. 10 |
| P-2 | Is the analysis (site registration, Im extraction, gap fitting) described well enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Does each quantity (Δ1, Δ2, Δtip, standard deviations, temperatures) have the same value everywhere? | C-CONSISTENCY 1 | pp. 3–4, 8; ED Fig. 5 |
| P-4 | Can the 1.98 % and 1.48 % figures be recomputed from the stated standard deviations and means? | C-CONSISTENCY 2 | p. 8; ED Fig. 5 |
| P-5 | Do the figures show what the text says (site markers, colour labels, dashed lines, scale bars)? | C-CONSISTENCY 3 | Figs 3–5, ED Figs 3–6 |
| P-6 | Are the "different sample regions" (ED Figs 3–4) different data from Fig. 3? | C-CONSISTENCY 4 | ED Figs 3–4 |
| P-7 | Is there a control in which the site contrast should be absent, and is it absent there (for example an s-wave sample with the same tip)? | C-CONTROLS 1 | ED Fig. 2 |
| P-8 | Were steps taken against expectation bias in choosing sites and fields of view? | C-CONTROLS 2 | Figs 3–4 |
| P-9 | Are ordinary alternatives (setpoint effect, site misregistration, tip artefact, gap variation, local quasiparticle LDOS variation) tested by measurement? | C-CONTROLS 3 | pp. 6–8 |
| P-10 | Is the evidence proportionate to the claims? (no tier-3 claim expected) | C-EVIDENCE 1 | all |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H2, H5 |
| P-12 | Does each conclusion in the abstract and conclusion match a result in the body, no stronger? | C-EVIDENCE 3 | Abstract, conclusion |
| P-13 | Does any value exceed established limits (for example Δtip relative to bulk Pb)? | C-EVIDENCE 4 | Fig. 2 |
| P-14 | Is every processing step from raw data to plotted spectra and maps described (averaging, background, smoothing, drift correction)? | C-PROCESSING 1 | Figs 3–4 |
| P-15 | Is unprocessed data shown alongside averages? | C-PROCESSING 2 | Fig. 3b–c vs 3d–e |
| P-16 | Does the site contrast survive reasonable processing changes (for example the choice of ±90 μV for Im)? | C-PROCESSING 3 | Fig. 4 |
| P-17 | Is the number of independent samples, tips, cleaves and sites stated? | C-STATISTICS 1 | all SJTM data |
| P-18 | Is the site contrast quantified as an effect size with uncertainty? | C-STATISTICS 2 | Figs 3–4 |
| P-19 | Are choices of which sites and fields to show disclosed? | C-STATISTICS 3 | Figs 3–4, ED Figs 3–4 |
| P-20 | Is the scatter between nominally equivalent O sites consistent with noise? | C-STATISTICS 4 | Fig. 3b, Fig. 4b–d |
| P-21 | Do reported quantities carry uncertainties? | C-UNCERTAINTY 1 | Δ1, Δ2, Δtip, ν0 |
| P-22 | Are uncertainties carried into the interpretation (bound on non-d-wave component)? | C-UNCERTAINTY 2 | Discussion |
| P-23 | Is calibration described (piezo scanner, tip gap)? | C-UNCERTAINTY 3 | ED Figs 1–2 |
| P-24 | Does the paper justify reading the measured zero-bias conductance and current extrema as Josephson (pair) tunnelling on Bi-2223? | T-STM-STS 1 | Fig. 2 |
| P-25 | Do the results depend on the particular tip? Tip preparation, repeat with different tips, tip-height dependence. | T-STM-STS 2 | Figs 2–4 |
| P-26 | Is the surface identified, and is the conclusion about the CuO2 plane (beneath BiO and SrO) justified? | T-STM-STS 3 | pp. 3, 6 |
| P-27 | Are acquisition mode and setpoint given for each spectrum and map, and are the features shown not to change with setpoint? | T-STM-STS 4 | Figs 3–4 |
| P-28 | Are temperature and modulation stated and features resolved at the resulting resolution? | T-STM-STS 5 | Figs 2–4 |
| P-29 | Is the gap-extraction method stated with fit quality, uncertainty and spread? | T-STM-STS 7 | Fig. 1, ED Fig. 5, Methods |
| P-30 | Are scanner calibration, drift correction and other processing stated, and features visible before processing? | T-STM-STS 8 | Figs 3–4 |
| P-31 | Is the double-Lorentzian model, background and number of components justified? | T-MODEL-FITTING 1 | Methods |
| P-32 | Are fitted parameter uncertainties and residuals shown? | T-MODEL-FITTING 4, 7 | Fig. 1, ED Fig. 5 |
| P-33 | How many samples, cleaves and tips; are replicate fields independent? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1–2 | ED Figs 3–4 |
| P-34 | Is the noise floor of the current and conductance measurement stated and compared with the "almost vanishing" signal? | T-LOW-NOISE-ELECTRONICS 4 | Figs 3–4 |
| P-35 | How were lattice positions (Cu, O, hollow) determined from the topographs; is drift accounted for; how were fields chosen? | T-IMAGE-ANALYSIS 3, 4, 7 | Figs 3–4, ED Figs 3–4 |
| P-36 | Is the Josephson origin of the signal on the cuprate confirmed by its scaling with normal-state conductance (gJ ∝ GN², Ic RN product)? Benchmark: Naaman et al., PRL 87, 097004 (2001); Jäck et al., PRB 93, 020504 (2016). | ad hoc | Fig. 2 |
| P-37 | Is the Josephson signal normalised for the local junction resistance (setpoint), as is common in SJTM pair-density mapping (Ic RN or gJ/GN²)? Benchmark: Hamidian et al., Nature 532, 343 (2016). | ad hoc | Figs 3–4 |
| P-38 | Is the observed pattern compared with the quantitative theoretical prediction (tip height, magnitude of residual Ic near Cu sites, effect of impurities)? Benchmark: Choubey & Hirschfeld, PRB 110, 184519 (2024). | ad hoc | Discussion, Fig. 5 |
| P-39 | Are symmetry-breaking effects of the real crystal (orthorhombicity, supermodulation, defects) considered in judging "symmetry-enforced" zeros? Benchmark: Choubey & Hirschfeld (2024) (impurity-induced Ic at Cu sites); Zou et al., PRL 124, 047003 (2020) (supermodulation effect on gaps). | ad hoc | Discussion |

Card items dropped as not applicable: T-STM-STS 6 (tip-induced band bending; sample is a metal/superconductor); T-MODEL-FITTING 2, 3, 5, 6, 8 (no claim rests on parameter correlations, model comparison or resolution-limited widths); T-REPRODUCIBILITY-ACROSS-SAMPLES 3–7 (no inter-sample or inter-laboratory comparison is claimed); T-LOW-NOISE-ELECTRONICS 1–3, 5–8 (no claim rests on grounding, phase, harmonics or absolute gain); T-IMAGE-ANALYSIS 1, 2, 5, 6, 8 (no optical illumination, segmentation or machine-learning step).

## Part B: Reference triage

Record checks: the paper gives no DOIs; identifiers were assigned by the reviewer and checked with `scripts/verify_citations.py` (31 references with identifiers, all `matches`; output kept in the run's scratch directory). Ref. 28 (Sov. Phys. JETP 1969) has no DOI and was not checked. No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 25 Choubey & Hirschfeld, PRB 110, 184519 (2024) | Theoretical basis of the interpretation: the Ic(r) formula, the zero on diagonals and the maximum above O | pp. 3, 8–9; Fig. 5 | matches (doi:10.1103/PhysRevB.110.184519) | none | high |
| 23 Wei et al., arXiv:2610.38421 (2026) | Sole support for "a recent work has demonstrated the capability of SJTM for resolving pairing symmetry at the atomic scale" (overlapping authors) | p. 3 | matches (arXiv) | none | high |
| 31 Choubey et al., PRB 96, 174523 (2017) | One of two supports for the invariance of |Wk(r)|² and γ(k) under the symmetry operations | p. 8 | matches | none | medium |
| 26 Zou et al., PRL 124, 047003 (2020) | Comparison for the two-gap feature and gap values; basis of the double-Lorentzian method | pp. 3, 8; Methods | matches | none | medium |
| 27 Hao et al., PRL 125, 237005 (2020) | Comparison for the two-gap feature; basis of the fitting method | pp. 3, 8; Methods | matches | none | medium |
| 13 Naaman et al., PRL 87, 097004 (2001) | Basis of phase-diffusive interpretation and Im, gJ ∝ Ic² (with 14, 15, 28–30) | pp. 3, 5 | matches | none | medium |
| 15 Jäck et al., PRB 93, 020504 (2016) | Same | p. 5 | matches | none | medium |
| 14 Kimura et al., PRL 101, 037002 (2008) | Same; earlier SJTM on BSCCO with conventional tip | pp. 3, 5 | matches | none | medium |
| 24 Wang et al., Science 381, 227 (2023) | Sole support for "highest Tc among BSCCO family" | p. 3 | matches | none | medium |
| 7 Sun et al. PRL 72, 2267 (1994); 8 Kouznetsov et al. PRL 79, 3050 (1997); 9 Mößle & Kleiner PRB 59, 4486 (1999) | Motivation: finite c-axis Josephson currents in Pb/cuprate junctions | p. 2 | matches | none | medium |
| 10 Zhu et al. PRX 11, 031011 (2021); 11 Wang et al. Nat. Commun. 14, 5201 (2023); 12 Zhu et al. PRB 108, 174508 (2023) | Motivation: twist junctions raise questions about s-wave components | p. 2 | matches | none | medium |
| 32 Jäck et al., APL 106, 013109 (2015) | Basis for attributing ED Fig. 2 side peaks to tip eigenmodes | ED Fig. 2 | matches | none | low |

Background, low priority, all records match unless noted: 1–6, 16–22, 29, 30; ref. 28 not checked (no identifier).

### Incomplete or placeholder citations

None found. Every in-text number has an entry. Ref. 2 is cited on p. 2 for the statement that spatial inhomogeneity and interface effects complicate macroscopic junction interpretation, which is a review-level statement.

### Relevant work not cited

- O'Mahony et al., "On the electron pairing mechanism of copper-oxide high temperature superconductivity", PNAS 119, e2207449119 (2022), doi:10.1073/pnas.2207449119. Its abstract (opened in this run via OpenAlex) states that it combines single-electron and electron-pair (Josephson) STM to visualize the electron-pair density at atomic scale in Bi2Sr2CaCu2O8+x. A reader would expect it to be discussed, because it is an atomic-scale SJTM pair-density imaging study of a BSCCO cuprate (with a different tip) and bears on whether intra-unit-cell Josephson contrast has been reported before and how it was interpreted.
