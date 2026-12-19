# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run). No user concerns were given (standard review).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- CL-PHASE-TRANSITIONS `references/checklists/physics/condensed-matter/phase-transitions.md` (transition at T0, "third-order type", quantum-critical power law)
- CL-EXOTIC-GROUND-STATES `references/checklists/physics/condensed-matter/exotic-ground-states.md` (weak AFM order claimed)
- T-CRYSTAL-GROWTH `references/checklists/physics/condensed-matter/crystal-growth.md` (arc-melted polycrystal, melt-grown crystals, phase purity)
- T-TRANSPORT `references/checklists/physics/condensed-matter/transport.md` (R(T,H), magnetoresistance)
- T-SPECIFIC-HEAT `references/checklists/physics/condensed-matter/specific-heat.md` (γ, entropy, nuclear/phonon subtraction)
- T-MAGNETOMETRY `references/checklists/physics/condensed-matter/magnetometry.md` (χ(T), CW fit, M(H))
- T-XRD `references/checklists/physics/condensed-matter/xrd.md` (Rietveld, phase purity)
- T-CRYOGENICS-THERMOMETRY `references/checklists/physics/methods/cryogenics-thermometry.md` (dilution-refrigerator data to 20 mK, 18 T)
- T-MODEL-FITTING `references/checklists/physics/methods/model-fitting.md` (fits to Costi and Schlottmann single-ion curves)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md` (single specimens, comparison with UBe13)

Techniques with no card: low-temperature AC susceptibility in a home-made susceptometer (the low-noise-electronics card was not opened: no claim rests on lock-in phase or noise floor); weak localization is invoked only as a speculation, so the quantum-transport card (mesoscopic devices) was not applied. Ad hoc items are added below for the AC-susceptibility order assignment, the Kadowaki-Woods comparison and Kondo disorder.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (digitization of theory curves, fit ranges, scaling procedure) described well enough to repeat? | C-AVAILABILITY 2 | II.d, II.e, Figs. 3-4 |
| P-3 | Does each reported quantity (γ, A, R0, H*γ, H*r, r0,∞, T0, exponents) carry an uncertainty? | C-UNCERTAINTY 1 | II.a-e |
| P-4 | Are uncertainties carried into derived Kondo scales and g-factors? | C-UNCERTAINTY 2 | II.d |
| P-5 | Is calibration of thermometry and field described? | C-UNCERTAINTY 3 | Supp. a |
| P-6 | Is there a control comparison where the claimed effect should be absent (non-magnetic analogue, other samples)? | C-CONTROLS 1 | Supp. d (La2Rh3Ga5); transport |
| P-7 | Were steps taken to stop expectation shaping the analysis (choices fixed in advance)? | C-CONTROLS 2 | II.e fits |
| P-8 | For each headline interpretation, is every ordinary alternative tested by measurement? | C-CONTROLS 3 | II.e, III |
| P-9 | Is every processing step described (nuclear and phonon subtraction, R0 extraction, isotherm construction)? | C-PROCESSING 1 | Supp. d, e; II.c, II.e |
| P-10 | Are unprocessed data shown alongside processed? | C-PROCESSING 2 | Figs. 1c, S3 |
| P-11 | Do features survive changes in processing choices (fit windows, r0,∞, reference isotherm)? | C-PROCESSING 3 | II.e, Fig. 4 |
| P-12 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | II.e, III |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | T0; field-induced FL; extra scattering |
| P-14 | Does each conclusion in abstract and summary match a body result, no more strongly stated? | C-EVIDENCE 3 | Abstract, III |
| P-15 | Does any value lie beyond an established limit without comment? | C-EVIDENCE 4 | µeff, msat, C/T |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | T0, suppression field, FL onset field |
| P-17 | Can derived numbers be recomputed from the reported inputs? | C-CONSISTENCY 2 | µeff, T_K values, g, msat |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2c, 3b, 3c |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1a inset vs Fig. S2 inset; Fig. 2b vs S5 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | all measurements |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | II.d, II.e |
| P-22 | Are analysis choices (reference isotherm, matching point, fit windows) disclosed? | C-STATISTICS 3 | II.e, Fig. 4 |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2c, 3 |
| P-24 | Is the order parameter named and measured by a probe that couples to it? | CL-PHASE-TRANSITIONS 1 | II.b |
| P-25 | Is the feature a sharp transition rather than a crossover? | CL-PHASE-TRANSITIONS 2 | II.b |
| P-26 | Is the transition seen in a bulk thermodynamic quantity, with an anomaly size consistent with the whole sample? | CL-PHASE-TRANSITIONS 3 | II.b, Fig. 1c |
| P-27 | What evidence fixes the order of the transition ("third-order type")? | CL-PHASE-TRANSITIONS 4 | II.b |
| P-28 | For quantum-critical behaviour, over what range does the power law hold and are alternatives considered? | CL-PHASE-TRANSITIONS 6 | II.a (C/T ∝ T^−0.9) |
| P-29 | Is the transition width intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | II.b |
| P-30 | Is the claimed order static, long-range and bulk? | CL-EXOTIC-GROUND-STATES 1 | II.b |
| P-31 | Does the order signal come from the main phase, not a secondary phase? | CL-EXOTIC-GROUND-STATES 2 | II.b; Supp. a (2-3% phase) |
| P-32 | Is structural disorder (site mixing, vacancies) quantified and tested as the cause of the anomalous features? | CL-EXOTIC-GROUND-STATES 4 | Table S1; II.e |
| P-33 | Is the growth route reported in full? | T-CRYSTAL-GROWTH 1 | Supp. a |
| P-34 | Are melting behaviour and competing phases addressed? | T-CRYSTAL-GROWTH 3 | Supp. a (DTA) |
| P-35 | Could residues or secondary phases produce part of the claimed property? | T-CRYSTAL-GROWTH 4 | Supp. a; II.b |
| P-36 | Was composition measured, not only assumed? | T-CRYSTAL-GROWTH 5 | Supp. a (EDX) |
| P-37 | Is homogeneity within and between crystals shown? | T-CRYSTAL-GROWTH 6 | Supp. a |
| P-38 | Where a claim needs a single crystal, is the specimen shown to be a single grain? | T-CRYSTAL-GROWTH 7 | χ(T) H || c; transport |
| P-39 | Is it stated which specimen was used for each data set? | T-CRYSTAL-GROWTH 8 | all |
| P-40 | Are contact configuration and ohmic behaviour stated? | T-TRANSPORT 1 | Supp. a |
| P-41 | How was resistance converted to resistivity? | T-TRANSPORT 2 | II.a, Fig. 1b |
| P-42 | Is current flow uniform; does the result depend on contact pairs? | T-TRANSPORT 5 | irregular sample |
| P-43 | Are excitation and heating shown not to affect the result? | T-TRANSPORT 6 | 30 µA at 20 mK |
| P-44 | Is the sample mass and its share of the measured heat capacity given? | T-SPECIFIC-HEAT 1 | Supp. a, d |
| P-45 | Was addenda measured and subtracted under the same conditions and fields? | T-SPECIFIC-HEAT 2 | Supp. a |
| P-46 | Is thermal contact / internal equilibrium reported? | T-SPECIFIC-HEAT 3 | Supp. a |
| P-47 | How were lattice, Schottky and nuclear backgrounds subtracted, over what range, and how much do results change? | T-SPECIFIC-HEAT 7 | Supp. d; II.c |
| P-48 | Is the anomaly size at T0 and the entropy balance reported? | T-SPECIFIC-HEAT 8 | II.a-b |
| P-49 | Are sample orientation and moment determination stated? | T-MAGNETOMETRY 1 | Fig. 1a, S2 |
| P-50 | How was the moment normalized (mass, per Ce)? | T-MAGNETOMETRY 5 | Fig. 1a |
| P-51 | Are CW-fit ranges, terms and field stated? | T-MAGNETOMETRY 7 | II.a, Supp. c |
| P-52 | Is every XRD peak assigned to the claimed phase? | T-XRD 1 | Fig. S1 |
| P-53 | How much secondary phase could escape detection? | T-XRD 2 | Fig. S1 |
| P-54 | Is the refinement shown with quality measures and a plausible model? | T-XRD 6 | Table S1 |
| P-55 | Which thermometer and calibration underlie the sub-kelvin temperatures? | T-CRYOGENICS-THERMOMETRY 1 | Supp. a |
| P-56 | Is the sample at the thermometer's temperature (thermalization of the resistivity sample at 20 mK)? | T-CRYOGENICS-THERMOMETRY 2 | Fig. 2b |
| P-57 | Are thermometers corrected for magnetoresistance in fields up to 18 T? | T-CRYOGENICS-THERMOMETRY 6 | Figs. 2b, S5 |
| P-58 | Is the model form stated and the number of free parameters matched to the data? | T-MODEL-FITTING 1 | Figs. 3a, 3b, 4 |
| P-59 | Are correlated parameters (r0,∞ vs H*r; γ vs α) reported? | T-MODEL-FITTING 2 | II.e; Supp. d |
| P-60 | Are residuals shown across the fitting range? | T-MODEL-FITTING 4 | Figs. 3, 4 |
| P-61 | When a claim rests on one model failing, which criterion was used and were alternatives fitted? | T-MODEL-FITTING 5 | II.e |
| P-62 | Which parameters were fixed (field-independent static part) and how do results change? | T-MODEL-FITTING 6 | II.e |
| P-63 | How were fitted-parameter uncertainties obtained? | T-MODEL-FITTING 7 | CW fit; all others |
| P-64 | How many samples were measured, and is the result typical? | T-REPRODUCIBILITY 1 | all |
| P-65 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | all |
| P-66 | Were characterization data taken on the samples showing the effect? | T-REPRODUCIBILITY 3 | Supp. a, b |
| P-67 | When comparing with UBe13, are measurement conditions and the spread between studies considered? | T-REPRODUCIBILITY 6 | I, II.c, III |
| P-68 | Is the AC-susceptibility cusp tested for frequency dependence to distinguish long-range AFM from spin freezing? Benchmark: Mydosh 2015 [C-009] (abstract only; unverified judgement). | ad hoc | II.b, Fig. 2a |
| P-69 | Is A ∝ γ² tested as a Kadowaki-Woods ratio in absolute units (µΩ cm mol² K² J⁻²)? Benchmark: Jacko, Fjærestad, Powell 2009 [C-008]. | ad hoc | Fig. 2c |
| P-70 | Is a distribution of Kondo temperatures (Kondo disorder), which makes Kondo-lattice transport incoherent and single-impurity-like, considered as the origin of the large, field-dependent residual resistivity? Benchmark: Miranda, Dobrosavljević, Kotliar 1997 [C-007]. | ad hoc | II.e, III |

Dropped as not applicable: CL-PHASE-TRANSITIONS 5 (no critical exponents of the ordering itself); CL-EXOTIC-GROUND-STATES 3, 5-8 (no spin liquid, ferroelectric, density wave or nematic claim); T-CRYSTAL-GROWTH 2 (no solid-state reaction); T-TRANSPORT 3-4 (no Hall data); T-SPECIFIC-HEAT 4-6 (no first-order transition, no ac calorimetry or DSC); T-MAGNETOMETRY 2-4, 6 (bulk sample, large signal, no screening claim); T-XRD 3-5, 7-8 (no intensity, size, phase-fraction or film claims); T-CRYOGENICS-THERMOMETRY 3-5, 7 (no device electron temperature; folded into P-56); T-MODEL-FITTING 3, 8; T-REPRODUCIBILITY 4, 5, 7.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on all 35 numbered references plus the supplementary reference [S1], using DOIs found through Crossref (36 records, all `matches`; no correction, expression of concern or retraction reported). Titles flagged "not found" by the script were MathML-encoded and were compared by hand; they agree.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Costi, PRL 85, 1504 (2000) | Theoretical basis of the γ(H) fit (Fig. 3a), the R0(H) fit (Fig. 3b) and the T_K definitions; source of digitized curves | II.d, II.e, Fig. 3 | matches | none | high |
| [33] Schlottmann, Z. Phys. B 51, 223 (1983) | Theoretical curve for MR isotherm comparison (Fig. 4), basis of H*scaling = 6.9 T | II.e, Fig. 4 | matches | none | high |
| [32] Rajan, Lowenstein, Andrei, PRL 49, 497 (1982) | Source of γ = π/(3T_K) and T_K definition (T_K,γ(0) = 3.96 K) | II.d | matches | none | medium |
| [27] Desgranges & Schotte, Phys. Lett. A 91, 240 (1982) | Basis of T_K from entropy (twice the temperature of ½Rln2) | II.a | matches | none | medium |
| [28] Klingner et al., PRB 83, 144405 (2011) | Second support for the entropy criterion | II.a | matches | none | low |
| [24] Fischer & Herr, pss(b) 159, K23 (1990) | Expected CEF saturation moments, g-factor range | II.a, II.d | matches | none | medium |
| [30] Ranaut & Mukherjee, JPCM 34, 315802 (2022) | M(H) close to free S = 1/2 | II.b | matches | none | low |
| [29] Tripathi et al., PRB 98, 165136 (2018) | C/T ∝ T^−0.9 suggests quantum-critical fluctuations | II.a | matches | none | low |
| [12]-[16], [19]-[21] UBe13 papers | Comparison: large field-dependent residual resistivity, T² in field, proposed origins | I | matches (all) | none | medium (comparison underpinning H10) |
| [34] Brison et al., J. Phys. 50, 2795 (1989); [35] Brison, Flouquet, Deutscher, JLTP 76, 453 (1989) | "Kondo effect is the dominant mechanism at high temperatures similar to UBe13" | II.e | matches | none | medium |
| [20] Andraka & Stewart, PRB 49, 12359 (1994) | UBe13 MR scaling; cited as unresolved origin | I | matches | none | medium |
| [25] Cornut & Coqblin, PRB 5, 4541 (1972) | R(T) maximum from CEF Kondo scattering | II.a | matches | none | low |
| [22], [23] | Typical CEF splitting 200-400 K | II.a | matches | none | low |
| [S1] Seidel & Pöttgen, Z. Kristallogr. 235, 53 (2020) | "only one report on the compound Ce2Rh3Ga5" | Supp. b | matches; title concerns RERhGa3, whether it reports Ce2Rh3Ga5 is not visible from the record | none | low |

Background, low priority, all records match, no notices: [1]-[7], [9]-[11], [26]. Duplicates: [17] is the same record as [8] (Aronson et al., PRL 63, 2311), and [18] is the same record as [11] (Anders, Jarrell, Cox, PRL 78, 2000). [16] carries a garbled volume field ("89, 22-24, 1-21, 1839-1843"); the record is Philos. Mag. 89, 1839-1843 (2009). [14] spells "Fiouquet" for Flouquet. [35] has no page numbers (record: 76, 453-464).

### Incomplete or placeholder citations

- None of the "[ref]" kind. The main text points to "supplementary section 4" and "supplementary Section 4"; the supplement's sections are lettered a-e (specific heat is d).
- Duplicate entries [8]/[17] and [11]/[18], as above.

### Relevant work not cited

- Kondo-disorder models: E. Miranda, V. Dobrosavljević, G. Kotliar, PRL 78, 290 (1997) [C-007]. A reader would expect it because it shows that moderate disorder in a Kondo lattice produces a broad distribution of T_K, large residual resistivity and incoherent, single-impurity-like transport, which bears directly on the paper's inference that a large, field-dependent residual resistivity in a lattice requires a mechanism beyond single-ion Kondo physics.
- A quantitative Kadowaki-Woods benchmark, e.g. A. C. Jacko, J. O. Fjærestad, B. J. Powell, Nat. Phys. 5, 422 (2009) [C-008], since Fig. 2(c) invokes the Kadowaki-Woods relation.
