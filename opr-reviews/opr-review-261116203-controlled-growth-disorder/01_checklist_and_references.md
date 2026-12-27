# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run (the tool set offered no in-session sub-agent launcher), so Parts A and B were both done in the main agent.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- T-ELECTRON-MICROSCOPY, `references/checklists/physics/condensed-matter/electron-microscopy.md`: HRTEM/FFT phase and stacking-fault counting, cross-sectional TEM, SEM morphology.
- T-ANALYTICAL-EM, `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md`: EDS maps and line scan; Sb content x by EDS.
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md`: MBE heteroepitaxy of an InAs shell, mismatch, interface sharpness, intermixing.
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md`: two-terminal I-V, mobility.
- T-FIELD-EFFECT-DEVICES, `references/checklists/physics/condensed-matter/field-effect-devices.md`: field-effect mobility, threshold voltage, hysteresis.
- T-QUANTUM-TRANSPORT, `references/checklists/physics/condensed-matter/quantum-transport.md`: Aharonov-Bohm-like oscillations.
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md`: G(VBG) fit with free Rs, µ, Vpf.
- T-IMAGE-ANALYSIS, `references/checklists/physics/methods/image-analysis.md`: defect counts and dimensions from TEM images.
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md`: two devices per composition, one growth per composition, "representative" wires.
- T-SAMPLE-ENVIRONMENT, `references/checklists/physics/methods/sample-environment.md`: gate-sweep hysteresis, field alignment.
- T-LOW-NOISE-ELECTRONICS, `references/checklists/physics/methods/low-noise-electronics.md`: lock-in dI/dV for magnetoconductance.
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md`: dilution-refrigerator measurements at ~15 mK.

Techniques with no card: band-alignment / heterostructure electrostatics of core-shell wires and the capacitance model for a tubular channel. Two ad hoc items cover them (P-38, P-39).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2c, 4e–f and 5 available in a repository? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (mobility fit range, smoothing, FFT window) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4, 5 |
| P-3 | Does each reported quantity (defect density, mobility, Vth, AB area) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Figs. 2c, 4e, 5 |
| P-4 | Are capacitance-model and length uncertainties propagated into mobility? | C-UNCERTAINTY 2 | Fig. 4, Table S1 |
| P-5 | Is the EDS composition calibration (x) described? | C-UNCERTAINTY 3 | p. 7 |
| P-6 | Is there a control in which the claimed effect should be absent, e.g. an x = 0 GaAs-core sample grown and measured in the same way? | C-CONTROLS 1 | headline comparisons with GaAs/InAs |
| P-7 | Were defect counting or device selection blinded to x? | C-CONTROLS 2 | Fig. 2c, Fig. 4 |
| P-8 | Are ordinary alternatives (core-inherited defects, Sb surfactant effect on core phase purity, shell-thickness differences, band-alignment change, batch-to-batch variation) tested by measurement? | C-CONTROLS 3 | interpretation of Figs. 2, 4 |
| P-9 | Is each processing step (background smoothing, FFT smoothing, series-resistance subtraction) described with parameters? | C-PROCESSING 1 | Figs. 4, 5 |
| P-10 | Are unprocessed data shown for the AB claim? | C-PROCESSING 2 | Fig. 5a, Fig. S10a |
| P-11 | Does the FFT peak survive changes of the smoothing window? | C-PROCESSING 3 | Fig. 5, Fig. S11 |
| P-12 | Is evidence matched to the claims of causation ("identify lattice mismatch as a critical disorder source")? | C-EVIDENCE 1, 3 | abstract, summary |
| P-13 | Is more than one independent line of evidence offered for each headline? | C-EVIDENCE 2 | defect density, mobility |
| P-14 | Do the abstract and conclusions state results no more strongly than the body? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Does each quantity have the same value throughout (dimensions, mobility, device labels, error-bar definitions)? | C-CONSISTENCY 1 | Figs. 3, 4, S1–S3, Table S1 |
| P-16 | Can derived numbers (lattice constants, mismatches, AB areas, radii, mean mobilities, 25%) be recomputed? | C-CONSISTENCY 2 | pp. 12–14 |
| P-17 | Do figures show what the text says, with readable axes and scales? | C-CONSISTENCY 3 | Figs. 2c, 4e |
| P-18 | Are panels presented as separate measurements visibly distinct? | C-CONSISTENCY 4 | Figs. 5d, S10a |
| P-19 | Is the number of independent samples stated, with the unit of replication (wires, devices, growth runs)? | C-STATISTICS 1 | Figs. 2c, 4e |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | 25% mobility, halving |
| P-21 | Are choices of "representative" wires and of shown sweep direction disclosed? | C-STATISTICS 3 | Figs. 2, S5, S6, abstract |
| P-22 | Is the scatter between devices consistent with the claimed difference? | C-STATISTICS 4 | Table S1 |
| P-23 | Is FIB/ion-milling damage to the cross-sections considered? | T-ELECTRON-MICROSCOPY 1 | Fig. 3, S7, S8 |
| P-24 | Are imaging conditions given for contrast-based claims (interface, "no significant defects")? | T-ELECTRON-MICROSCOPY 3 | Figs. 2, 3 |
| P-25 | For defect density, how many wires, regions, frames were measured, how chosen, and what counting rules? | T-ELECTRON-MICROSCOPY 5 | Fig. 2c, SI p. 6 |
| P-26 | Is EDS quantification (k-factors, standards, uncertainty) for x stated? | T-ANALYTICAL-EM 3 | p. 7 |
| P-27 | Is the interaction-volume / projection through a hexagonal cross-section considered for the "sharp heterointerface"? | T-ANALYTICAL-EM 5 | Fig. 3h |
| P-28 | Is the shell composition and the core-shell intermixing measured, rather than argued? | T-THIN-FILM-GROWTH 4, 6 | pp. 10–11 |
| P-29 | Is the strain state (relaxed or coherent; misfit dislocations) of the shell measured, or inferred from nominal mismatch? | T-THIN-FILM-GROWTH 5 | summary claim on misfit dislocations |
| P-30 | Are contacts ohmic and two-terminal series/contact resistance handled? | T-TRANSPORT 1, FIELD-EFFECT 2 | Fig. 4b, eq. p. 12 |
| P-31 | Are fit range, bias, capacitance and threshold method stated; are curves shown on log scales? | T-FIELD-EFFECT-DEVICES 1 | Fig. 4, S9 |
| P-32 | Are both sweep directions, sweep rate and hysteresis reported and propagated? | T-FIELD-EFFECT-DEVICES 3; T-SAMPLE-ENVIRONMENT 3 | Figs. 4e–f, S9 |
| P-33 | Does the AB period agree with the enclosed area with an uncertainty, are h/e and h/2e distinguished, and are periodic oscillations separated from aperiodic UCF? | T-QUANTUM-TRANSPORT 3 | Fig. 5, S10, S11 |
| P-34 | Are fitted parameters (µ, Rs, Vpf) correlated, and what fit range was used? | T-MODEL-FITTING 2, 6 | Fig. 4c, S9 |
| P-35 | How were the counted images chosen and was image processing (FFT) used to identify defects? | T-IMAGE-ANALYSIS 5, 7 | Figs. 2, S5, S6 |
| P-36 | Are replicates from independent growths, and is the spread related to measured properties (shell thickness, diameter)? | T-REPRODUCIBILITY 2, 3 | Fig. 4, Table S1 |
| P-37 | When comparing with literature mobility for GaAs/InAs, are conditions and inter-laboratory spread considered? | T-REPRODUCIBILITY 6 | p. 13 (Ref. 21) |
| P-38 | Does the threshold-voltage interpretation consider the composition-dependent GaAs1-xSbx/InAs band alignment and interface charge? Benchmark: Ganjipour et al., Appl. Phys. Lett. 101, 103501 (2012), doi:10.1063/1.4749283 | ad hoc | Fig. 4f |
| P-39 | Is the 20% quantum-capacitance reduction, derived for solid InSb wires, justified for a tubular InAs shell around an insulating core? Benchmark: Ref. 25, Gül et al., Nanotechnology 26, 215202 (2015) | ad hoc | p. 12 |
| P-40 | How was the field aligned with the wire axis, and was the remanent field considered? | T-SAMPLE-ENVIRONMENT 1 | Fig. 5, S11 ("nearly parallel") |
| P-41 | Which lock-in output, excitation amplitude and frequency were used for dI/dV? | T-LOW-NOISE-ELECTRONICS 5, 6 | Fig. 5 |
| P-42 | Is the electron temperature measured or assumed equal to the refrigerator temperature? | T-CRYOGENICS-THERMOMETRY 3 | Fig. 5 |

Dropped as not applicable: T-ELECTRON-MICROSCOPY 2 (dose; no beam-sensitive claim) and 4 (no SAED/CBED claim); T-ELECTRON-MICROSCOPY 6 merged into P-24; T-ANALYTICAL-EM 1, 2, 4, 6, 7, 8 (no trace-element, valence or denoised-map claim; Ga/In assignment is unambiguous); T-THIN-FILM-GROWTH 2, 3, 7, 8 (no RHEED, no ALD; substrate does not contribute); T-TRANSPORT 2–5 (no Hall, no resistivity conversion); T-FIELD-EFFECT-DEVICES 4–8 except as merged (no ionic gating, no Hall comparison; gate leakage not reported, noted under P-31); T-MODEL-FITTING 1, 3–5, 7, 8 partly merged into P-34; T-IMAGE-ANALYSIS 1–4, 6, 8; T-REPRODUCIBILITY 1, 4, 5, 7 (1 merged into P-36); T-SAMPLE-ENVIRONMENT 2, 4, 5; T-LOW-NOISE-ELECTRONICS 1–4, 7, 8; T-CRYOGENICS-THERMOMETRY 1, 2, 4–7 (no claim rests on a temperature value).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 25 references with identifiers (all 25 match). Ref. 21 has no identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 Gül, Master's thesis, Jülich 2012 | sole support for "GaAs/InAs core-shell nanowires are difficult to pinch off" and for "literature reported mobility of GaAs/InAs core-shell nanowires (x=0) … generally below 500 cm2/Vs" | p. 3–4; p. 13 | not found (no identifier; OpenAlex search returned no such record) | none found | high |
| 24 Li et al., J. Alloys Compd. 724, 659 (2017) | support for "incomplete shell growth typically manifests as discontinuous islands"; prior GaAsSb/InAs core-shell growth (bears on novelty) | p. 8 | matches, doi:10.1016/j.jallcom.2017.06.346 | none | high |
| 23 Li et al., Nano Lett. 17, 622 (2017) | basis for "high-quality GaAs1-xSbx nanowires were employed as core templates … precluding any degradation" | p. 7 | matches, doi:10.1021/acs.nanolett.6b03326 | none | high |
| 16 Gül et al., Phys. Rev. B 89, 045417 (2014) | theoretical/experimental basis of the surface-accumulation and h/e AB interpretation | pp. 3, 14 | matches, doi:10.1103/PhysRevB.89.045417 | none | high |
| 25 Gül et al., Nanotechnology 26, 215202 (2015) | basis of the mobility-extraction method and 20% capacitance reduction | p. 12 | matches, doi:10.1088/0957-4484/26/21/215202 | none | medium |
| 11–15, 17, 18 | AB oscillations and growth in GaAs/InAs core-shell wires (one of several supports) | p. 3 | all match; Ref. 15 (arXiv:2606.10788) has a later journal version, Phys. Rev. Materials, doi:10.1103/5x9w-pjtq (found via Crossref) | none | low (15: medium, as it bears on AB in high-mismatch GaAs/InAs) |
| 26 Geng et al., Phys. Rev. B 105, L241112 (2022) | comparison for AB periodicity in networks | p. 15 | matches | none | low |
| 22 Song et al., Nano Lett. 25, 2350 (2025) | "Eliminating or mitigating this disorder is therefore essential" | p. 4 | matches | none | low |

Background, low priority: Refs. 1–10, 19, 20 (Majorana and hybrid-nanowire motivation). All records match. Ref. 19 (Vaitiekėnas et al., Science 367, eaav3392, 2020) carries an expression of concern (doi:10.1126/science.abl5286) and a correction (doi:10.1126/science.aea6837, 2025-08-14); it is cited only as background for the full-shell platform, and no claim of this paper leans on it.

### Incomplete or placeholder citations

- Ref. 21 is an unpublished master's thesis with no identifier or URL; it is the only source for two comparative statements.
- The sentence "More recently, h/2e-periodic supercurrent oscillations have also been observed in Josephson junctions based on these nanowires" (p. 3) has no citation attached at that point (Ref. 18 follows in the next sentence's range "16-18").

### Relevant work not cited

- Ganjipour et al., "Carrier control and transport modulation in GaSb/InAsSb core/shell nanowires", Appl. Phys. Lett. 101, 103501 (2012), doi:10.1063/1.4749283: a reader would expect it because it shows that in Sb-rich-core/InAs-shell wires the core-shell band alignment and carrier type change with composition and shell thickness, an alternative route by which x could shift threshold voltage.
- Basarić et al., Phys. Rev. Materials (journal version of Ref. 15), doi:10.1103/5x9w-pjtq: the arXiv version is cited; the published version exists.
