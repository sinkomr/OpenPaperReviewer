# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): Seebeck, Nernst and steady-state κ.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity and Hall, single-band carrier density and mobility.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): relaxation Cp, γ, ΘD, anomaly at TF.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): self-flux crystals.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): lambda-like anomaly at TF and onset temperatures.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Hamann fit, Debye fit, universal-scaling fit.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results from unstated number of crystals; comparison with other laboratories' CsCr6Sb6 values.

Not selected: `physics/methods/cryogenics-thermometry.md` (data reach only 2 K in a commercial PPMS and no headline claim rests on sub-4 K thermometry); ARPES, STS and µSR cards (the paper uses those results only by citation).

Techniques with no card: semiclassical Boltzmann estimates of thermoelectric coefficients (single parabolic band, Eq. 4) and the two-fluid universal Nernst scaling. Ad hoc items P-48 and P-49 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis code available or described well enough to repeat? | C-AVAILABILITY 2 | Eqs. 1–5 fits and estimates |
| P-3 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | TF, Tp, T*, m*, γ |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | γ0, m*, EF, ΘD, vs, q/2kF, SN, Zeeman, ν/T |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2(a) schematic, Fig. 3(a,b) sign, Fig. 2(d) |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2(a) 0 T vs 9 T |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | Enhancement below TF; no non-Kondo reference compound measured |
| P-8 | Protection against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | fit ranges (below 70 K; 30–80 K) |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | hybridization vs magnetic order vs phonon drag vs carrier-density change |
| P-10 | Is evidence strong enough for any tier-3 claim? | C-EVIDENCE 1 | none tier 3; applies weakly |
| P-11 | More than one independent kind of measurement per headline? | C-EVIDENCE 2 | S, ν, ρ, Cp; spectroscopy only by citation |
| P-12 | Conclusions in abstract matched to specific results? | C-EVIDENCE 3 | "hybridization-induced" |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | m* = 60 m0, ν/T |
| P-14 | Every processing step described? | C-PROCESSING 1 | antisymmetrization, κel subtraction, ν normalization |
| P-15 | Unprocessed data available? | C-PROCESSING 2 | Fig. 3(a) raw Syx(B) shown |
| P-16 | Robustness to processing choices? | C-PROCESSING 3 | m*, fit ranges, T* |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | fitted parameters |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | fit windows 30–80 K, below 70 K |
| P-20 | Scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3(a) noise |
| P-21 | Each quantity carries an uncertainty? | C-UNCERTAINTY 1 | all derived values |
| P-22 | Uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | m*, EF, Syx^sc, ℓph |
| P-23 | Calibration of instruments described? | C-UNCERTAINTY 3 | thermometers, thermocouples |
| P-24 | Heat-flow accounting in steady-state κ? | T-THERMAL-TRANSPORT 1 | κxx, ±5% losses |
| P-25 | Seebeck: ΔT and V at same place, slope method, contact checks? | T-THERMAL-TRANSPORT 2 | Sxx, Syx |
| P-26 | Electronic/lattice split: which Lorenz number, justified? | T-THERMAL-TRANSPORT 5 | κel via L0 |
| P-27 | Transverse signal attributed to an excitation: other carriers and phonons excluded? | T-THERMAL-TRANSPORT 7 | Nernst attributed to correlated quasiparticles |
| P-28 | Terminal configuration and ohmic contacts? | T-TRANSPORT 1 | ρxx, ρyx |
| P-29 | Geometry and conversion to resistivity; thickness measured how? | T-TRANSPORT 2 | 10 µm thick crystals |
| P-30 | Hall signal separated from offsets? | T-TRANSPORT 3 | ρyx antisymmetrization |
| P-31 | Hall model: single carrier type tested? | T-TRANSPORT 4 | single-band n, µ |
| P-32 | Current distribution and homogeneity | T-TRANSPORT 5 | thin flake Hall bar |
| P-33 | Excitation level and heating | T-TRANSPORT 6 | ρ at 2 K |
| P-34 | Sample mass and sample share of Cp | T-SPECIFIC-HEAT 1 | Fig. 2(b) |
| P-35 | Addenda subtraction | T-SPECIFIC-HEAT 2 | Fig. 2(b) |
| P-36 | Thermal contact in relaxation calorimetry | T-SPECIFIC-HEAT 3 | Fig. 2(b) |
| P-37 | Sharp transitions: how data were taken near the peak | T-SPECIFIC-HEAT 4 | anomaly at TF |
| P-38 | Lattice/Schottky backgrounds, fit range for γ | T-SPECIFIC-HEAT 7 | γ = 90, ΘD = 185 K |
| P-39 | Size of anomaly and entropy balance | T-SPECIFIC-HEAT 8 | anomaly at TF |
| P-40 | Model choice and number of free parameters | T-MODEL-FITTING 1 | Eq. 1 (6 params), Eq. 5 (3 params) |
| P-41 | Correlated, poorly determined parameters | T-MODEL-FITTING 2 | TK, TW, S, ρ1 |
| P-42 | Residuals and goodness of fit | T-MODEL-FITTING 4 | Figs. 1(c), 3(d) |
| P-43 | Comparing models | T-MODEL-FITTING 5 | Eq. 5 vs other monotonic forms |
| P-44 | Fixed parameters and limits | T-MODEL-FITTING 6 | r = 0, constant m* |
| P-45 | How fitted uncertainties were obtained | T-MODEL-FITTING 7 | all fits |
| P-46 | Number of samples measured, best vs typical | T-REPRODUCIBILITY 1 | all |
| P-47 | Comparison with values from other laboratories | T-REPRODUCIBILITY 6 | n, γ, TK, Cp anomaly vs Ref. [26]; TF vs [28,29] |
| P-48 | Is the semiclassical relation (Eq. 4) applied within its regime (T ≪ TF, single band)? Benchmark: Behnia 2009 [C-005] | ad hoc | Fig. 3(b,c) |
| P-49 | Is the universal Nernst scaling used with T* fixed independently or fitted, and over the range where it is reported to hold? Benchmark: Yang 2020 [C-004] | ad hoc | Fig. 3(d) |
| P-50 | Growth route and conditions reported | T-CRYSTAL-GROWTH 1 | "as described in Ref. [26]" |
| P-51 | Residues from flux | T-CRYSTAL-GROWTH 4 | Sb flux inclusions |
| P-52 | Measured composition vs nominal | T-CRYSTAL-GROWTH 5 | none shown |
| P-53 | Which sample each measurement was made on | T-CRYSTAL-GROWTH 8 | all figures |
| P-54 | Order parameter coupled to the claimed transition | CL-PHASE-TRANSITIONS 1 | Cp anomaly at TF |
| P-55 | Transition or crossover | CL-PHASE-TRANSITIONS 2 | TF |
| P-56 | Bulk thermodynamic signature and volume fraction | CL-PHASE-TRANSITIONS 3 | Cp anomaly vs µSR 45% volume fraction |
| P-57 | Inhomogeneity and broadened transitions | CL-PHASE-TRANSITIONS 7 | width of anomaly |

Dropped as not applicable: T-THERMAL-TRANSPORT 3 (3ω), 4 (laser flash), 6 (thermal Hall), 8 (zT); T-SPECIFIC-HEAT 5 (ac calorimetry), 6 (DSC); T-MODEL-FITTING 3 (weighting: no counting data; folded into P-42), 8 (instrument resolution); T-REPRODUCIBILITY 2–5 and 7 (folded into P-46/P-53; no round robin); T-CRYSTAL-GROWTH 2, 3, 6, 7 (no solid-state reaction; phase relations, homogeneity and single-grain questions are folded into P-52/P-53); CL-PHASE-TRANSITIONS 4–6 (no claim on order of transition, critical exponents or quantum criticality).

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 25 references with DOIs found via Crossref; all 25 matched. One notice was found: Ref. [44] carries a correction (doi:10.1073/pnas.2012778117).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [26] Song et al., Nat. Commun. 16, 5643 (2025) | Sole support for flat bands at EF, 10–15 meV gap, Kondo-insulating crossover; growth method; m* comparison | p1, p2, p3, p5, p6 | matches (doi:10.1038/s41467-025-60785-3) | none found | high |
| [29] Zhang et al., Nat. Commun. 17, 4013 (2026) | Main support for TF ~ 70 K incoherence–coherence crossover (ARPES) | p1, p2, p3, p6 | matches (doi:10.1038/s41467-026-70779-4) | none found | high |
| [28] Liu et al., Phys. Rev. Lett. 136, 256601 (2026) | Support for short-range AFM below TF (µSR) | p1, p2, p3, p7 | matches (doi:10.1103/f8b9-q54m) | none found | high |
| [56] Y.-f. Yang, Phys. Rev. Res. 2, 033105 (2020) | Theoretical/empirical basis of Eq. (5) scaling | p6 | matches | none found | high |
| [30] K. Behnia, J. Phys.: Condens. Matter 21, 113101 (2009) | Basis of Eq. (4) and Fig. 3(c) data | p1, p5, p6 | matches | none found | high |
| [31] Behnia & Aubin, Rep. Prog. Phys. 79, 046502 (2016) | Same as [30] | p1, p5, p6 | matches | none found | medium (overlaps [30]) |
| [27] Yang et al., Phys. Rev. B 113, 155128 (2026) | STS Kondo resonance and asymmetric Fano lineshape | p1, p2, p6 | matches (doi:10.1103/618x-hmhg) | none found | medium |
| [43] Shi et al., Nat. Commun. 13, 2773 (2022) | CsV6Sb6 carrier density for comparison | p3 | matches | none found | medium |
| [42] Yin et al., Chin. Phys. Lett. 38, 127401 (2021) | CsV6Sb6 density and mobility for comparison | p3 | matches | none found | medium |
| [55] Sun & Steglich, Phys. Rev. Lett. 110, 216408 (2013) | Weak field dependence in CeCu2Si2; Fig. 3(d) data | p5, p6 | matches | none found | medium |
| [54] Brüning et al., Phys. Rev. B 82, 125115 (2010) | Weak 9 T magnetothermopower in CeRu4Sn6 | p5 | matches | none found | medium |
| [33], [34], [35–37] Hamann; Nagaoka; modified Hamann | Basis of Eq. (1) | p3 | [33], [34], [37] match; [35], [36] not checked | none found | medium |
| [44], [45], [46], [47] | Basis of Eq. (2), Herring relation, phonon-drag example | p3–p4 | match | [44]: correction (doi:10.1073/pnas.2012778117); no claim depends on the corrected content as far as can be told | low |
| [62] Behnia, Jaccard, Flouquet (2004) | EF ~ kB TK in heavy fermions | p6 | matches | none found | low |

Background, low priority: [1]–[25], [32], [35], [36], [38]–[41], [48]–[53], [57]–[61], [63]–[68]. Of these, [24], [25], [32], [63], [67], [68] were checked and match; the rest have no DOI or arXiv identifier in the paper and were not checked. None found with a notice. (Ref. [4] spells "Lodon" for London: cosmetic.)

### Incomplete or placeholder citations

None found. Ref. [15] and [17] append arXiv numbers to journal references, harmless.

### Relevant work not cited

None named with confidence. (A non-magnetic or non-Kondo reference compound measured with the same set-up, such as CsV6Sb6, would be expected as a control, but that is a measurement, not a missing citation.)
