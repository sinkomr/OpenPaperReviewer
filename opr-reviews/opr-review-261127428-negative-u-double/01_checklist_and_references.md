# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run; Part A was written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): Coulomb blockade and quantum dots.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): room-temperature top-gate pinch-off and threshold shifts.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Lorentzian fits, linear extrapolation for BP, branch fits for t.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one DQD device.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): 20 mK measurements, Tc claim in S4.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): HAADF-STEM claim of preserved interface.

Techniques without a card: master-equation (QmeQ) transport simulation of a DQD; two-site Hubbard analysis of ground-state composition. Ad hoc items below (P-25, P-26).

Cards considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim superconductivity, only uses suppression of it); T-SPIN-QUBITS (no qubit operation or coherence claims); T-LOW-NOISE-ELECTRONICS (lock-in used, but no claim rests on a signal near the noise floor).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind main results available in a repository? | C-AVAILABILITY 1 | Data statement p. 10 |
| P-2 | Is analysis/simulation code available or described well enough to reimplement? | C-AVAILABILITY 2 | S5, S7, S9 |
| P-3 | Does each quantity have one value throughout (lever arms, t, B⊥ units)? | C-CONSISTENCY 1 | S5 vs Table III vs main text |
| P-4 | Can derived numbers (|U|, |U|/t, t from Δ) be recomputed from the given inputs? | C-CONSISTENCY 2 | pp. 5-6, S5, S8 |
| P-5 | Does each figure show what the text says (honeycomb, lever-arm geometry, line slopes)? | C-CONSISTENCY 3 | Figs. 2c, 3a, S5 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2, 3, S2-S4 |
| P-7 | Is there a control comparison where the effect should be absent (e.g., U > 0 simulation, field below BP)? | C-CONTROLS 1 | Fig. 3g, S10 |
| P-8 | Were steps taken against expectation bias (fit ranges fixed, selection of resonances)? | C-CONTROLS 2 | S5 |
| P-9 | Are alternatives to negative U and to W = tSO = 0 tested by measurement? | C-CONTROLS 3 | pp. 5-6, S7 |
| P-10 | Is evidence for the tier-3 priority claims proportionate? | C-EVIDENCE 1 | Discussion, Conclusion |
| P-11 | Is each headline supported by more than one independent measurement kind? | C-EVIDENCE 2 | Figs. 2-3 |
| P-12 | Do abstract and conclusion statements match the results in scope? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-13 | Are any values beyond established limits? | C-EVIDENCE 4 | g, lever arms |
| P-14 | Is each processing step (fits, conversions to energy, background) described? | C-PROCESSING 1 | S5, S7 |
| P-15 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2-3 |
| P-16 | Are features robust to processing choices (fit range for BP, number of Lorentzians)? | C-PROCESSING 3 | S5 |
| P-17 | Is the number of independent devices stated? | C-STATISTICS 1 | Methods |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | W, tSO |
| P-19 | Are analysis choices (which resonances, which t estimate adopted) disclosed? | C-STATISTICS 3 | S5 |
| P-20 | Does scatter fit stated uncertainties (t estimates vs errors)? | C-STATISTICS 4 | S5 |
| P-21 | Is an uncertainty stated for each headline quantity, with its components? | C-UNCERTAINTY 1 | Eadd, BP, g, |U|, t |
| P-22 | Are uncertainties propagated, including lever-arm and model assumptions? | C-UNCERTAINTY 2 | |U|, t, |U|/t |
| P-23 | Is calibration of gate-to-energy conversion described? | C-UNCERTAINTY 3 | lever arms S5 |
| P-24 | Coulomb blockade conditions, stability diagrams, lever arms, and whether transport is through the intended dot(s); series vs parallel coupling | T-QUANTUM-TRANSPORT 6 | Figs. 2d, 3a,d; S3 |
| P-25 | Master-equation simulation: is the lead-dot coupling configuration and the validity regime (Γ ≪ kT, t) stated, and is agreement judged quantitatively? | ad hoc (benchmark: QmeQ paper, Ref. 36 [C-006]) | S9, Fig. 3 |
| P-26 | Ground-state composition: is the Hubbard double occupancy at the stated U/t computed correctly and compared with the U = 0 value? | ad hoc (benchmark: two-site Hubbard model as in Ref. 40 [C-007]) | Fig. 4b,c |
| P-27 | Gating: extraction regime, threshold definition, gate leakage reported? | T-FIELD-EFFECT-DEVICES 1, 4 | Fig. 1e, S1 |
| P-28 | Hysteresis and sweep conditions stated? | T-FIELD-EFFECT-DEVICES 3 | Fig. 1e; Fig. 2c (discrete shifts) |
| P-29 | Fit model choice and number of components justified (single/double/triple/quadruple Lorentzians)? | T-MODEL-FITTING 1 | S5, Fig. 3f |
| P-30 | Fixed parameters and constraints (W = tSO = 0 fixed in t fits) disclosed and their effect assessed? | T-MODEL-FITTING 6 | S5 |
| P-31 | How fitted uncertainties were obtained; do covariance errors capture systematic scatter? | T-MODEL-FITTING 7 | S5 |
| P-32 | Instrument response/resolution relative to features (linewidth vs |U|, W)? | T-MODEL-FITTING 8 | S7, Table I |
| P-33 | Best vs typical device; yield of DQD formation? | T-REPRODUCIBILITY 1 | whole paper |
| P-34 | Electron temperature versus base temperature; Tc reference? | T-CRYOGENICS 3 | Methods, S4 |
| P-35 | How much of the sample was examined by STEM; FIB damage? | T-ELECTRON-MICROSCOPY 1, 5 | Fig. 1a |

Card items dropped as not applicable: T-QUANTUM-TRANSPORT 1-5, 7 (no plateaus, Hall, interference, WL, nonlocal or shot noise); T-FIELD-EFFECT-DEVICES 2, 5, 6, 7, 8 (no mobility, Hall density, electrolyte gating or figure-of-merit comparison); T-MODEL-FITTING 2-5 merged into P-29-P-31 where relevant; T-REPRODUCIBILITY 4-7 (no ageing or interlaboratory claims); T-CRYOGENICS 1, 2, 4-7 (no claim rests on thermometry beyond base temperature and S4); T-ELECTRON-MICROSCOPY 2-4, 6 (no quantitative contrast or diffraction claims).

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 22 references with identifiers (21 matches; Ref. 23 reported as first-author mismatch only because the query text used "Bjorlig" for "Bjørlig"; by hand it matches). Notices: Ref. 11 (Ohtomo & Hwang 2004) carries an erratum (doi:10.1038/nature04773); no claim in this review leans on it.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 19 Cheng et al., Nature 521, 196 (2015) | Basis of the negative-U analysis (BP, |U| = gµB BP); prior evidence of pairing | Intro; pp. 4-5 | matches | none found | high |
| 21 Prawiroatmodjo et al., Nat. Commun. 8, 395 (2017) | Prior negative-U QD in gated LAO/STO; theoretical basis (Anderson model with U < 0); QD formation in gated devices | Intro; pp. 3, 4, 5 | matches | none found | high |
| 25 Meucci et al., arXiv:2601.13366 (2026) | Prior negative-U in freestanding membranes; support for "preserving the negative-U character" at B⊥ = 200 mT | Intro; p. 4 | matches | none found | high |
| 37 van der Wiel et al., RMP 75, 1 (2002) | Standard DQD stability-diagram physics (series honeycomb) | Discussion | matches | none found | high (basis for P-24) |
| 40 Das Sarma et al., PRB 83, 235314 (2011) | Hubbard description of DQDs; values in Table II | Discussion; S8 | matches | none found | medium |
| 36 Kiršanskas et al., CPC 221, 317 (2017) | Simulation method (QmeQ) | p. 6; S9 | matches | none found | medium |
| 28 Erlandsen et al., Nano Lett. 22, 4758 (2022) | Superconductivity in membranes; B⊥ = 200 mT suppresses it; contact method | pp. 2, 4, 8 | not checked (no identifier given in paper) | not checked | medium |
| 4 Sambri et al., Adv. Funct. Mater. 30, 1909964 (2020) | Membrane fabrication method | pp. 2, 8 | matches | none found | medium |
| 51 Vaz et al., PRMaterials 4, 071001 (2020) | Source of αR ≲ 30 meV Å for lSO estimate | Discussion | matches | none found | medium |
| 18, 34 (Caviglia 2010; Lesne 2016) | Strong SOC in LAO/STO | pp. 5, 7 | matches | none found | low |
| 54 Cheng et al., PRX 6, 041042 (2016) | U tunable across sign | Discussion | matches | none found | low |
| 55 Hamo et al., Nature 535, 395 (2016) | W < 0 pairing in CNT DQDs (contrast) | Discussion | matches | none found | low |
| 38, 39, 41-46 | Literature U, t, W values in Table II / Fig. 4c | Discussion; S8 | 38 matches; others not checked | none found for 38 | low |

Background, low priority: Refs. 1-3, 5-17, 20, 22-24, 26, 27, 29-33, 35, 47-50, 52, 53, 56-58. Checked with identifiers and matching: 1, 11 (erratum noted), 12, 16, 17, 20, 23, 26, 34, 47. The rest not checked (no identifier in the reference list). Ref. 57 (Guarino et al., ACS AMI 2026) has no volume or pages; it may be in press.

### Incomplete or placeholder citations

- Ref. 57 lacks volume/page information.
- Ref. 58 (Ihn, textbook) is cited only in the SI.
- S4 quotes Tc ≈ 220 mK and B⊥c ≈ 150 mT without a citation or data.
- No "[ref]" placeholders found.

### Relevant work not cited

- K. Noro et al., "Charge sensing of few-electron ZnO double quantum dots probed by radio-frequency reflectometry", arXiv:2501.04949 (2025), Phys. Rev. Applied 26, 014065 (2026) [C-005]. A gate-defined double quantum dot in a MgZnO/ZnO oxide heterostructure, posted before this paper; a reader would expect it to be addressed given the claim of the "first DQD realized in an oxide host".
