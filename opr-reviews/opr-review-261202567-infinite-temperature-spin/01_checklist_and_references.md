# Phase 1: Checklist and reference triage

Run note: this run had no tool for spawning sub-agents, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- `references/checklists/physics/quantum-information/defect-qubits.md` (T-DEFECT-QUBITS): colour-centre ensemble, claims rest on ODMR, coherence times and charge-state handling.
- `references/checklists/physics/quantum-information/analog-quantum-simulation.md` (T-ANALOG-QUANTUM-SIMULATION): the ensemble is used to emulate a dipolar XXZ model and claims about its transport dynamics rest on the measurements.
- `references/checklists/physics/condensed-matter/van-der-waals-materials.md`: exfoliated hBN flakes; the 2D claim rests on flake thickness.
- `references/checklists/physics/methods/model-fitting.md`: the dimensionality claim rests on a fitted stretch exponent.
- `references/checklists/physics/methods/monte-carlo-inference.md`: densities and the interpretation of C^ZZ rest on comparison with stochastic DTWA trajectory simulations.
- `references/checklists/physics/methods/reproducibility-across-samples.md`: claims rest on one flake per condition (as far as stated) and compare samples.

Considered and not selected: `condensed-matter/scanning-probe-microscopy.md` (AFM is used only for a single step height; its items are covered by the van der Waals layer-number item), `methods/first-principles-evidence.md` (DFT hyperfine tensors are taken from Ref. [53], not computed here), `condensed-matter/spin-resonance.md` (concerns EPR g-factors and spin counts, not used).

Techniques with no card: disorder-winding measurement of local autocorrelations; stretched-exponent ("many-body noise spectroscopy") inference of dimensionality; hydrodynamic interpretation of local autocorrelators. Ad hoc items P-46 to P-49 cover them.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-3 and SM Figs. 8, 12-17 available? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Are DTWA, ED and coefficient-extraction codes available, or described precisely enough to reimplement? | C-AVAILABILITY 2 | SM III, VI |
| P-3 | Does each reported quantity (T2, β, densities, spacings, Rabi frequency) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Table I, main p. 4, SM III |
| P-4 | Are uncertainties of A, the 850 ns baseline and the driven fraction 0.34 propagated into the densities 27 and 68 ppm? | C-UNCERTAINTY 2 | SM Eq. (11), Table I |
| P-5 | Are field, Rabi frequency and AFM height calibrated? | C-UNCERTAINTY 3 | SM I |
| P-6 | Is there a control in which the claimed effect (β < 1; interaction-driven C^ZZ decay) should be absent, and is it absent? | C-CONTROLS 1 | L2, M2 (thin, low density); L3 (dilute transport control) |
| P-7 | Was any analysis fixed before data were seen, or blinded? | C-CONTROLS 2 | note only |
| P-8 | Are ordinary alternatives to β < 1 (inhomogeneous rate distribution, surface/substrate noise, combined nuclear and dipolar decay) and to slower C^ZZ decay (extrinsic decay differences, weaker coupling) tested by measurement? | C-CONTROLS 3 | Fig. 2e, Fig. 3d |
| P-9 | Is each processing step (differential normalisation, exclusion of first N = 2 points, coefficient extraction Eqs. 65-68) described with parameters? | C-PROCESSING 1 | SM III.A, VI.C |
| P-10 | Are unprocessed signals shown next to extracted correlators? | C-PROCESSING 2 | SM Figs. 12, 14, 15 |
| P-11 | Does β survive changes to the fit window? | C-PROCESSING 3 | Fig. 2c-e |
| P-12 | Does more than one independent method support dimensionality and density? | C-EVIDENCE 2 | main p. 4, SM III.D |
| P-13 | Does each abstract/outlook conclusion match a body result in scope? | C-EVIDENCE 3 | abstract, outlook |
| P-14 | Does each quantity have one value throughout (27 vs 28 ppm; 3/8 vs 0.34; donor ratio)? | C-CONSISTENCY 1 | main p. 4, Ref. [57], SM III |
| P-15 | Can densities and spacings be recomputed from the stated inputs? | C-CONSISTENCY 2 | SM Eq. (11) |
| P-16 | Do the figures show what the text says (β = 2/3 vs SM Fig. 8b; error bars on Fig. 3)? | C-CONSISTENCY 3 | Fig. 2e, Fig. 3, SM Fig. 8 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2c-e, SM Fig. 8a |
| P-18 | How many flakes/spots per condition; what is one sample? | C-STATISTICS 1 | Table I |
| P-19 | Are β differences stated as effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 2e |
| P-20 | Are analysis choices (τ0 range, excluded points, fit window, τ_wind) disclosed and justified? | C-STATISTICS 3 | SM II.A, III.A, VI.A |
| P-21 | Is the scatter consistent with error bars? | C-STATISTICS 4 | Figs. 2, 3 |
| P-22 | Is the V_B^− charge-state fraction and charge dynamics handled so it does not mimic spin decay? | T-DEFECT-QUBITS 2 | differential readout, SM III.B |
| P-23 | Are linewidth and hyperfine structure accounted for in driving (partial driving)? | T-DEFECT-QUBITS 3 | SM III.A |
| P-24 | Is each coherence time named with sequence, pulse number, fit function and stretch exponent, and is T1 given for comparison? | T-DEFECT-QUBITS 4 | Table I, SM Fig. 9 |
| P-25 | Is the target XXZ model derived from the platform with neglected terms estimated (two-level truncation, off-resonant spins, couplings to undriven spins)? | T-ANALOG-QS 1 | main Eq. (2), SM Eq. (7) |
| P-26 | Are Hamiltonian parameters (J0, density) measured independently of the claimed result? | T-ANALOG-QS 2 | SM III.B |
| P-27 | Is the method validated in a tractable regime? | T-ANALOG-QS 3 | L3 control, SM Fig. 13 |
| P-28 | Are numerical methods named, approximations and convergence shown, and fitted vs measured parameters separated? | T-ANALOG-QS 4 | SM III.B, VI, VII |
| P-29 | Are decoherence time scales (T1, dynamic disorder, pulse errors) given next to protocol duration? | T-ANALOG-QS 5 | SM VI |
| P-30 | Is the prepared state the claimed infinite-temperature state? | T-ANALOG-QS 6 | SM V, VI.A |
| P-31 | Is inhomogeneity within the probed spot (thickness, density, drive) addressed? | T-ANALOG-QS 7 | Fig. 1d-f |
| P-32 | Are preparation/detection errors quantified and propagated into reported correlators? | T-ANALOG-QS 8 | SM Eqs. (65)-(68) |
| P-33 | How was layer number/thickness determined and is it confirmed by a second method? | vdW 1 | Fig. 1e,f |
| P-34 | Is the probed spot in a clean, uniform region of the flake? | vdW 4 | Fig. 1d-f |
| P-35 | Are processing history and dielectric environment (SiO2/Si, no encapsulation) stated, and could substrate proximity affect thin flakes differently? | vdW 7, 8 | SM I.A |
| P-36 | Is a single stretched exponential the right model when nuclear and dipolar decays both contribute? | model-fitting 1 | Fig. 2e, SM Fig. 8 |
| P-37 | Are T2 and β correlated in the fit, and is β determined on its own? | model-fitting 2 | Table I |
| P-38 | Are residuals shown? | model-fitting 4 | Fig. 2 |
| P-39 | Which parameters are fixed (850 ns, 0.34, J0) and how do results change? | model-fitting 6 | SM Eq. (11) |
| P-40 | How were fitted uncertainties obtained? | model-fitting 7 | Table I |
| P-41 | Is the simulation validated against data where the inferred quantity does not matter? | MC-inference 1 | L3, SM Fig. 13 |
| P-42 | Are finite-size effects of the simulations controlled? | MC-inference 5 | SM III.B (N ≈ 50-200), VII (≈1000) |
| P-43 | How many flakes were made and measured; is H2 typical? | reproducibility 1 | Table I |
| P-44 | Is variation between samples tied to measured properties? | reproducibility 3 | Table I |
| P-45 | Is the disagreement with literature densities compared with spread between methods? | reproducibility 6 | SM Table III |
| P-46 | Is the stretch-power/dimension relation applied in the regime where it was derived (probe-bath Ising coupling, DEER early time vs echo/XY-8 self-decoherence)? Benchmark: Davis et al. 2023 [C-001]. | ad hoc | Eq. (1), Fig. 2e |
| P-47 | Does the disorder-winding protocol meet its conditions (static, spatially uncorrelated disorder; full phase randomisation)? Benchmark: Peng et al. 2023 [C-002]. | ad hoc | Fig. 3a,b, SM VI |
| P-48 | Is the measured window in the hydrodynamic (post-equilibration) regime when transport language is used? Benchmark: Zu et al. 2021 [C-003]. | ad hoc | main p. 4-5, SM VII |
| P-49 | Are 2D and 3D compared at matched coupling (areal vs volumetric density), so that a difference reflects dimension rather than coupling strength? Benchmark: Davis et al. 2023, Eq. (3) density in D-dimensional volume [C-001]. | ad hoc | Fig. 3d |

Dropped card items: C-EVIDENCE 1 and 4 (no tier-3 claim; no value beyond an established limit); T-DEFECT-QUBITS 1, 5, 6, 7 (defect identity is routine from ZFS and hyperfine; no readout-fidelity, brightness or optical-linewidth claims); vdW 2, 3, 5, 6 (no twist, strain, doping or contacts); model-fitting 3, 5, 8; MC-inference 2, 3, 4, 6, 7, 8 (trajectory sampling, no MCMC or priors); reproducibility 2, 4, 5, 7.

All ad hoc benchmarks (C-001, C-002, C-003) were opened in this run (see 04_references/).

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 74 references with a DOI or arXiv identifier (identifiers found through Crossref bibliographic search). All 74 records match the reference text (first author, year, title); no correction, expression of concern or retraction was reported on any of them.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Davis et al., Nat. Phys. 19, 836 (2023) | theoretical basis of Eq. (1), β = D/3 | main p. 3 | matches | none | high |
| [26] Peng et al., Nat. Phys. 19, 1027 (2023) | basis of method (disorder winding) | main p. 2, 4 | matches | none | high |
| [25] Martin et al., PRL 130, 210403 (2023) | basis of method (disorder winding, spin-locking) | main p. 2, 4; SM VI | matches | none | medium |
| [12] Zu et al., Nature 597, 45 (2021) | theoretical/experimental basis of C^ZZ ∝ t^(-d/2) and disorder-induced memory | main p. 4-5 | matches | none | high |
| [51] Gong et al., Nat. Commun. 14, 3299 (2023) | prior V_B^− XY-8/DROID density method; comparison | main p. 2; SM II, III.D | matches | none | high |
| [53] Ivády et al., npj Comput. Mater. 6, 41 (2020) | source of hyperfine tensors (SM Table II) used for nuclear-limit estimate | main p. 2; SM III.C | matches | none | medium |
| [54] Clua-Provost et al., PRL 131, 126901 (2023) | source of Azz ≈ 66 MHz | main p. 2 | matches | none | medium |
| [48] Choi et al., PRX 10, 031002 (2020); [52] Zhou et al., PRX 10, 031003 (2020) | XY-8 / DROID method | main p. 2 | matches | none | medium |
| [55] Haykal et al., Nat. Commun. 13, 4347 (2022); [56] Durand et al., PRL 131, 116902 (2023) | impurities/damage alternative; few-layer V_B^− | main p. 3 | matches | none | medium |
| [58] Khemani et al., PRX 8, 031057 (2018); [59] Ye et al., PRL 125, 030601 (2020) | diffusion expected at late times | main p. 4 | matches | none | medium |
| [60] Bulchandani et al., PRL 119, 220604 (2017) | cited with [12] for disorder-induced cluster memory | main p. 4 | matches | none | medium |
| [64]-[66] DTWA methods | basis of simulation method | SM III.B | matches | none | medium |
| [39], [47] Gottscholl et al. | D_gs ≈ 3.48 GHz | main p. 2 | matches | none | low |
| [42]-[46] samples and SM | sample growth, irradiation | main p. 2 | [42] is the SM; others match | none | low |

Background, low priority (records checked, all match, no notices): [1]-[7], [9]-[11], [13]-[18], [20]-[24], [27]-[38], [40], [41], [43]-[45], [49], [50], [61], [62], [67]-[77], and [8] (arXiv:2512.19781).

### Incomplete or placeholder citations

- Ref. [42]: "See Supplemental Material at [URL]" (placeholder).
- Refs. [8] and [63] are the same work, listed twice.
- Ref. [41]: "Nature Materials , 1 (2024)": no volume; the record gives volume 23, pages 1379-1385.
- Ref. [60] is cited for disorder-induced long memory of strongly coupled clusters; its full text (opened, C-005) treats clean integrable systems and does not mention disorder or clusters.

### Relevant uncited work

None identified that can be named with confidence.
