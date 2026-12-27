# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session; Part A and Part B were written by the main agent.

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`
- `references/checklists/physics/amo/quantum-gases.md` (T-QUANTUM-GASES): degenerate Fermi gas; T/T_F and densities from imaging and trap model.
- `references/checklists/physics/amo/feshbach-resonances.md` (T-FESHBACH-RESONANCES): interactions tuned by a magnetic field; 1/(k_F a) computed from the field.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): skewed-Gaussian peak fits, fitted desaturation function.
- `references/checklists/physics/quantum-information/analog-quantum-simulation.md` (T-ANALOG-QUANTUM-SIMULATION): ultracold-atom realization of the impurity Hamiltonian used to benchmark many-body theories.

Folders read: core, physics/amo, physics/methods, physics/quantum-information (index only for the last, card opened).

**Techniques with no card:** radio-frequency / two-photon Raman injection and ejection spectroscopy of impurities (linear-response conversion of transferred fraction into a spectral function). Ad hoc items P-37 to P-39 cover it.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Figs. 3–12 |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. III, App. B, D |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | E_F, T/T_F, α thresholds |
| P-4 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | E_F, τ_F, ξ, FWHM, Eq. (G1), Δ_M |
| P-5 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 4, 5, 8, 10, 12 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4/7, 6/12 |
| P-7 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | bare transition, non-interacting reference |
| P-8 | Were steps taken against expectation bias (blinding, fixed analysis)? | C-CONTROLS 2 | peak-extraction, desaturation fits |
| P-9 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | molaron interpretation; Sec. V shift |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | injection vs ejection |
| P-11 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. VI |
| P-12 | Does any value lie beyond established limits without comment? | C-EVIDENCE 4 | all quantities |
| P-13 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | desaturation, offset, rolling mean, peak fits |
| P-14 | Is unprocessed data shown or available for headline results? | C-PROCESSING 2 | α shown alongside I axis |
| P-15 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | Fig. 5 deviations; App. D methods |
| P-16 | Is the number of independent realizations stated? | C-STATISTICS 1 | Figs. 4–8 |
| P-17 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 5, 10a, 12b |
| P-18 | Are analysis choices (shown data, exclusions) disclosed? | C-STATISTICS 3 | "representative selection" in Figs. 3, 4 |
| P-19 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 4, 8 |
| P-20 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | E_F, T/T_F, 1/(k_F a), peak positions |
| P-21 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | theory bands, I(ħω) |
| P-22 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Rabi frequency Ω0, field, ω0 |
| P-23 | Is the conversion from images to temperature/density stated with trap parameters? | T-QUANTUM-GASES 3 | E_F, Fig. 11 |
| P-24 | How was T/T_F determined, and is the method valid? | T-QUANTUM-GASES 4 | T/T_F=0.19(3); App. E |
| P-25 | How was the magnetic field at the atoms calibrated, and how do drift and noise compare with features? | T-FESHBACH-RESONANCES 1 | 1/(k_F a); ω0 reference |
| P-26 | Is the resonance's broad/narrow character established? | T-FESHBACH-RESONANCES 3 | "finite-range effects can be neglected" |
| P-27 | Which formula and parameters convert field to scattering length? | T-FESHBACH-RESONANCES 4 | 1/(k_F a) values |
| P-28 | Is the fitted model (skewed Gaussian; saturation function) stated and justified? | T-MODEL-FITTING 1 | Fig. 3, Fig. 5 |
| P-29 | Are residuals and goodness of fit shown? | T-MODEL-FITTING 4 | theory vs data, Figs. 4, 7 |
| P-30 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | C0, C1; peak positions |
| P-31 | Is the instrument response (pulse) convolved where widths approach resolution? | T-MODEL-FITTING 8 | Eq. (1), S_τ |
| P-32 | Is the simulator checked in tractable regimes, and what supports results beyond them? | T-ANALOG-QUANTUM-SIMULATION 3 | FDA limit; weak coupling |
| P-33 | Are numerical methods named, converged, with independently measured inputs? | T-ANALOG-QUANTUM-SIMULATION 4 | FDA, Chevy, mass-gap |
| P-34 | Are decoherence, heating and loss times compared with protocol duration? | T-ANALOG-QUANTUM-SIMULATION 5 | ejection waiting times, repulsive polaron lifetime |
| P-35 | Is the prepared state shown to be the one claimed (thermal state at stated T)? | T-ANALOG-QUANTUM-SIMULATION 6 | Fig. 2; Sec. V |
| P-36 | How are trap inhomogeneity and finite size accounted for? | T-ANALOG-QUANTUM-SIMULATION 7 | App. C |
| P-37 | Is the drive within (or corrected for departure from) linear response, verified by drive-strength scans? Benchmark: Chen et al., Nat. Phys. 22, 1453 (2026) [C-007] | ad hoc | Sec. III |
| P-38 | Are injection and ejection spectra checked against the detailed-balance relation between them? Benchmark: Liu et al., PRA 102, 023304 (2020) [C-009] | ad hoc | Sec. IV |
| P-39 | Is the zero of frequency (bare transition) and any final-state or impurity–impurity shift accounted for? Benchmark: Yan et al., PRL 122, 093401 (2019) [C-001] (final-state correction of peak positions) | ad hoc | Figs. 5, 6, 12 |

**Dropped card items:** C-EVIDENCE 1 (no tier-3 claim); T-QUANTUM-GASES 1, 2, 5, 6 (no condensate or superfluid claim); T-FESHBACH-RESONANCES 2, 5, 6, 7, 8 (no resonance location, loss or three-body measurement reported here); T-MODEL-FITTING 2, 3, 5, 6 (fits are used for peak positions only; no model selection); T-ANALOG-QUANTUM-SIMULATION 1, 2, 8 (Hamiltonian is the physical one; calibration of its parameters covered by P-25 to P-27; readout covered in Ref. [40]).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 47 references that have, or were given, a DOI or arXiv identifier (46 match; [49] matched an arXiv preprint whose year, 2023, differs from the cited proceedings year, 2025, which is expected for a preprint of a later proceedings volume). No retraction, correction or expression of concern was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Yan et al., PRL 122, 093401 (2019) | comparison; source of the equal-mass behaviour (jump at T/T_F≈0.75) | Sec. V; Fig. 1a | matches | none found | high |
| [6] Ness et al., PRX 10, 041019 (2020) | sole support for "molaron observed" and equal-mass polaron–molaron crossover | Sec. I; Sec. V; Sec. VI | matches | none found | high |
| [8] Chen et al., Nat. Phys. 22, 1453 (2026) | basis of Eq. (1) and of the breakdown of linear response | Sec. III | matches | none found | high |
| [32] Chen et al., PRL 135, 193401 (2025) | theoretical basis: mass-gap theory, Δ_M/E_F=2m/M | Sec. I; App. F3 | matches | none found | high |
| [33] Rodríguez et al., arXiv:2608.30539 | theoretical basis: mass-gap FDA; crossing location | Sec. IV; Fig. 5 | matches | none found | high |
| [40] Rautenberg et al., arXiv:2608.27322 | source of key numbers (E_F, T/T_F, densities, apparatus, readout) | Sec. II; App. E | matches | none found | high |
| [47] Tajima & Uchino, PRA 99, 063606 (2019) | cited for "not captured by any existing theoretical model" | Sec. V | matches | none found | medium |
| [25] Hu & Liu, PRA 105, 043303 (2022) | Chevy-type finite-T theory; same sentence as [47] | Sec. I, V; App. F | matches | none found | medium |
| [38] Liu et al., PRL 125, 065301 (2020) | injection–ejection relation | Sec. IV | matches | none found | medium |
| [39] Liu et al., PRA 102, 023304 (2020) | FGR spectral response; injection–ejection mapping | Sec. III | matches | none found | medium |
| [24] Liu et al., PRL 122, 205301 (2019) | finite-T Chevy ansatz | Sec. I | matches | none found | medium |
| [27] Schmidt et al., Rep. Prog. Phys. 81, 024401 (2018) | FDA theoretical basis; Chevy breakdown for heavy impurities | Sec. I; App. F | matches | none found | medium |
| [34] Gong, arXiv:2609.03656 | finite-T mass-gap extension | Sec. I; App. F | matches | none found | medium |
| [42] footnote: repulsive-polaron lifetime estimate | own estimate, following [4, 57] | Sec. II | n/a (footnote) | n/a | medium |
| [35] Krom et al., manuscript in preparation | accompanying Letter (Tasaki–Crooks) | Sec. I | not found (unpublished) | n/a | medium |

Background, low priority (records match, no notices): [3], [4], [7], [9]–[23], [26], [28]–[31], [36], [37], [43], [48], [49], [52]–[57]. Not checked (no identifier): [1], [2] (Landau; Landau–Pekar), [44] (MathWorld web page), [45] (Steck lecture notes, web), [50] (JETP Lett. 1993), [51] (NATO Science Series chapter). [41] and [46] are footnotes.

**Incomplete or placeholder citations:** [35] is "manuscript in preparation" and cannot be consulted. No "[ref]" placeholders found.

**Relevant work not cited:** none identified with confidence. (Ref. [34], a finite-temperature mass-gap theory, is cited but not used for the finite-T comparison; this is noted as an open question, not a missing citation.)
