# Phase 1: Checklist and reference triage

Phase 1 was done in the main agent (this run had no tool for spawning sub-agents).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): all phase boundaries come from SQUID (MPMS3) dM/dH and AC susceptibility.
- `references/checklists/physics/condensed-matter/spin-resonance.md` (T-SPIN-RESONANCE): broadband CPW microwave absorption; the Kittel mode and the CCW gyration mode carry claims. Only the items on field/frequency determination and power apply.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the paper draws a phase diagram with transition fields versus angle.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the claims rest on field history, sweep direction, field cycling and the field at the sample in two different magnets.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one sample only; the paper itself says limits depend on sample shape.

Considered and not selected: CL-EXOTIC-GROUND-STATES (the LTS and tilted conical state are established in the literature; the paper claims no new state), T-NEUTRON-SCATTERING (no neutron data; only cited), T-CRYOGENICS-THERMOMETRY (all data at a single 5 K temperature; no temperature-dependent claims), T-MAGNETIC-IMAGING (no imaging).

Technique without a dedicated card: broadband coplanar-waveguide spectroscopy of helimagnon and skyrmion modes in bulk chiral magnets (the spin-resonance card targets ESR/FMR parameters). Ad hoc items AH-1 to AH-4 cover it.

Card items dropped as plainly not applicable: T-MAGNETOMETRY 2 (substrate background; bulk crystal), 3 (contamination; the claims concern field positions of features, not moment size), 5 (normalisation; no absolute values used), 7 (M(T) quantities; none); T-SPIN-RESONANCE 3 (spin counting), 4 (lineshape fitting; no fits), 5 (Kittel fit; none), 6 (damping; only cited), 7, 8 (spin pumping); CL-PHASE-TRANSITIONS 5, 6 (critical exponents, quantum criticality); T-SAMPLE-ENVIRONMENT 4 (strain), 5 (atmosphere; insulating oxide in cryostat); T-REPRODUCIBILITY-ACROSS-SAMPLES 5, 7 (ageing, round robin).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | No statement in paper |
| P-2 | Is the analysis described well enough to redo (dM/dH differentiation, criteria for signatures)? | C-AVAILABILITY 2 | Sec. II.A, III.A–B |
| P-3 | Does each quantity have the same value wherever it appears (angular limits 20°/40°, Hs1, Hs2, Hc1, Hc2)? | C-CONSISTENCY 1 | Abstract, Secs. III.B, IV, V, Figs. 1, 2 |
| P-4 | Can the derived numbers be recomputed (1/cos α shifts for Hs1, Hs2)? | C-CONSISTENCY 2 | Sec. IV.A, p. 7 |
| P-5 | Does each figure show what the text says (triangles in Fig. 1, shading in Fig. 2, CCW in Figs. 4, 5)? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-6 | Are separately presented measurements distinct data? | C-CONSISTENCY 4 | Figs. 3 vs 4(a), 5(a) |
| P-7 | Is there a comparison in which the effect should be absent, and is it absent there? | C-CONTROLS 1 | Uncycled vs cycled spectra (Figs. 3, 5); α ≥ 45° |
| P-8 | Were steps taken against expectation shaping the identification of weak signatures? | C-CONTROLS 2 | Hs1/Hs2 "resolved" cut-offs; CCW at 20° |
| P-9 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | Kinetic vs thermodynamic limit; AC excitation as cycling; angle-dependent demagnetization |
| P-10 | Is the evidence strong enough for each claim's tier? | C-EVIDENCE 1 | All headline claims (tier 2) |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Magnetometry vs microwave |
| P-12 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-13 | Does any value lie beyond established limits? | C-EVIDENCE 4 | Hc2 anisotropy vs [16, 42] |
| P-14 | Is each processing step described (normalization of S21, dM/dH, offsets in Fig. 1)? | C-PROCESSING 1 | Sec. II |
| P-15 | Are unprocessed data shown for the headline? | C-PROCESSING 2 | Figs. 1, 5 |
| P-16 | Do the features survive reasonable processing changes (numerical derivative noise)? | C-PROCESSING 3 | Hs1, Hs2 features in Fig. 1 |
| P-17 | Is the number of independent samples and repeats stated? | C-STATISTICS 1 | One sample, single sweeps |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | "decrease in strength", CCW spectral weight |
| P-19 | Are the choices of which angles and spectra to show disclosed? | C-STATISTICS 3 | Fig. 4 shows 8 of 19 angles; cycled 5°, 15°, 25° not shown |
| P-20 | Is the scatter consistent with the measurement (noise near weak features)? | C-STATISTICS 4 | Fig. 5(c) |
| P-21 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Transition fields; angular limits (2–3°) |
| P-22 | Are uncertainties carried into derived statements? | C-UNCERTAINTY 2 | "essentially unchanged" Hs1, Hs2 |
| P-23 | Is the calibration of field and angle described for both instruments? | C-UNCERTAINTY 3 | MPMS rotator; vector magnet |
| P-24 | Are sample dimensions, orientation, mounting given and is the moment correction stated? | T-MAGNETOMETRY 1 | Sec. II |
| P-25 | Is the signal size well above the detection limit, with repeats? | T-MAGNETOMETRY 4 | Small Hs1/Hs2 features |
| P-26 | Are sample shape and orientation stated, and is demagnetization handled where claims depend on internal field? | T-MAGNETOMETRY 6 | No correction; oblique fields on cuboid; Hs1/Hs2 constancy |
| P-27 | How were the microwave frequency and the field at the sample determined? | T-SPIN-RESONANCE 1 | Vector magnet offsets (15 mT at 90°) |
| P-28 | Are microwave power and conditions stated, and is the excitation non-perturbing? | T-SPIN-RESONANCE 2 | VNA power unstated |
| P-29 | Does a measurement that couples to the order (here, the skyrmion texture) support the phase assignment, beyond kinks? | CL-PHASE-TRANSITIONS 1 | Hs1/Hs2 from dM/dH features; CCW mode |
| P-30 | Are features sharp transitions or crossovers / coexistence? | CL-PHASE-TRANSITIONS 2 | Coexistence acknowledged, p. 3 |
| P-31 | Is the anomaly consistent with the bulk volume taking part (volume fraction)? | CL-PHASE-TRANSITIONS 3 | "qualitative measure of volume fraction" |
| P-32 | Is hysteresis shown to belong to the sample, not the measurement? | CL-PHASE-TRANSITIONS 4 | LTS hysteresis, p. 4 |
| P-33 | Is the width of transitions intrinsic or from inhomogeneity (demagnetization)? | CL-PHASE-TRANSITIONS 7 | Oblique fields |
| P-34 | How was the field at the sample determined and the remanent field corrected? | T-SAMPLE-ENVIRONMENT 1 | Both magnets, low-field features (Hs1 = 14 mT) |
| P-35 | Is the full thermal and field history stated for each data set? | T-SAMPLE-ENVIRONMENT 2 | Microwave protocol between angles |
| P-36 | Are sweep direction, rate and dwell time stated, and both directions shown? | T-SAMPLE-ENVIRONMENT 3 | Kinetic nucleation depends on rate |
| P-37 | How many samples were measured, and is the result typical? | T-REPRODUCIBILITY 1 | One cuboid |
| P-38 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | None |
| P-39 | Is variation related to measured sample properties (shape)? | T-REPRODUCIBILITY 3 | Sample-shape dependence acknowledged p. 7 |
| P-40 | Are preparation details sufficient? | T-REPRODUCIBILITY 4 | CVT growth, by citation |
| P-41 | Is the comparison with other labs' results set against their conditions? | T-REPRODUCIBILITY 6 | [14], [24], [17] comparisons |
| AH-1 | Is the identification of the CCW gyration mode based on its frequency position below the ±Q modes, its field dependence, and its appearance only after nucleation protocols, as established for Cu2OSeO3? Benchmark: [27] Aqeel et al., PRL 126, 017202 (2021) (C-003); [32] Schwarze et al., Nat. Mater. 14, 478 (2015) (C-008). | ad hoc | Sec. III.C |
| AH-2 | Is the excitation-field geometry (in-plane vs out-of-plane components relative to the static field) stated, given that CCW and ±Q modes couple to transverse fields and the breathing mode to longitudinal ones? Benchmark: [27] (C-003), which states that in-plane excitation drives gyration modes and out-of-plane excitation the breathing mode; [32] (C-008, abstract only, unverified). | ad hoc | Sec. II.B, p. 6 |
| AH-3 | Is the spectral weight compared at matched fields and normalised to account for changing coupling with angle, before reading it as a volume-fraction proxy? Benchmark: [27] (C-003), [29] Lee et al., JPCM 34, 095801 (2022) (C-004). | ad hoc | Fig. 5, Sec. IV.B |
| AH-4 | Is the field-cycling protocol (amplitude, number, rate, Hcyc relative to boundaries) specified and comparable across angles? Benchmark: [29] (C-004); [14] Chacon et al., Nat. Phys. 14, 936 (2018) (C-001). | ad hoc | Sec. II.B |

No user concerns (standard review).

## Part B: Reference triage

`scripts/verify_citations.py` was run on all 54 references with DOIs found through Crossref bibliographic queries (54 matches; "title not found" notes were MathML in the Crossref title and were checked by hand). No corrections, retractions or expressions of concern were reported.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 14 Chacon et al., Nat. Phys. 14, 936 (2018) | Main comparison: LTS persists under 40° rotation; field oscillations increase LTS; LTS absent for ⟨110⟩, ⟨111⟩; tilted domains | pp. 1, 2, 4, 6, 7 | matches | none | high |
| 16 Halder et al., PRB 98, 144429 (2018) | Basis of method: definitions of Ht1, Ht2, Hs1, Hs2; inflection points of Im χ; ⟨100⟩ phase diagram | pp. 2–4, 6, 7 | matches | none | high |
| 27 Aqeel et al., PRL 126, 017202 (2021) | Basis of method: CCW mode as LTS indicator; Kittel-mode kink at Ht2; ±Q modes; spin-wave modes | pp. 1, 2, 4, 5, 7 | matches | none | high |
| 29 Lee et al., JPCM 34, 095801 (2022) | Source of statement: LTS resonance intensity increases with cycles up to several thousand | pp. 1, 2, 5, 7 | matches | none | high |
| 24 Moody et al., PRR 3, 043149 (2021) | Comparison: SANS angular dependence of tilted conical in Zn-Cu2OSeO3 | pp. 1, 6 | matches | none | medium |
| 21 Prasai et al., PRB 99, 020403 (2019) | One of two supports for LTS absence along ⟨110⟩/⟨111⟩ | p. 1 | matches | none | medium |
| 22 Leonov et al., PRR 2, 043386 (2020); 26 Leonov & Pappas, Front. Phys. 11, 1105784 (2023) | Theoretical basis: energies only for high-symmetry directions | pp. 1, 6 | matches | none | medium |
| 17 Bannenberg et al., npj QM 4, 11 (2019) | Comparison: skyrmions at low T for all directions after rapid cooling | pp. 1, 7 | matches | none | medium |
| 32 Schwarze et al., Nat. Mater. 14, 478 (2015) | Basis of mode assignments (±Q, CCW, demagnetization dependence) | pp. 1, 5, 6 | matches | none | medium |
| 42 Grigoriev et al., PRB 91, 224429 (2015) | Comparison: Hc2 anisotropy | p. 4 | matches | none | low |
| 46 Stasinopoulos et al., APL 111, 032408 (2017) | Source of number: damping ~10⁻⁴ | p. 4 | matches | none | low |

Background, low priority, all matching their records with no notices: 1–13, 15, 18–20, 23, 25, 28, 30, 31, 33–41, 43–45, 47–54.

### Incomplete or placeholder citations

None. Every bracketed citation in the text has an entry; every entry is cited.

### Relevant work not cited

None identified with a specific source that could be checked in this run.
