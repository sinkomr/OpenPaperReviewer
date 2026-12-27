# Phase 1: Checklist and reference triage

No concerns were given at intake (standard review), so there are no `user` items.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- CL-SUPERCONDUCTIVITY `references/checklists/physics/condensed-matter/superconductivity.md` (resistance drop, zero resistance, Tc, field response)
- T-TRANSPORT `physics/condensed-matter/transport.md` (four-terminal, direction-dependent resistance, I–V)
- T-FIELD-EFFECT-DEVICES `physics/condensed-matter/field-effect-devices.md` (dual-gate tuning of carrier density)
- T-VAN-DER-WAALS `physics/condensed-matter/van-der-waals-materials.md` (exfoliated monolayer, hBN/graphene encapsulation)
- T-STM-STS `physics/condensed-matter/stm-sts.md` (STM topography; also planar tunneling spectra)
- T-VIBRATIONAL-SPECTROSCOPY `physics/condensed-matter/vibrational-spectroscopy.md` (Raman modes, polarization)
- CL-PHASE-TRANSITIONS `physics/condensed-matter/phase-transitions.md` (TCDW, BKT transition)
- CL-EXOTIC-GROUND-STATES `physics/condensed-matter/exotic-ground-states.md` (CDW, broken rotational symmetry)
- T-FIRST-PRINCIPLES-EVIDENCE `physics/methods/first-principles-evidence.md` (DFT band structure)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `physics/methods/reproducibility-across-samples.md` (few devices)
- T-IMAGE-ANALYSIS `physics/methods/image-analysis.md` (FFT filtering of STM images, I5b/IG ratio)
- T-MODEL-FITTING `physics/methods/model-fitting.md` (V ∝ I^α fits)

Techniques without a card: planar (vertical) tunneling spectroscopy in a van der Waals junction (partly covered by T-STM-STS items on gap extraction); BKT analysis of I–V exponents; anisotropic resistance measured with radial (multi-terminal) contacts; mean-field superfluid-stiffness calculation. Ad hoc items are written for the BKT analysis and the radial-contact anisotropy measurement, which matter to headline claims.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis (FFT filtering, α fits, simulations, mean-field model) available or described well enough to redo? | C-AVAILABILITY 2 | Figs. 1, 3, 4; Supp. Notes |
| P-3 | Does each quantity have the same value wherever it appears (TCDW, Tc, 5b, gap)? | C-CONSISTENCY 1 | abstract, text, Figs. 1–3 |
| P-4 | Can derived numbers be recomputed (R90/R0 > 200, 5b ≈ 17.5 Å, 2Δ/kBTc)? | C-CONSISTENCY 2 | Fig. 2e, Fig. 1h, Fig. 3g |
| P-5 | Does each figure show what the text says (two-fold symmetry, α saturation, zero resistance)? | C-CONSISTENCY 3 | Figs. 2d–e, 3a, 3f |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2a vs 3f; 2d vs 2e |
| P-7 | Is there a comparison where the effect should be absent (bilayer, T > TCDW), shown absent? | C-CONTROLS 1 | Figs. 1c, 1e, S5, S6 |
| P-8 | Were steps taken against expectation shaping the data (choice of representative devices, angles)? | C-CONTROLS 2 | Figs. 2–3 |
| P-9 | Is each ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | quasi-1D SC interpretation |
| P-10 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | quasi-1D SC; tunable dimensionality |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | CDW (Raman, STM); anisotropy (transport only) |
| P-12 | Does each abstract conclusion match a result in the body, no more strongly stated? | C-EVIDENCE 3 | abstract |
| P-13 | Does any value lie beyond established limits or far beyond other reports? | C-EVIDENCE 4 | R90/R0, Tc, gap |
| P-14 | Is every processing step described (FFT masks, normalization, smoothing of dI/dV)? | C-PROCESSING 1 | Fig. 1g–l, 3g–i |
| P-15 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 1e–f raw topographies are shown |
| P-16 | Do features survive reasonable changes to processing? | C-PROCESSING 3 | inverse-FFT stripes, I5b/IG |
| P-17 | Is the number of independent samples stated and what counts as one? | C-STATISTICS 1 | Devices 1–3, S7, S9; M1, M2 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | R90/R0, TCDW, Tc, gap |
| P-19 | Are choices of representative data disclosed? | C-STATISTICS 3 | Figs. 2–3 |
| P-20 | Does the scatter fit the measurement (Fig. 1l error bars, Fig. 2e)? | C-STATISTICS 4 | Fig. 1l |
| P-21 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | TCDW, Tc, 5b, gap, ηs |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | I5b/IG, α |
| P-23 | Is instrument calibration described (STM scanner, Raman axis, thermometry)? | C-UNCERTAINTY 3 | Methods (absent) |
| P-24 | Does resistance reach zero within a stated resolution, with residual value given? | CL-SUPERCONDUCTIVITY 1 | Figs. 2a, 3f, S8, S9 |
| P-25 | Which criterion defines each Tc, and do transport and tunneling Tc agree? | CL-SUPERCONDUCTIVITY 4 | "onset Tc of 7 K"; Fig. 3g |
| P-26 | Does the transition respond to magnetic field and current as expected; criteria stated? | CL-SUPERCONDUCTIVITY 5 | Fig. 3b–c |
| P-27 | Is it shown that the monolayer, not contacts (graphite) or another phase, carries the superconductivity? | CL-SUPERCONDUCTIVITY 6 | Devices 1–3 |
| P-28 | Are current and voltage contacts stated for each data set, and contacts ohmic? | T-TRANSPORT 1 | Fig. 2a, 2d insets |
| P-29 | How is measured resistance related to resistivity in the radial geometry; are the assumptions met? | T-TRANSPORT 2 | R90/R0 |
| P-30 | Does current flow uniformly; is the result independent of which contact pairs are used? | T-TRANSPORT 5 | Fig. 2d–e |
| P-31 | What excitation current was used, and is the result independent of it? | T-TRANSPORT 6 | Figs. 2, 3e–f |
| P-32 | Are gate sweeps hysteresis-free / sweep conditions stated? | T-FIELD-EFFECT-DEVICES 3 | Fig. 2b–c, 3e |
| P-33 | Is gate leakage shown to be negligible? | T-FIELD-EFFECT-DEVICES 4 | Fig. 2b–c |
| P-34 | How is carrier density obtained (capacitance or Hall)? | T-FIELD-EFFECT-DEVICES 5 | Fig. 3e n axis |
| P-35 | How was layer number determined for each measured flake, with a second method? | T-VAN-DER-WAALS 1 | M1, M2, Devices 1–3 |
| P-36 | Are bubbles, wrinkles, folds located and the channel shown to be clean? | T-VAN-DER-WAALS 4 | Device images |
| P-37 | Is processing history and air exposure stated; is the property stable? | T-VAN-DER-WAALS 7 | fabrication (Methods absent) |
| P-38 | Is the dielectric environment stated per data set, and is comparison made for the same environment? | T-VAN-DER-WAALS 8 | graphene-capped STM vs hBN transport |
| P-39 | Does the paper state what STM signal was recorded and justify reading it as geometry/LDOS? | T-STM-STS 1 | Fig. 1d–f |
| P-40 | Are images shown not to depend on the particular tip? | T-STM-STS 2 | Fig. 1e–f |
| P-41 | Is the measured surface (graphene cap) shown to represent the MoTe2 layer? | T-STM-STS 3 | Fig. 1d, S3 |
| P-42 | Are setpoint conditions given and features stable against them? | T-STM-STS 4 | Fig. 1e–f ("in Methods") |
| P-43 | Are temperature and modulation amplitude given, and spectral features resolved? | T-STM-STS 5 | Fig. 3g–i |
| P-44 | How were gap values extracted, with uncertainty? | T-STM-STS 7 | 1.6 meV gap |
| P-45 | Are scanner calibration and processing (filtering, drift correction) stated, features visible before processing? | T-STM-STS 8 | Fig. 1e–j |
| P-46 | Are laser wavelength, power, spot and heating checks given? | T-VIBRATIONAL-SPECTROSCOPY 1 | Fig. 1a–c |
| P-47 | Is the Raman axis calibrated and resolution stated? | T-VIBRATIONAL-SPECTROSCOPY 2 | Fig. 1a–c |
| P-48 | Are the PA and PZ modes assigned by comparison with references and alternatives (defect, substrate, second-order) excluded? | T-VIBRATIONAL-SPECTROSCOPY 4 | Fig. 1c, S1, S2 |
| P-49 | Are polarization geometry and angular dependence shown for the axis assignment? | T-VIBRATIONAL-SPECTROSCOPY 5 | Fig. 1b |
| P-50 | Is a single cause for the mode changes (CDW) separated from others (heating, strain)? | T-VIBRATIONAL-SPECTROSCOPY 6 | PA softening |
| P-51 | Is an order parameter measured that becomes non-zero at TCDW? | CL-PHASE-TRANSITIONS 1 | Fig. 1l, S2 |
| P-52 | Is the CDW onset a transition and not a crossover? | CL-PHASE-TRANSITIONS 2 | Fig. 1l (4 points) |
| P-53 | Is the ordered fraction consistent with the whole sample? | CL-PHASE-TRANSITIONS 3 | STM single field of view |
| P-54 | Is the width of the superconducting transition intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Fig. 3f |
| P-55 | Is the CDW static and long-range rather than short-range correlations? | CL-EXOTIC-GROUND-STATES 1 | Fig. 1h–j |
| P-56 | Does the order come from the main phase and most of the sample? | CL-EXOTIC-GROUND-STATES 2 | STM vs transport samples |
| P-57 | Is structural disorder quantified and tested as a cause of the features? | CL-EXOTIC-GROUND-STATES 4 | Te vacancies (Supp. Note 4) |
| P-58 | Is the density wave distinguished from QPI, defects, moiré, structural distortion? | CL-EXOTIC-GROUND-STATES 7 | Fig. 1h (graphene cap moiré) |
| P-59 | Is the anisotropy shown to arise spontaneously and not from strain, substrate, crystal structure or measurement geometry? | CL-EXOTIC-GROUND-STATES 8 | Fig. 2 |
| P-60 | Is the DFT functional named and justified? | T-FIRST-PRINCIPLES-EVIDENCE 1 | Fig. 4a |
| P-61 | Are convergence parameters given? | T-FIRST-PRINCIPLES-EVIDENCE 2 | Fig. 4a |
| P-62 | Does the structural model match the sample (pristine, graphene/hBN environment)? | T-FIRST-PRINCIPLES-EVIDENCE 3 | Fig. 4a |
| P-63 | Is spin-orbit coupling included? | T-FIRST-PRINCIPLES-EVIDENCE 5 | Fig. 4a |
| P-64 | Does the calculation make a prediction that could have disagreed? | T-FIRST-PRINCIPLES-EVIDENCE 7 | Fig. 4b–d; Discussion |
| P-65 | How many devices were made and measured; how many showed the effect; typical or best? | T-REPRODUCIBILITY 1 | Devices 1, 2, S7 |
| P-66 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | Devices |
| P-67 | Were characterization data (CDW) taken on the samples that show the transport effect? | T-REPRODUCIBILITY 3 | M1/M2 vs Devices 1–3 |
| P-68 | Is ageing/degradation addressed? | T-REPRODUCIBILITY 5 | air-sensitive 1T′-MoTe2 |
| P-69 | Are scan drift, line offsets and levelling shown not to distort the periodicity? | T-IMAGE-ANALYSIS 4 | Fig. 1e–h |
| P-70 | Is it shown that Fourier masking does not create the stripe features? | T-IMAGE-ANALYSIS 5 | Fig. 1i–j |
| P-71 | How were fields of view chosen and how many analysed? | T-IMAGE-ANALYSIS 7 | Fig. 1e–f, 1l |
| P-72 | Is the V ∝ I^α model and fitting range justified? | T-MODEL-FITTING 1 | Fig. 3a, 3d |
| P-73 | Are residuals/fit quality shown? | T-MODEL-FITTING 4 | Fig. 3a, 3d |
| P-74 | How were uncertainties of α obtained? | T-MODEL-FITTING 7 | Fig. 3a–d insets |
| P-75 | Is the BKT transition identified by more than α = 3 (Halperin–Nelson R(T) fit, consistency of TBKT from I–V and R(T), finite-size and inhomogeneity tails considered)? Benchmark: Benfatto, Castellani & Giamarchi, PRB 80, 214506 (2009) [C-010]; Cai & Zhou, PRB 114, 034505 (2026) [C-007]. | ad hoc | Fig. 3a, 3d, 3f |
| P-76 | Is direction-dependent resistance checked in more than one contact configuration (e.g. van der Pauw and Hall bar), at currents well below the critical current, with the contact assignment for each angle stated? Benchmark: Hua et al., Nat. Phys. 20, 957 (2024), Methods [C-006]. | ad hoc | Fig. 2a, 2d–e, S7, S9 |
| P-77 | Is quasi-1D superconductivity distinguished from inhomogeneous or granular 2D superconductivity with anisotropic Josephson coupling (which also gives an insulating-like rise in one direction)? Benchmark: Liu et al., Science 371, 716 (2021) interprets a similar rise as weakly coupled superconducting regions [C-005]. | ad hoc | Fig. 2a, 3a–c |

### Card items dropped

- CL-SUPERCONDUCTIVITY 2 (shielding fraction) and 3 (bulk thermodynamic signature): magnetization and heat capacity are not feasible on a single exfoliated monolayer; the paper makes no bulk-volume claim. Their absence is noted under P-24 only.
- T-TRANSPORT 3, 4 (Hall analysis): no Hall-derived quantity is claimed.
- T-FIELD-EFFECT-DEVICES 1, 2, 6, 7, 8: no mobility/threshold extraction, no electrolyte gating, no figure-of-merit comparison.
- T-VAN-DER-WAALS 2, 3, 5, 6: no twisted stack; strain/doping separation and Schottky barrier not claimed.
- T-STM-STS 6: tip-induced band bending is not relevant to a metallic sample topography.
- T-VIBRATIONAL-SPECTROSCOPY 3, 7, 8: no quantitative band fitting claim beyond S2 (missing), no intensity-ratio metric, no IR.
- CL-PHASE-TRANSITIONS 4, 5, 6: order of transition, exponents and quantum criticality are not claimed.
- CL-EXOTIC-GROUND-STATES 3, 5, 6: not a spin liquid, ferroelectric or dielectric claim.
- T-FIRST-PRINCIPLES-EVIDENCE 4, 6: correlation treatment and band-gap comparison not used for a claim.
- T-REPRODUCIBILITY 4, 6, 7: no interlaboratory comparison; preparation details are covered by P-37.
- T-IMAGE-ANALYSIS 1, 2, 3, 6, 8; T-MODEL-FITTING 2, 3, 5, 6, 8: not relevant to the claims.

## Part B: Reference triage

Record checks: 47 of 50 references have a DOI found through Crossref; `scripts/verify_citations.py` was run on all 47 and reported `matches` for every one (first author, year and title), with no correction or retraction notice reported. References [5] (Zh. Eksp. Teor. Fiz. 1974), [8] (Sov. Phys. JETP 1971) and [11] (Springer book, 2008) have no DOI/arXiv identifier and are `not checked`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Rhodes et al., Nano Lett. 21, 2505 (2021) | comparison: prior monolayer superconductivity; one of two supports for "dichotomy explains prior reports" | pp. 2, 3 | matches | none found | high |
| [32] Tang et al., Nano Lett. 23, 7516 (2023) | comparison: prior metal–insulator transition then SC; support for "dichotomy explains" | pp. 2, 3 | matches | none found | high |
| [33] Wei et al., PRB 112, L060503 (2025) | prior STM stripe CDW/PDW in epitaxial monolayer; novelty context | pp. 2, 6 | matches | none found | high |
| [34] Cheng et al., PRL 135, 166201 (2025) | theoretical basis: "Guided by previous studies… [34]" pairing model | pp. 2, 5, 6 | matches | none found | high |
| [21] Liu et al., Science 371, 716 (2021) | comparison/benchmark for anisotropy claim | pp. 1, 6 | matches | none found | high |
| [22] Hua et al., Nat. Phys. 20, 957 (2024) | comparison/benchmark for anisotropy claim | pp. 1, 6 | matches | none found | high |
| [48] Chu et al., Science 329, 824 (2010) | comparison/benchmark for anisotropy claim | p. 6 | matches | none found | high |
| [44] Cai & Zhou, PRB 114, 034505 (2026) | theoretical basis: single BKT transition in anisotropic phase-only model | p. 5–6 | matches (title contains math markup; compared by hand: agrees) | none found | high |
| [45] Nakhmedov & Oppermann, PRB 81, 134511 (2010) | theoretical basis for disorder explanation of discrepancy | p. 6 | matches | none found | medium |
| [42] Beasley, Mooij & Orlando, PRL 42, 1165 (1979); [43] Resnick et al., PRL 47, 1542 (1981) | basis of method: α = 3 BKT criterion | p. 4 | matches | none found | medium |
| [40] Keum et al., Nat. Phys. 11, 482 (2015) | source of a number (b lattice constant, 5b ≈ 17.5 Å) | p. 3 | matches | none found | medium |
| [41] Beams et al., ACS Nano 10, 9626 (2016) | basis of method: Raman axis assignment | p. 3 | matches | none found | medium |
| [35]–[37] | nine Raman modes of 1T′ lattice | p. 2 | matches | none found | medium |
| [38], [39] | Raman amplitude mode / zone-folded mode identification | p. 2 | matches | none found | medium |

Background, low priority (records checked, all `matches`, no notices): [1]–[4], [6], [7], [9], [10], [12]–[20], [23]–[30], [46], [47], [49], [50]. Not checked (no identifier): [5], [8], [11].

### Incomplete or placeholder citations

- "Methods" is referred to in the Fig. 1 caption ("Scanning parameters for d–f are given in Methods") but no Methods section is in the PDF.
- Figs. S1–S10 and Supplementary Notes 1–5 are cited but not supplied (no ancillary files on arXiv).
- No placeholder reference markers were found; every bracketed number has an entry.

### Relevant work not cited

None identified with confidence. (The comparison claim on p. 6 is assessed against the works it does cite.)
