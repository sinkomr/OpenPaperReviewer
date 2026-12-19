# Phase 1: Checklist and reference triage

Standard review: no user concerns. Phase 1 was done by the lead agent (no sub-agent): the paper is short in the main text, and the cards needed were few.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- T-TRANSPORT — `references/checklists/physics/condensed-matter/transport.md` (current–voltage characteristics, critical current, dV/dI).
- T-QUANTUM-TRANSPORT — `references/checklists/physics/condensed-matter/quantum-transport.md` (interference-type oscillations whose period is compared with an enclosed area).
- CL-PERSISTENT-CURRENTS — `references/checklists/physics/condensed-matter/persistent-currents.md` (quantized flux/vortices in the central hole of a superconducting ring network, inferred from flux-periodic signals).
- T-MODEL-FITTING — `references/checklists/physics/methods/model-fitting.md` (a/M² fit, rescaled simulation overlay).
- T-MONTE-CARLO-INFERENCE — `references/checklists/physics/methods/monte-carlo-inference.md` (interpretation by comparison with simulated vortex configurations; only item 1 applies).
- T-REPRODUCIBILITY-ACROSS-SAMPLES — `references/checklists/physics/methods/reproducibility-across-samples.md` (representative device; device series).
- T-SAMPLE-ENVIRONMENT — `references/checklists/physics/methods/sample-environment.md` (field at the sample near zero field).
- T-CRYOGENICS-THERMOMETRY — `references/checklists/physics/methods/cryogenics-thermometry.md` (dilution-refrigerator measurements at 30 mK–1 K).

Considered and not selected: CL-TOPOLOGICAL-INSULATORS (the paper does not claim or test topological properties of its BST films; it defers to Ref. [19]); T-THIN-FILM-GROWTH (no claim rests on film properties); T-ELECTRON-MICROSCOPY (SEM is used only qualitatively to flag disorder); T-LOW-NOISE-ELECTRONICS (signals are switching currents of µA–mA scale, not near the noise floor).

Techniques without a card: numerical RCSJ simulation of Josephson junction arrays (pyJJAsim) and COMSOL magnetostatic modelling. Two ad hoc items are written for them (P-27, P-28).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | Whole paper |
| P-2 | Is analysis code available or described in enough detail? | C-AVAILABILITY 2 | ΔB extraction, Aff computation, simulations |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | ΔB values, Neff, Aff, B0 |
| P-4 | Are uncertainties carried into derived quantities (theory prediction from L, W, α, a)? | C-UNCERTAINTY 2 | Fig. 3c |
| P-5 | Is the calibration of instruments (magnet field) described? | C-UNCERTAINTY 3 | Field axis, all periods |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | Au reference vs TI; arrays without a hole |
| P-7 | Steps against expectation shaping data/analysis? | C-CONTROLS 2 | Selection of devices and periods |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Neff vs other areas; plateau mechanisms |
| P-9 | Every processing step described (Ic extraction, smoothing, rescaling)? | C-PROCESSING 1 | Figs. 3b, 4, S7, S8 |
| P-10 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 3b, S7 |
| P-11 | Robustness to processing choices? | C-PROCESSING 3 | ΔB extraction, Ic threshold |
| P-12 | Evidence strength vs claim size (tier 3)? | C-EVIDENCE 1 | No tier-3 claims; checked |
| P-13 | Independent lines of evidence for headline claims? | C-EVIDENCE 2 | Neff (analytic vs numerical vs measured) |
| P-14 | Conclusions matched to results? | C-EVIDENCE 3 | Abstract, Sec. VII |
| P-15 | Values beyond established limits? | C-EVIDENCE 4 | None expected; checked |
| P-16 | Same quantity, same value throughout? | C-CONSISTENCY 1 | ΔB per device (Fig. 3c vs S7), Neff, digitizer, βL |
| P-17 | Derived numbers recomputable? | C-CONSISTENCY 2 | B0, ΔB(Ahole), Neff, βL |
| P-18 | Figures show what the text says? | C-CONSISTENCY 3 | Figs. 3c, S1, S10, S11 |
| P-19 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4 vs S8 (stated to be same devices) |
| P-20 | Number of independent devices stated, unit named? | C-STATISTICS 1 | Device series |
| P-21 | Conclusions rest on effect sizes with uncertainties? | C-STATISTICS 2 | "good correspondence" of periods |
| P-22 | Selection/exclusion choices disclosed? | C-STATISTICS 3 | Outlier at M=18; device g; choice of shown devices |
| P-23 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 3c |
| P-24 | Terminal configuration and contacts stated? | T-TRANSPORT 1 | Fig. 1b labels |
| P-25 | Excitation level, heating? | T-TRANSPORT 6 | Au devices at mA-scale bias; sweep at 17 Hz |
| P-26 | Does the oscillation period agree with an enclosed area that is stated with uncertainty; periodic vs aperiodic separated? | T-QUANTUM-TRANSPORT 3; CL-PERSISTENT-CURRENTS 1 | Low-field period, Eq. 1, Fig. 3c |
| P-27 | Is the numerical model (RCSJ, βL, homogeneous junctions) validated against data where the inferred quantity does not matter, and are its approximations treated as systematic? | T-MONTE-CARLO-INFERENCE 1; ad hoc (benchmark: Tinkham, Abraham, Lobb [23]; Teitel and Jayaprakash [22]) | Figs. 2, 3b, S1, S10, S11 |
| P-28 | Is the flux-focusing correction derived consistently (geometry given, cross-checked against the field simulation)? | ad hoc (benchmark: unverified judgement; standard practice for SQUID effective areas) | App. E, Fig. 3c |
| P-29 | Is the fitted functional form justified and parameters stated? | T-MODEL-FITTING 1, 6 | a/M² guide; rescaling in Fig. 3b |
| P-30 | Yield: how many devices made/measured/showing the effect; is the shown device representative? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | Sec. V "representative" |
| P-31 | Sources of variation related to measured sample properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | Disorder from SEM vs outlier/plateau |
| P-32 | Field at the sample and remanent field? | T-SAMPLE-ENVIRONMENT 1 | Low-field periods, offsets in Figs. S7, S11 |
| P-33 | Sweep direction and hysteresis? | T-SAMPLE-ENVIRONMENT 3 | Field sweeps; IV up/down |
| P-34 | Thermometer and sample temperature / electron temperature? | T-CRYOGENICS-THERMOMETRY 1–3 | 30 mK, 500 mK quoted |

Dropped card items (do not apply): T-TRANSPORT 2–5 (no resistivity, Hall or MR); T-QUANTUM-TRANSPORT 1, 2, 4–7; CL-PERSISTENT-CURRENTS 2–5, 7, 8 (no direct current/magnetization readout; no equilibrium persistent-current claim); T-MODEL-FITTING 2–5, 7, 8 (only a guide-to-the-eye fit); T-MONTE-CARLO-INFERENCE 2–8 (no sampling-based inference); T-REPRODUCIBILITY-ACROSS-SAMPLES 2, 4–7; T-SAMPLE-ENVIRONMENT 2, 4, 5; T-CRYOGENICS-THERMOMETRY 4–7.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on 25 references with identifiers (DOIs found through Crossref by the reviewer; the paper gives none). Result: 24 match, 1 flagged (Ref. [7], first author "Bøttcher" vs the ASCII spelling the reviewer typed into the query file: a false flag, the record matches the paper). Two further mismatches were found by hand.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Brevoord et al., Nanotechnology 32, 435001 (2021), doi:10.1088/1361-6528/ac14e8 | Previous work: hole-vortex low-field modulation; prefactor for period; simulations with hole-only vortices | Abstract; Sec. I; Sec. III; App. A, D | matches | none found | high |
| [17] Nogueira, Nussinov, van den Brink, PRL 121, 227001 (2018), doi:10.1103/PhysRevLett.121.227001 | Theoretical basis: fractional charges interfere around hole giving 4Φ0 period | Sec. I | matches | none found | high |
| [15] Nogueira, Nussinov, van den Brink, PRL 117, 167002 (2016), doi:10.1103/PhysRevLett.117.167002 | Theoretical basis: vortices bind e/4 charge with TI weak link | Sec. I | matches | none found | medium |
| [16] de Wit et al., cited as "arXiv:2025.06334v2 (2026)" | Theoretical basis (with [15]) for e/4 binding | Sec. I | mismatch: identifier as cited is invalid; the record found is arXiv:2505.06334 (v2), "Manipulating the topological spin of Majoranas", first posted 2025 | none found | low (one of two supports for a background statement) |
| [20] Lankhorst, pyJJAsim, GitHub (2022) | Basis of method (simulation code) | Sec. III; App. A | not checked by script (no DOI); repository URL given | n/a | medium |
| [27] Kasaei et al., IEEE TAS 29(5), 1–6 (2019), doi:10.1109/TASC.2019.2903418 | Comparison: plateau in 1D MgB2 arrays attributed to screening | Sec. VI | matches | none found | high (sole outside support for the βL explanation of the plateau) |
| [S6] Shea, Itzler, Tinkham, PRB 51, 12690 (1995), doi:10.1103/PhysRevB.51.12690 | Source of a number: loop inductance formula | App. I | matches as to authors, journal, volume, year; the citation gives "51, 18" (issue number) instead of the page | none found | medium |
| [22] Teitel & Jayaprakash, PRL 51, 1999 (1983); [23] Tinkham, Abraham, Lobb, PRB 28, 6578 (1983) | Comparison/benchmark: fractional frustration peaks | Sec. III, V | matches | none found | medium |
| [14] van Wees, PRL 65, 255 (1990) | Background: vortex interferometry (Aharonov–Casher) | Sec. I | matches | none found | low |
| [25] Lankhorst PhD thesis (2022); [S5] same | Supports nhole symmetry; plaquette flux focusing not needed | Sec. III; App. E | not checked (no identifier) | n/a | low |

Background, low priority, records checked: [1], [2], [3], [5], [6], [7], [8], [9], [10], [11], [12], [13], [19], [24], [26]. Of these and the above:

- [4] Fazio & van der Zant, Physics Reports: cited as volume **335**; the record (doi:10.1016/S0370-1573(01)00022-9) is volume **355**, pages 235–334 (2001). Mismatch in volume.
- [24] Panghotra et al., Commun. Phys. 3, 53 (2020): the record carries a **correction** (doi:10.1038/s42005-020-00437-8). It is cited only as background for fractional-frustration features; no claim of this review depends on it.
- [16]: invalid identifier, as above.
- [21]: internal pointer to the Supplemental Material (bound in the PDF).

### Incomplete or placeholder citations

- [16] "arXiv:2025.06334v2" is not a valid arXiv identifier (should be 2505.06334).
- App. I opens "In the main text we write that the geometric inductance of a plaquette is about 2 pH", but no such statement is in the main text.
- [S6] given as "Physical Review B, 51, 18 (1995)" without page number.

### Relevant uncited work

None named. The reviewer did not identify a specific source that a reader would expect and that could be verified in this run; the effective-area and flux-focusing problem for SQUID washers is standard, but no specific source was opened.
