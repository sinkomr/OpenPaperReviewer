# Phase 1: Checklist and reference triage

Done in the main agent; no sub-agent was used (this session had no tool for spawning sub-agents).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "applies when" line matches:

- T-SUPERCONDUCTING-QUBITS, `references/checklists/physics/quantum-information/superconducting-qubits.md` (T1, Ramsey T2*, spectroscopy of transmons, attribution of T1(T) to quasiparticles).
- T-CIRCUIT-QED, `references/checklists/physics/quantum-information/circuit-qed.md` (loaded Q, frequency shifts, photon number, dispersive shift).
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md` (temperature dependence 50 mK to 2 K in a dilution refrigerator).
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md` (Bose-Einstein fits with R², T1 and T2* model fits).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (all temperature-dependent claims rest on one qubit and one Al reference).
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md` (gap prediction rests on nominal film thicknesses and interface quality).

Techniques with no card: Usadel-equation modelling of the proximity effect; open-system (Lindblad) simulation of a driven transmon-resonator system in QuTiP. Ad hoc items are written for the first, because a headline claim rests on it. The QuTiP simulation is covered by T-MODEL-FITTING and C-PROCESSING items.

Cards considered and not selected: T-MONTE-CARLO-INFERENCE (the simulation is a deterministic steady-state solution, not Monte Carlo inference), CL-SUPERCONDUCTIVITY (no claim that a material superconducts), T-TRANSPORT (no transport data).

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Figs. 3-7; no statement |
| P-2 | Is analysis code available or the analysis described well enough to rewrite? | C-AVAILABILITY 2 | Usadel solver, QuTiP model, circle fits |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | T1/T2* ranges, temperature ranges (400 vs 450 mK), fr values |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | anharmonicity, punchout shift vs g, ζ, Bose factors |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 5 at 2 K, Fig. 6 range, dual axes |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 5 vs Fig. 3a at 50 mK; Fig. 7 panels |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | decoupled resonance (Fig. 6a); Al reference (Fig. 7) |
| P-8 | Were steps taken to stop expectations shaping data? | C-CONTROLS 2 | choice of displayed temperatures and fits |
| P-9 | Is each ordinary alternative tested, not only argued against? | C-CONTROLS 3 | 2 K power dependence; T1(T) mechanism; dressed-shift mechanism; Al comparison |
| P-10 | Tier-3 claims: evidence strong enough? | C-EVIDENCE 1 | no tier-3 claims registered; checked anyway for "far exceeding" claims |
| P-11 | More than one independent measurement for each headline claim? | C-EVIDENCE 2 | 2 K signature (punchout only) |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, Sec. 1 end, Sec. 4 "central novelty", Sec. 7 |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | T2* vs 2T1; gap values |
| P-14 | Every processing step described? | C-PROCESSING 1 | circle fits, baseline subtraction, Eq. (7) fits, simulation to S21 |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 3, 5, 7 raw maps shown; Fig. 6 derived only |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | choice of −60 / 0 dBm powers; ffit free vs fixed |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | one Nb qubit for T-dependence; one Al device |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | ffit, R² values |
| P-19 | Analysis choices fixed or disclosed? | C-STATISTICS 3 | which runs shown as representative (Fig. 3c,d) |
| P-20 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 4 error bars; Fig. 6 smoothness |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | fr, fq, α, ffit, gap |
| P-22 | Uncertainties carried through to derived quantities? | C-UNCERTAINTY 2 | Δf/f0, Δ(1/QL), Usadel inputs |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | thermometer, line attenuation, photon number |
| P-24 | How was T1 measured and compared with the Purcell limit? | T-SUPERCONDUCTING-QUBITS 1 | Fig. 3c, Table 2 |
| P-25 | Which dephasing time, Ramsey detuning, decay envelope, Tφ extraction? | T-SUPERCONDUCTING-QUBITS 2 | Fig. 3d, Fig. 4b, Fig. S3 |
| P-26 | Residual excited-state population and thermal photons measured and allowed for? | T-SUPERCONDUCTING-QUBITS 4 | 50 mK baseline of Fig. 6; Fig. 4 |
| P-27 | Spectroscopy drive/readout powers stated; splittings assigned? | T-SUPERCONDUCTING-QUBITS 5 | Fig. 3b |
| P-28 | Is each quoted T1/T2 a single, best or statistic value over a stated period? | T-SUPERCONDUCTING-QUBITS 7 | Table 2 "five measurement runs"; Fig. 4 |
| P-29 | Attribution of a coherence change to a mechanism: designed and environmental limits excluded first? | T-SUPERCONDUCTING-QUBITS 8 | T1(T) attributed to quasiparticles |
| P-30 | Which Q is reported; measurement geometry; Qc vs Qi? | T-CIRCUIT-QED 1 | loaded QL, notch feedline; Table 3 Qi |
| P-31 | Line-shape model, background and stray paths? | T-CIRCUIT-QED 2 | circle fit [44] |
| P-32 | Photon number in resonator: how obtained, uncertainty, linear range? | T-CIRCUIT-QED 3 | "4-8 photons"; simulation 0.01 photons |
| P-33 | Sample temperature, anchoring, shielding, evidence sample is at quoted T? | T-CIRCUIT-QED 4 | Sec. 5, S1 |
| P-34 | Loss or shift assigned to one mechanism with others bounded? | T-CIRCUIT-QED 5 | decoupled TLS/QP turnover; Al bondwires; dressed shift via ζ |
| P-35 | Dispersive shift: how measured, which model links it to g, regime valid? | T-CIRCUIT-QED 7 | punchout shift 1.8 MHz; Eq. (8) two-level formula applied to transmon |
| P-36 | Thermometer, calibration and range covering claims? | T-CRYOGENICS-THERMOMETRY 1 | 50 mK-2 K |
| P-37 | Sensor vs sample temperature? | T-CRYOGENICS-THERMOMETRY 2 | MXC plate vs chip |
| P-38 | RF heating and wiring thermalization? | T-CRYOGENICS-THERMOMETRY 5 | S1, 0 dBm decoupled tone |
| P-39 | Settling time after each change, and how chosen? | T-CRYOGENICS-THERMOMETRY 7 | "further 15 minutes" |
| P-40 | Model form justified, free parameters matched to data? | T-MODEL-FITTING 1 | Eq. (7); Fig. 4 models |
| P-41 | Parameter correlations; is each claimed parameter determined on its own? | T-MODEL-FITTING 2 | A and ffit in Eq. (7) |
| P-42 | Weighting and error model? | T-MODEL-FITTING 3 | least squares, unweighted |
| P-43 | Residuals shown; goodness judged by more than R²? | T-MODEL-FITTING 4 | R² only |
| P-44 | Model comparison criterion? | T-MODEL-FITTING 5 | ffit free vs fr; two T1 models; two T2* models |
| P-45 | Fixed parameters stated and varied? | T-MODEL-FITTING 6 | ffit fixed at fr; Fig. 4 parameters |
| P-46 | How fitted uncertainties were obtained? | T-MODEL-FITTING 7 | none given |
| P-47 | How many devices made, measured, show the effect; best or typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | three qubits, one studied vs T |
| P-48 | Independent preparations or one chip? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | common feedline: one chip |
| P-49 | Spread related to measured sample properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | Table 2 spread |
| P-50 | Ageing, history, change between cooldowns? | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | five measurement runs |
| P-51 | Film thickness determined on these films? | T-THIN-FILM-GROWTH 2 | "nominal deposition values" |
| P-52 | Interface abruptness and interdiffusion measured where a claim rests on thin layers? | T-THIN-FILM-GROWTH 6 | 5 and 10 nm Al, Nb/Al interface assumed clean |
| P-53 | Is the interface parameter (RB or γB) used in the Usadel calculation stated, and is the sensitivity of the predicted gap to it shown? | ad hoc; benchmark Brammertz et al. 2001 [28] (C-007) and Zhao et al. 2018 [25] (C-006), which treat γB as a key input | Sec. 3, Eq. (6) |
| P-54 | Is the predicted proximity gap tested against a measurement on the actual stack (junction I-V gap voltage, bilayer Tc)? | ad hoc; benchmark Anferov et al. 2024 PR Applied [22] (C-002), which measured 2Δ from junction I-V; Zhao et al. 2018 SUST [26] (C-008), calculation compared with measured Tc | Sec. 3; Q-10 |
| P-55 | Are the material inputs (ξ, σ, Tc) appropriate to the films actually deposited (thickness-limited mean free path in 5-10 nm Al), and is their effect on the gap bounded? | ad hoc; benchmark Brammertz et al. 2001 [28] (C-007), which derives ξ from film grain size | Table 1 |

Items dropped as not applicable: T-SUPERCONDUCTING-QUBITS 3 (no readout-fidelity claim) and 6 (no TLS-spectroscopy or tunable-frequency loss claim); T-CIRCUIT-QED 6 (no loss tangent derived) and 8 (no strong-coupling claim); T-CRYOGENICS-THERMOMETRY 3 (electron temperature of transport devices; the qubit analogue is P-26), 4 (thermometer self-heating: no detail at all, folded into P-36) and 6 (no magnetic field); T-MODEL-FITTING 8 (no resolution-limited widths); T-REPRODUCIBILITY-ACROSS-SAMPLES 4 (folded into P-51/P-52), 6 and 7; T-THIN-FILM-GROWTH 1, 3, 4, 5, 7, 8 (no epitaxy, strain, stoichiometry or ALD claims).

No user concerns (standard review).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 57 references that carry a DOI or arXiv identifier (output kept in the scratch work folder). 53 matched. The four mismatches are listed below; three of them are artefacts of truncated reference text in the input (year not in the first 300 characters) and were confirmed by hand against Crossref to match.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Anferov et al., PRX Quantum 5, 030347 (2024) | basis of the T1 and T2* temperature models (Appendix H, Eq. 1); prior benchmark (11-24 GHz, >200 mK) | Sec. 1; Sec. 4 Fig. 4 | matches | none | high |
| [22] Anferov et al., PR Applied 21, 024047 (2024) | basis of the fabrication process; prior benchmark (62 µs; reduced QP sensitivity above 160 mK) | Sec. 1; Sec. 2; Sec. 3 | matches | none | high |
| [23] Anferov et al., PRX Quantum 6, 020336 (2025) | comparison benchmark (72 GHz at 0.87 K, 4He only) for the novelty claim | Sec. 1 | matches | none | high |
| [46] Boissonneault et al., PRA 79, 013819 (2009) | theoretical basis of Eq. (8)-(9), the analytic explanation of the Bose-Einstein dependence | Sec. 5 | matches | none | high |
| [25] Zhao et al., SUST 31, 015007 (2018) | Usadel framework; Al Tc and σ (Table 1) | Sec. 3, Table 1 | not checked by script (no identifier in the list); found as arXiv:1708.03234 and checked by hand: matches | none found | high |
| [28] Brammertz et al., JAP 90, 355 (2001) | ξ0 and ξ values (Table 1); common-gap statement | Sec. 3 | matches | none | high |
| [31] Zhao et al., SUST 36, 105010 (2023) | Nb Tc and σ (Table 1) | Table 1 | matches | none | medium |
| [32] Kushnir et al., JAP 106, 113917 (2009) | Nb ξ = 6.7 nm (Table 1) | Table 1 | matches | none | medium |
| [26] Zhao et al., SUST 31, 105004 (2018) | common gap and Tc in multilayers | Sec. 3 | matches | none | medium |
| [38] Connolly et al., PRL 132, 217001 (2024) | Eqs. (1)-(2) used for the quasiparticle T1 fit | Sec. 4 | matches | none | medium |
| [39] Sears et al., PRB 86, 180504 (2012) | Bose-Einstein dephasing model for T2* | Sec. 4 | matches | none | medium |
| [40] Clerk and Utami, PRA 75, 042302 (2007) | origin of readout-dephasing model | Sec. 4 | matches | none | low |
| [44] Probst et al., RSI 86, 024706 (2015) | basis of the circle-fit method | Sec. 5, S3 | matches | none | medium |
| [45] Crowley et al., PRX 13, 041005 (2023) | TLS + QP frequency-shift model for the decoupled turnover | Sec. 5 | matches (script "year" mismatch is a truncation artefact; Crossref: 2023) | none | medium |
| [51] Blais et al., RMP 93, 025005 (2021) | Hamiltonian Eq. (11) and rotating-frame method | Sec. 5 | matches | none | medium |
| [12] Wheatley et al., Physics 4, 1 (1968) | T² scaling of dilution-refrigerator cooling power | Sec. 1 | matches | none | medium |
| [13] cited as "Waele, A.T.A.M.: Theoretical models for the cooling power and base temperature of dilution refrigerators. JLTP 164, 179-204 (2011)", doi:10.1007/s10909-009-0060-3 | T² scaling (second source) | Sec. 1 | **mismatch**: the DOI and title belong to Wikus and Niinikoski, JLTP 158, 901-921 (2010, online 2009); author, volume, pages and year as cited do not match that record | none | medium |
| [61] Burnett et al., npj QI 5, 54 (2019) | formula 1/T2* = 1/(2T1) + 1/Tφ | S4 | matches | **publisher correction** doi:10.1038/s41534-019-0178-3 (2019); the formula used is textbook and no claim leans on what the correction changes | low |

### Background references, low priority

[1]-[4], [6]-[11], [14]-[21], [24], [27], [29], [30], [33]-[37], [41]-[43], [47]-[50], [52]-[60], [62]: records match where an identifier exists. [21] and [55]: the script's "year" mismatch is a truncation artefact; Crossref gives 2026 and 2022 as cited. Not checked (no identifier): [11] (no DOI given), [30], [48] (book), [60] (software repository).

### Incomplete or placeholder citations

None. Every bracketed citation has an entry. Ref. [9] carries a redundant second URL; [25] gives no DOI.

### Relevant work not cited

None identified that a reader would clearly expect beyond what is cited.

### Reading list for Phase 4 (fixed in Phase 2)

[5], [22], [23], [46], [25], [28].
