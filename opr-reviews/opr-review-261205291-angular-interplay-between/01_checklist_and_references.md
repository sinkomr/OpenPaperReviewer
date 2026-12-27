# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was written in the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `consistency.md`, `controls.md`, `evidence.md`, `processing.md`, `statistics.md`, `uncertainty.md`.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, I–V and nonlinear transport.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): claims rest on resistance drops and critical currents.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): a BKT transition temperature is assigned.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD films and topotactic reduction.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): second-harmonic and rectified-voltage detection.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results from one sample.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): power-law fits for α(T) and the angular symmetry assignments.

Considered and not selected: CL-EXOTIC-GROUND-STATES (the paper explicitly says it does not identify the symmetry-breaking order), T-XRD (no diffraction shown in the main text), T-CRYOGENICS-THERMOMETRY (measurements at 2 K and above in a standard cryostat; heating is covered by T-TRANSPORT 6).

Techniques with no card: superconducting diode effect / nonreciprocal rectification, and angle-resolved (vector-current) transport. Ad hoc items P-45 to P-48 cover them.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 14 |
| P-2 | Is the analysis described well enough to repeat (window separation, regime assignment, harmonic content)? | C-AVAILABILITY 2 | Figs. 2–3 |
| P-3 | Does each quantity have the same value everywhere (composition x, thickness, Tc, field list)? | C-CONSISTENCY 1 | Title, Sec. II.A, Methods, Fig. 1 |
| P-4 | Can derived numbers be recomputed (switch counts, Eq. 1 amplitudes, rectified voltage scale)? | C-CONSISTENCY 2 | Eq. (1); p. 9 |
| P-5 | Does each figure show what the text says (field dependence of V2ω, legends, polar axes)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2(d,e), 3(c,e), 4(a) |
| P-7 | Is there a control in which the effect should be absent (normal state, reference device, field reversal)? | C-CONTROLS 1 | Sec. II.A; Sec. III |
| P-8 | Were steps taken against expectation bias in window assignment? | C-CONTROLS 2 | Fig. 2(c) dashed curves |
| P-9 | Is each ordinary alternative tested by measurement, not only argued? | C-CONTROLS 3 | Sec. III p. 12; SM S5 |
| P-10 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; Sec. II.C |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | V2ω and Vd.c.; d.c. benchmarks |
| P-12 | Do the abstract and conclusions match the results in scope? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-13 | Do any values lie beyond established limits (current density versus depairing)? | C-EVIDENCE 4 | Ic ≈ 0.9–1.1 mA |
| P-14 | Is each processing step described (reconstruction of V∥, regime separation, Ic criterion)? | C-PROCESSING 1 | Methods |
| P-15 | Are unprocessed data shown (Vx, Vy raw; transverse channel)? | C-PROCESSING 2 | Fig. 2 |
| P-16 | Do the features survive changes in processing choices (window boundaries, criterion α = 3)? | C-PROCESSING 3 | Figs. 2–3 |
| P-17 | Is the number of independent samples/devices stated? | C-STATISTICS 1 | whole paper |
| P-18 | Are anisotropy amplitudes given with uncertainties, not only symmetry labels? | C-STATISTICS 2 | Figs. 2–3 |
| P-19 | Are choices of representative data and comparisons disclosed? | C-STATISTICS 3 | Figs. 1(e), 4 |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 3(b,d) |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, TBKT, Ic |
| P-22 | Are uncertainties carried into derived quantities (Js from TBKT)? | C-UNCERTAINTY 2 | Methods C |
| P-23 | Is the calibration of the measurement chain described (amplitude vs rms, phase sync)? | C-UNCERTAINTY 3 | Methods B |
| P-24 | Is it stated which contacts carry current and which sense voltage, and are contacts ohmic? | T-TRANSPORT 1 | Fig. 2(a); Methods B |
| P-25 | Are sample dimensions and geometric factors given? | T-TRANSPORT 2 | device |
| P-26 | Is the current distribution uniform, and is the result independent of the contact pairs used? | T-TRANSPORT 5 | eight-terminal disc |
| P-27 | Is the result shown not to depend on excitation level, frequency and heating? | T-TRANSPORT 6 | Methods B, C |
| P-28 | Does R reach zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | Fig. 1(c) |
| P-29 | Which criterion defines Tc, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Tc,onset; TBKT |
| P-30 | Is the criterion for the critical current stated, and does it respond to field and current as expected? | CL-SUPERCONDUCTIVITY 5 | Ic(ϕ) |
| P-31 | Is the BKT feature a transition rather than a crossover broadened by finite size? | CL-PHASE-TRANSITIONS 2 | TBKT |
| P-32 | Is the transition width intrinsic or from inhomogeneity across the sample? | CL-PHASE-TRANSITIONS 7 | Fig. 1(c); TBKT(ϕ) |
| P-33 | Is the background at the reference frequency shown (pickup, sources off)? | T-LOW-NOISE 2 | V2ω, Vd.c. |
| P-34 | Which lock-in output is plotted (X, Y, R), and how was the phase set? | T-LOW-NOISE 5 | Fig. 1(d) |
| P-35 | Is the harmonic/rectified signal shown not to come from heating, source distortion or overload? | T-LOW-NOISE 7 | Sec. II.A, Methods |
| P-36 | Are values rms, amplitude or peak-to-peak? | T-LOW-NOISE 8 | Eq. (1) vs Figs. 1(d,e) |
| P-37 | How many devices were made and measured, and how many show the effect? | T-REPRODUCIBILITY 1 | whole paper |
| P-38 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | whole paper |
| P-39 | Does the property change with time, thermal cycling or measurement (metastable, uncapped film)? | T-REPRODUCIBILITY 5 | Sec. II.A |
| P-40 | Is the functional form for the angular dependence (harmonic content) and for V ∝ I^α stated and justified? | T-MODEL-FITTING 1 | Figs. 2–3 |
| P-41 | How were uncertainties of fitted α and of angular amplitudes obtained? | T-MODEL-FITTING 7 | Methods C |
| P-42 | How was film thickness determined? | T-THIN-FILM-GROWTH 2 | "~10 nm" / "~9 nm" |
| P-43 | Was composition measured on the film? | T-THIN-FILM-GROWTH 4 | x = 0.20 |
| P-44 | Is the strain state measured (a uniaxial strain would give twofold anisotropy)? | T-THIN-FILM-GROWTH 5 | LSAT films |
| P-45 | Are extrinsic diode mechanisms (asymmetric edges/vortex barriers, Meissner screening of residual fields of order 1 Oe, magnetised layers) excluded by measurement? Benchmark: Hou et al. 2023 [C-003] | ad hoc | Sec. III; "zero field" |
| P-46 | Is the angular dependence of nonreciprocity analysed by fits to angular harmonics, in both longitudinal and transverse channels, as in established angle-resolved nonreciprocity work? Benchmark: Zhang et al. 2024 [C-004] | ad hoc | Figs. 2–3 |
| P-47 | Could the angular dependence of the critical current arise from geometry (current crowding at contacts or corners) rather than the material? Benchmark: Clem and Berggren 2011 [C-002] | ad hoc | Ic(ϕ), Fig. 3(d) |
| P-48 | Is the α = 3 criterion robust against inhomogeneity and finite-size effects in a disordered film? Benchmark: Benfatto, Castellani and Giamarchi 2009 [C-001] | ad hoc | TBKT(ϕ), Fig. 3(b) |

Dropped as not applicable: T-TRANSPORT 3–4 (Hall analysis); CL-SUPERCONDUCTIVITY 2, 3, 6 (the paper does not claim a new superconductor; superconductivity of this compound is established elsewhere, ref. [26]); CL-PHASE-TRANSITIONS 1, 3–6; T-LOW-NOISE 1, 3, 4, 6 (kept implicitly under P-33 to P-36); T-REPRODUCIBILITY 3, 4, 6, 7; T-MODEL-FITTING 2–6, 8; T-THIN-FILM-GROWTH 1, 3, 6–8 (growth conditions are given in full; no in situ monitoring or interfaces claimed).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 65 references (all except [40], the Supplemental Material placeholder), after DOIs were found through Crossref. Result: 65 match; no retraction or expression of concern. Corrections are attached to [31] (doi:10.1038/s41563-024-01832-0) and [32] (doi:10.1038/s41563-020-0761-1); neither is used for a claim that this review judges.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Xu et al., Nat. Commun. 16, 6780 (2025) | basis of method (vector-current angle-resolved transport; α = 3 criterion for TBKT); prior anisotropic phase stiffness | pp. 2, 3, 12, 14 | matches | none | high |
| [23] Zhang et al., Nat. Mater. 23, 356 (2024) | basis of method / benchmark for angle-resolved nonreciprocity; "tensorial" nonreciprocity | pp. 2, 3, 4, 6 | matches | none | high |
| [59] Hou et al., PRL 131, 027001 (2023) | (SM) extrinsic diode effect in thin films; the main alternative for intrinsic-origin claim | SM only | matches | none | high |
| [33] Lyu et al., Nat. Commun. 12, 2703 (2021) | rectification method; fabrication-induced asymmetry | pp. 3, 4, 5 | matches | none | medium |
| [41] Villegas et al., Science 302, 1188 (2003) | rectification method (vortex ratchet) | pp. 3, 4, 5 | matches | none | medium |
| [10] Wakatsuki et al., Sci. Adv. 3, e1602390 (2017) | theory/experiment of fluctuation-enhanced nonreciprocity; vortex barriers | pp. 3, 4, 11, 12 | matches | none | medium |
| [26] Chow, Luo, Ariando, Nature 642, 58 (2025) | source of a number (Tc ≈ 40 K in Sm-based nickelate films); capping | pp. 2, 3 | matches | none | medium |
| [48] Paghi et al., Nat. Commun. 16, 8442 (2025) | source of numbers (1-to-8 demultiplexer: 3 stages, 14 JoFETs, 6 gate lines) | p. 9 | matches | none | medium |
| [50] Grutter et al., PRB 114, 194505 (2026) | intrinsic magnetism of the compound (mechanism) | p. 12 | matches (title rendered with MathML in record; first author and year agree) | none | medium |
| [65] Nelson & Kosterlitz, PRL 39, 1201 (1977) | theoretical basis (universal jump) | SM | matches | none | low |

Background, low priority (record matches, no notice unless noted): [1]–[9], [11]–[21], [24], [25], [27]–[32] (corrections on [31], [32]), [34]–[39], [42]–[47], [49], [51]–[58], [60]–[64], [66].

### Incomplete or placeholder citations

- [40] is a placeholder: "See Supplemental Material at [URL will be inserted by publisher]". The Supplemental Material itself is not available.
- Refs. [52]–[66] are cited only in the Supplemental Material, so their use cannot be checked.

### Relevant work not cited

- Geometric current crowding as a cause of reduced and angle-dependent critical currents in patterned films: J. R. Clem and K. K. Berggren, Phys. Rev. B 84, 174510 (2011) [C-002]. Relevant because Ic(ϕ) in an eight-terminal disc is measured through contact pairs whose share of the current changes with ϕ.
- Inhomogeneity and finite-size effects on BKT analysis: L. Benfatto, C. Castellani and T. Giamarchi, Phys. Rev. B 80, 214506 (2009) [C-001]. Relevant because TBKT(ϕ) is extracted with the α = 3 criterion in a disordered metastable film.
