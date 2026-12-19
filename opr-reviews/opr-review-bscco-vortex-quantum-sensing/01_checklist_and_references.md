# Phase 1: Checklist and reference triage

Phase 1 was run in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/magnetic-imaging.md` (T-MAGNETIC-IMAGING): NV stray-field imaging of vortices.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): vortex solid-to-liquid transition, BKT temperature, phase diagram.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): 22-parameter joint fit and claims resting on fitted parameters.
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): vortex location, Voronoi flux, structure factors, correlation functions from camera images.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): two flakes, one aged sample.
- `references/checklists/physics/quantum-information/defect-qubits.md` (T-DEFECT-QUBITS): NV ODMR, T1, T2, charge state.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): claims rest on sample temperatures and transition temperatures (the card's "bases a claim on a sample temperature, a temperature dependence, a transition temperature" clause applies; the measurements are at 10-105 K, not below 4 K).

Considered and not selected: `condensed-matter/superconductivity.md` (the paper does not claim new superconductivity or a new Tc), `quantum-information/quantum-sensing.md` (no beyond-SQL sensitivity claim), `condensed-matter/van-der-waals-materials.md` (500 nm flakes, no layer-number claim), `condensed-matter/stm-sts.md` (STM only cited).

Techniques with no card: NV relaxometry and echo noise spectroscopy of a material (T1/T2 as noise spectrometers) is only partly covered by T-DEFECT-QUBITS. Ad hoc items P-46 to P-48 below cover it, benchmarked against [C-005] and [C-006].

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 7 |
| P-2 | Is analysis code available or described well enough to rewrite? | C-AVAILABILITY 2 | Code statement p. 7; Methods VII-X |
| P-3 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | Tc values, U0, Γ0, dates (Methods XI) |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Reduced χ², TBKT/Tc, flux quantum, vortex spacing |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1-5, Ext. Data Figs. |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2a and Ext. Data Fig. 6; Fig. 3c and 3d |
| P-7 | Is there a comparison in which the effect should be absent, and is it absent? | C-CONTROLS 1 | Off-BSCCO subtraction; ZFC vs FC; vortex vs far regions |
| P-8 | Were steps taken to stop expectations shaping the analysis? | C-CONTROLS 2 | Model choice; fit ranges |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Noise mechanisms; Table III |
| P-10 | For tier-3 claims, is evidence strong enough? | C-EVIDENCE 1 | No tier-3 claim registered; checked for the BKT interpretation |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Melting (Γ2 and static field); vortex ID |
| P-12 | Do abstract and conclusions match results? | C-EVIDENCE 3 | "disambiguate", "quantitative multiparameter estimation" |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | Tc = 95.4 K for optimally doped BSCCO; c ≈ 41 η_BS |
| P-14 | Is each processing step described? | C-PROCESSING 1 | High-pass filtering, background subtraction, Γ1′ subtraction |
| P-15 | Is unprocessed data shown? | C-PROCESSING 2 | Raw Γ1, Γ2 shown (Fig. 3d); raw field maps (Ext. Data Fig. 5) |
| P-16 | Do features survive changes in processing? | C-PROCESSING 3 | Filter cut-off; fit windows for ξ; Γ1′ subtraction |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Two flakes; one per measurement type |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Fitted parameters |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | Which datasets/fields shown; fixed parameters |
| P-20 | Is scatter consistent with stated uncertainties? | C-STATISTICS 4 | Γ1, Γ2 error bars; reduced χ² |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Γ0, Umin, Tc, NV depth, flake thickness |
| P-22 | Are uncertainties propagated, including from fixed parameters? | C-UNCERTAINTY 2 | λ0, d_f, z0, α held fixed |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | Field calibration, γ, temperature |
| P-24 | Sensor-to-sample distance and resolution stated and compared with features? | T-MAGNETIC-IMAGING 1 | NV depth ~100-120 nm vs vortex spacing 0.8-1.6 µm |
| P-25 | Which field component is measured and how converted? | T-MAGNETIC-IMAGING 2 | Δf = 2γB; NV orientation not stated |
| P-26 | Assumptions in reconstructing source quantities? | T-MAGNETIC-IMAGING 3 | Voronoi flux integration; vortex field model (Eq. S6) |
| P-27 | Field and temperature at the sample; probe influence (laser)? | T-MAGNETIC-IMAGING 7 | 30 mW green over 400 µm² |
| P-28 | Is the order parameter or broken symmetry named and measured? | CL-PHASE-TRANSITIONS 1 | Vortex lattice order (g6, S(q)) across T* |
| P-29 | Sharp transition or crossover? | CL-PHASE-TRANSITIONS 2 | Γ2 cutoff at T*; BKT step |
| P-30 | Bulk thermodynamic signature / volume fraction? | CL-PHASE-TRANSITIONS 3 | Melting identified from Γ2 and static field only |
| P-31 | What fixes the order of the transition? | CL-PHASE-TRANSITIONS 4 | Abrupt Γ2 drop; no hysteresis study shown for T* |
| P-32 | For scaling collapse: range, how critical point fixed? | CL-PHASE-TRANSITIONS 5 | Fig. 4e collapse |
| P-33 | Breadth of transition, intrinsic or inhomogeneous? | CL-PHASE-TRANSITIONS 7 | Width w = 0.45 K; Tc screening width |
| P-34 | Is the model form and number of parameters justified? | T-MODEL-FITTING 1 | 22 parameters, three mechanisms |
| P-35 | Parameter correlations reported? | T-MODEL-FITTING 2 | Γ0 vs C1, U0 vs Tm0, c vs φ |
| P-36 | Weights match noise? | T-MODEL-FITTING 3 | Γ2 weighted equally |
| P-37 | Residuals shown; more than a single χ²? | T-MODEL-FITTING 4 | Reduced χ² = 1.18 only |
| P-38 | Model comparison criterion? | T-MODEL-FITTING 5 | Table IV (J values), Table III |
| P-39 | Fixed parameters: basis and sensitivity? | T-MODEL-FITTING 6 | λ0, d_f, z0, α, Tc |
| P-40 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Covariance matrix |
| P-41 | Background, filtering and processing that may create features? | T-IMAGE-ANALYSIS 1, 5 | High-pass filtering; autocorrelation insets |
| P-42 | Pixel calibration, sampling vs feature size? | T-IMAGE-ANALYSIS 3 | Vortex spacing, Voronoi cells |
| P-43 | Segmentation rules and validation? | T-IMAGE-ANALYSIS 6 | Vortex centroid detection; "vortex" (<0.5 µm) vs "far" (>1.6 µm) regions |
| P-44 | Choice of fields of view? | T-IMAGE-ANALYSIS 7 | One field of view per sample |
| P-45 | NV charge state, ODMR power broadening, which coherence time? | T-DEFECT-QUBITS 2, 3, 4 | Methods IV; Γ2 from Hahn echo; Γ1 from T1 |
| P-46 | Is the NV noise filter function (echo band, NV transition frequency at each field) stated and used correctly in mapping models to Γ1 and Γ2? | ad hoc [C-005], [C-006] | Methods VII-IX |
| P-47 | Is the noise attributed to the sample separated from intrinsic NV relaxation, phonon-driven T1 changes with temperature and surface noise? | ad hoc [C-005] | Off-BSCCO subtraction, Fig. 3c caption |
| P-48 | Are field-dependent predictions of competing noise models (quasiparticle, Gaussian/critical fluctuations, vortex liquid diffusion) tested against the field dependence observed, including prior NV results on BSCCO? | ad hoc [C-005], [C-006] | Table III; Sec. V |
| P-49 | How many samples, best or typical? | T-REPRODUCIBILITY 1, 2 | Two flakes, different properties |
| P-50 | Sample-to-sample variation related to measured properties (doping, thickness)? | T-REPRODUCIBILITY 3 | Tc 86.4 vs 95.4 K |
| P-51 | Ageing and sample history stated? | T-REPRODUCIBILITY 5 | Methods XI |
| P-52 | Comparisons with other laboratories against spread and conditions? | T-REPRODUCIBILITY 6 | B0, U0, TBKT/Tc, d |
| P-53 | Which thermometer, calibration? | T-CRYOGENICS 1 | Not stated |
| P-54 | Sensor vs sample temperature under measurement conditions (laser, microwave)? | T-CRYOGENICS 2 | Not stated |
| P-55 | Settling time after temperature changes? | T-CRYOGENICS 7 | Temperature sweeps |

Dropped as not applicable: C-CONTROLS 2 partly (no randomization possible in a single-sample physics measurement; kept as P-8 for model choice); T-MAGNETIC-IMAGING 4-6 (Lorentz TEM, Kerr, XMCD); CL-PHASE-TRANSITIONS 6 (quantum criticality); T-MODEL-FITTING 8 (instrument response: noise corner frequencies are not near an instrument response); T-IMAGE-ANALYSIS 2, 4, 8 (no scanned images, no ML pipeline; detector linearity noted under P-41); T-REPRODUCIBILITY 4, 7; T-DEFECT-QUBITS 1, 5-7; T-CRYOGENICS 3-6 (no millikelvin devices; thermometer self-heating and magnetoresistance at 10-100 K and ≤129 G are minor).

## Part B: Reference triage

Record check: `scripts/verify_citations.py` run on 60 references with DOIs or arXiv ids (found through Crossref and arXiv): all 60 "matches"; no correction or retraction notice reported. [29] has no identifier in the paper (cited as "(2025), version Number: 2"); found as arXiv:2502.04439 (v3 dated 27 Oct 2026, title now "...in a cuprate thin film"). [31] arXiv:2602.20265 also has a published record (doi:10.1103/dyvk-lwc6). [33] is "See supplementary information" (Methods and Extended Data, present in the PDF).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Zeldov et al., Nature 375, 373 (1995) | Source of melting-line form, α = 1.55, and benchmark for B0 = 1044 G; basis for identifying Γ2 cutoff as melting | Sec. IV p. 3; Sec. VI p. 5; Fig. 3d caption; Methods VIII | matches | none found | high |
| [13] Palstra et al., PRB 41, 6621 (1990) | Benchmark for U0 = 624 K and U0SC = 944 K; basis of U(T) = U0(1−T/Tc) | Sec. VI p. 5; Methods VII, IX | matches | none found | high |
| [53] Zeljkovic et al., Science 337, 320 (2012) | Benchmark for hop distance d = 6.18 nm | Sec. VI p. 4 | matches | none found | medium |
| [7] Anderson and Kim, RMP 36, 39 (1964) | Theoretical support for Γ0 value; flux creep theory | Sec. VI p. 4; Methods VII | matches | none found | medium |
| [49] Zhang et al., RSC Adv. 13, 25797 (2023) | Benchmark for TBKT/Tc = 0.96 | Sec. V p. 4 | matches | none found | high |
| [50] Li et al., EPL 72, 451 (2005) | Benchmark for TBKT/Tc | Sec. V p. 4 | matches | none found | high |
| [51] Weyeneth et al., PRB 79, 214504 (2009) | Benchmark for TBKT/Tc | Sec. V p. 4 | matches | none found | high |
| [29] Liu et al., arXiv:2502.04439 | Prior NV noise study of BSCCO; comparison for novelty and for near-Tc noise | Sec. I p. 1; Sec. V p. 3; Table III | incomplete in paper (no identifier); record found | none found | high |
| [31] Cheng et al., arXiv:2602.20265 | Theoretical basis for several alternative models in Table III | Sec. V p. 3; Table III | matches | none found | high |
| [11] Oral et al., PRL 80, 3610 (1998) | Supports sharp loss of static vortex contrast at melting | Sec. IV p. 3 | matches | none found | medium |
| [40] Coffey and Clem, PRL 67, 386 (1991) | Theoretical basis of supercurrent decay/conductivity model (Eq. 3, S22) and M2 | Sec. V; Methods IX, XIII | matches | none found | medium |
| [47] Halperin and Nelson, JLTP 36, 599 (1979) | Theoretical basis of BKT free-vortex density and Eq. S22 | Sec. V; Methods IX | matches | none found | medium |
| [38] Bardeen and Stephen, PR 140, A1197 (1965) | Basis of drag η_BS | Sec. IV; Methods VIII | matches | none found | medium |
| [35], [36] Ferrari et al. 1990; Lee et al. 1995 | Prior low-frequency flux-noise measurements in BSCCO | Sec. IV p. 3 | matches | none found | low |
| [37] Bachman et al., PRL 80, 1726 (1998) | Prior kHz noise below melting (YBCO NMR) motivating jitter model | Sec. IV p. 3 | matches | none found | medium |
| [52] Corson et al., Nature 398, 221 (1999) | Analogy: thermally activated supercurrent decay in THz conductivity | Sec. V p. 4 | matches | none found | low |
| [17] Abrikosov (1957) | Vortex lattice constant | Sec. II | matches | none found | low |

Background, low priority (records match, no notices): [1]-[6], [9], [10], [12], [14]-[16], [18]-[28], [30], [32], [34], [39], [41]-[46], [48], [54]-[62]. [23], [30], [32], [44] are arXiv preprints whose records match.

### Incomplete or placeholder citations

- [29] lacks any identifier, venue or URL ("(2025), version Number: 2"); its LaTeX markup is unrendered ("Bi$ 2$Sr$ 2$...").
- [33] is a placeholder "See supplementary information" used for the in-PDF Methods; harmless but nonstandard.
- Ext. Data Fig. 9 cites "Fig. 9" from Methods VII as "(Fig. 9)"; Methods IX cites "Fig. 12(b)" for Ext. Data Fig. 12. Cosmetic.

### Relevant work not cited

- None that the review needs to add. The related Beidenkopf et al. study of doping-dependent melting in BSCCO (arXiv:0704.1902) was found during Phase 4 searches but is not needed by any verdict and is not cited in the review.

### Reading list for Phase 4 (fixed in Phase 2)

[8], [13], [49], [50], [51], [29], [31]; plus [53] and [11] at medium priority if time allows.
