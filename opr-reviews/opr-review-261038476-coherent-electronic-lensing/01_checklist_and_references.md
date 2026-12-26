# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was done in the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- T-QUANTUM-TRANSPORT, `references/checklists/physics/condensed-matter/quantum-transport.md`: the paper's evidence is Fabry-Pérot interference oscillations in a mesoscopic graphene device.
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md`: two-terminal G from V–I curves and lock-in, excitation levels.
- T-FIELD-EFFECT-DEVICES, `references/checklists/physics/condensed-matter/field-effect-devices.md`: carrier density and kF are derived from back-gate (and tip-gate) voltages through a lever arm.
- T-VAN-DER-WAALS, `references/checklists/physics/condensed-matter/van-der-waals-materials.md`: hBN-encapsulated CVD graphene with edge contacts.
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md`: the lensing identification rests on comparing an analytical model with chosen parameters (η, Lc, R) to data, and Lc is extracted by FFT.
- T-LOW-NOISE-ELECTRONICS, `references/checklists/physics/methods/low-noise-electronics.md`: most maps are lock-in conductance.
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md`: all results come from one device.

Considered and not selected: CL-SUPERCONDUCTIVITY (no claim that a material superconducts; the Josephson supercurrent is a known property of such junctions), T-SCANNING-PROBE (the card covers AFM/KPFM/MFM signals; SGM is covered by ad hoc items below), T-CRYOGENICS-THERMOMETRY (no claim depends on the temperature value or a temperature dependence), T-IMAGE-ANALYSIS (only map alignment by correlation, covered under C-PROCESSING), T-MONTE-CARLO-INFERENCE (the tight-binding simulation is a forward model, not inference). Card items dropped as not applicable: T-QUANTUM-TRANSPORT 1, 2, 4–7 (no plateaus, Hall, WL, nonlocal, Coulomb blockade or noise); T-TRANSPORT 2–5 (no resistivity conversion or Hall data); T-FIELD-EFFECT-DEVICES 1, 3 (in part), 4, 6–8; T-VAN-DER-WAALS 1–3, 5 (monolayer CVD graphene, no twist; strain only as a fabrication screen); T-MODEL-FITTING 5, 8; T-LOW-NOISE-ELECTRONICS 1, 3, 7, 8; T-REPRODUCIBILITY 6, 7.

Techniques with no card: scanning gate microscopy (tip-induced potential and its calibration); Josephson-junction switching-current measurement and its relation to normal-state resistance. Ad hoc items P-45 to P-49 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | No statement in paper |
| P-2 | Is analysis/simulation code available or described well enough to rewrite? | C-AVAILABILITY 2 | Eqs. 2–3, SI numerical model, Table S1 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Isw, G, Lc, lever arm 29%, n, η, R |
| P-4 | Are uncertainties carried into derived quantities (kF,eff, Lc)? | C-UNCERTAINTY 2 | kF,eff from α and VCNP,eff; Lc |
| P-5 | Is calibration described (back-gate lever arm, tip height, tip potential)? | C-UNCERTAINTY 3 | p. 2, p. 5, Table S1 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Electron-doped side (no n-p-n cavity); tip far from junction; Vtip = 0 |
| P-7 | Were steps taken against expectation bias (fixed analysis, blind choice of parameters)? | C-CONTROLS 2 | Model parameter choice; line-cut selection |
| P-8 | Is each ordinary alternative tested by a measurement, not only argued? | C-CONTROLS 3 | "only remaining interpretation"; exclusion of non-tip effects |
| P-9 | Is each processing step described with its parameters? | C-PROCESSING 1 | Polynomial backgrounds, kF,eff mapping, FFT, Pearson alignment, line-cut averaging |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Fig. 2b vs 2c; Fig. S3 |
| P-11 | Do features survive reasonable changes in processing? | C-PROCESSING 3 | Polynomial order; kF,eff mapping; FFT window |
| P-12 | Is the evidence for tier-3 claims strong enough? | C-EVIDENCE 1 | No tier-3 claims registered; kept for completeness |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Lensing: Vtip sweeps, maps, model, simulation |
| P-14 | Does each concluding statement match a result, no stronger? | C-EVIDENCE 3 | Abstract last two sentences; p. 9 |
| P-15 | Does any value lie beyond established limits without comment? | C-EVIDENCE 4 | IswRn, G values, ηVtip |
| P-16 | Does each quantity have one value throughout? | C-CONSISTENCY 1 | Lc (427/460/530/440 nm), R (430/436 nm), G scale DC vs lock-in |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | n at −20 V, ΔIsw, IswRn, kF,eff range |
| P-18 | Do figures show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 1–3, S1–S4 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1e vs S2a; Fig. 3f vs S2c; Fig. 2b vs S3a |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | One device |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Fringe amplitude ΔIsw, ΔG |
| P-22 | Are choices of representative data disclosed? | C-STATISTICS 3 | Line cuts in Figs. 1f, 2e, 2g, 3b; kF,eff values chosen |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Line cuts; model vs data |
| P-24 | Are interference oscillations separated from aperiodic conductance fluctuations, and does the period match device geometry? | T-QUANTUM-TRANSPORT 3 | Lc vs L = 600 nm; Fig. 2e,f |
| P-25 | Are current and voltage contacts stated, and are contacts ohmic? | T-TRANSPORT 1 | Two-terminal junction |
| P-26 | Are excitation level and frequency stated, and is the result independent of them? | T-TRANSPORT 6 | 100 nA AC on 2 µA DC; V–I sweep to 400 nA |
| P-27 | How was carrier density obtained (assumed capacitance, Hall, QHE)? | T-FIELD-EFFECT-DEVICES 5 | n = 8.2 × 10¹¹ cm⁻² at −20 V; α |
| P-28 | Is contact (n-doped) region separated from the channel? | T-FIELD-EFFECT-DEVICES 2 | n-p-n picture; µleads, m |
| P-29 | Is gate hysteresis or drift considered? | T-FIELD-EFFECT-DEVICES 3 | CNP at Vtip = 0 vs no tip; map drift (−500, −180) nm |
| P-30 | Are bubbles/wrinkles located and the probed channel shown to be clean? | T-VAN-DER-WAALS 4 | Raman/AFM pre-screening, SI p. 10 |
| P-31 | Are contacts (metal, geometry) and processing history stated? | T-VAN-DER-WAALS 6, 7 | Nb edge contacts, SI p. 10 |
| P-32 | Is the dielectric environment stated (hBN, SiO2 thickness, gates)? | T-VAN-DER-WAALS 8 | 30 nm hBN; SiO2 thickness |
| P-33 | Is the model's form justified, and the number of free parameters matched to what the data can resolve? | T-MODEL-FITTING 1 | Eqs. 2–3; Fig. 2g |
| P-34 | Are parameters correlated or poorly determined (η, R, Lc, normalization)? | T-MODEL-FITTING 2 | Fig. 2g, S4 |
| P-35 | Are residuals or a goodness-of-fit measure given? | T-MODEL-FITTING 4 | Fig. 2g, Fig. 3i,j |
| P-36 | Which parameters were fixed and on what basis; how do results change if varied? | T-MODEL-FITTING 6 | Lc = 530 nm, R = 430/436 nm, β, µleads, disorder |
| P-37 | How were fitted uncertainties obtained (Lc ± 25 nm, ± 30 nm)? | T-MODEL-FITTING 7 | p. 6 |
| P-38 | Are lock-in time constant, phase and plotted component stated? | T-LOW-NOISE-ELECTRONICS 2, 5, 6 | Lock-in G maps |
| P-39 | Is the noise floor compared with the signal (fringe amplitude ~0.5 e²/h)? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 2c–e |
| P-40 | How many devices were measured and showed the effect; best vs typical? | T-REPRODUCIBILITY 1 | One device |
| P-41 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | n/a with one device; repeated maps |
| P-42 | Is variation related to sample properties (disorder, contact doping)? | T-REPRODUCIBILITY 3 | Simulation disorder parameters |
| P-43 | Are preparation details sufficient? | T-REPRODUCIBILITY 4 | Refs. [43, 50, 53] |
| P-44 | Is stability over time and thermal cycles reported? | T-REPRODUCIBILITY 5 | SI p. 11–12 drift; "exceptional reproducibility" |
| P-45 | Is the tip-induced potential characterized independently (shape, width, amplitude), rather than only fitted? | ad hoc (SGM), benchmark [C-007] | R = 430/436 nm, β, d = 100 nm |
| P-46 | Is tip-induced perturbation shown to be in the regime the interpretation assumes (weak/perturbative vs strong)? | ad hoc (SGM), benchmark [C-007] | ηVtip, Eq. 1, S8 |
| P-47 | Are SGM features shown to follow the tip (not topography, tip-height or capacitive artefacts), e.g. by varying tip height or bias? | ad hoc (SGM), benchmark [C-007] | Figs. 1, 3 |
| P-48 | Is the Isw extraction (threshold, switching statistics, heating/hysteresis) described and its spread compared with the effect? | ad hoc (JJ) | Fig. 1c,d |
| P-49 | Is the "normal-state" conductance measured at bias above 2Δ/e, or are excess-current/MAR contributions accounted for? | ad hoc (JJ), benchmark [C-008] | G from 300–400 nA fit; lock-in at 2 µA DC |

## Part B: Reference triage

Record checks: 64 references with an identifier (DOI found through Crossref bibliographic search, or the arXiv id given) were run through `scripts/verify_citations.py`; all 64 match. Ref. [54] (Tinkham, textbook) has no identifier: not checked. Ref. [56] was checked at the book level (doi:10.1017/CBO9781139644181).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Shytov, Rudner, Levitov, PRL 101, 156804 (2008) | theoretical basis (FP in graphene heterojunctions; model generalized in Eqs. 2–3, S4–S10) | p. 1, p. 6, SI p. 12 | matches | none found | high |
| [41] Ben Shalom et al., Nat. Phys. 12, 318 (2016) | one of several supports (IswRn constant; FP in supercurrent); sole support for "if the electron and hole trajectories cannot form closed loops… Andreev bound state is destroyed" | p. 2, p. 4, p. 8 | matches | none found | high |
| [40] Calado et al., Nat. Nanotechnol. 10, 761 (2015) | one of several supports (ballistic JJ, IswRn constant, FP in supercurrent, edge-contact asymmetry) | p. 2, p. 4 | matches | none found | high |
| [33] Herbschleb et al., PRB 92, 125414 (2015) | comparison (earlier SGM on graphene p-n-p junctions) and source of Lorentzian-tip modelling | p. 2, SI p. 15 | matches (the record carries a publisher's note, doi:10.1103/PhysRevB.92.119905) | publisher's note (not a correction of content, to be checked) | high (bears on novelty claim H9) |
| [50] Villani et al., APL 129, 162601 (2026) | basis of method (fabrication, background modulation, simulation model) | p. 2, p. 3, p. 8, SI | matches | none found | medium |
| [21] Young & Kim, Nat. Phys. 5, 222 (2009) | comparison (FP with multiple gates gives continuous stripes) and theoretical support | p. 2, p. 4, p. 6 | matches | none found | high (sole outside basis of the "no crossings for a global gate" argument, with [22]) |
| [22] Nam et al., Nanotechnology 22, 415203 (2011) | comparison, as [21] | p. 6 | matches | none found | medium |
| [36], [38] Brun et al. (PRB 2019; Nano Lett. 2022) | comparison for novelty ("tip used to create an electrostatic cavity") | p. 2 | matches | none found | medium |
| [49] Lombardi et al., Commun. Mater. 6, 272 (2025) | basis of method (simulation model, background modulation) | p. 3, p. 8, SI | matches | none found | medium |
| [56] Born & Wolf, Principles of Optics | background (definition of lensing) | p. 6 | matches (book) | none found | low |
| [57], [64] Liu et al. (scalable TB) | basis of method (coarse-grained lattice) | p. 8, SI | matches | none found | low |
| [58] Szafran, PRB 84, 075336 (2011) | basis of method (Lorentzian tip potential) | p. 8, SI | matches | none found | medium |
| [54] Tinkham, Introduction to Superconductivity | background (excess current) | p. 4 | not checked (no identifier) | — | low |
| [53] Villani et al., arXiv:2606.17673 | basis of method (fabrication) | p. 2, SI | matches; the arXiv record's title is "Graphene Josephson diodes from asymmetric disorder", the paper cites "…from inherent asymmetric disorder" (minor title difference) | none found | low |

Background, low priority, all records match: [1]–[19], [23]–[32], [34], [35], [37], [39], [42]–[48], [51], [52], [55], [59]–[63], [65]. Ref. [37] (Marguerite et al., Nature 2019) carries a correction notice (doi:10.1038/s41586-019-1823-x); it is cited only as background on SGM in graphene, and no claim leans on it.

### Incomplete or placeholder citations

None. Every bracketed number has an entry in the list. SI p. 12 refers to "Fig. S2, Fig. S5" for scattering modes with well-defined x; Fig. S2 is the lock-in/DC alignment figure (a figure cross-reference error, not a citation error).

### Relevant work not cited

No specific omission identified with confidence. The closest earlier SGM study of an existing graphene p-n-p cavity, [33], is cited, but not in the novelty paragraph (checked in Phase 4).
