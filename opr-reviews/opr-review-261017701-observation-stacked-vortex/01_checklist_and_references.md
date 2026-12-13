# Phase 1: Checklist and reference triage

Phase 1 was done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): all data are STM/STS.
- `references/checklists/physics/quantum-information/majorana-modes.md` (CL-MAJORANA-MODES): the paper claims MZMs from zero-bias conductance peaks.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims interfacial superconductivity and superconductivity of the buried FeTe layer.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE heterostructure; claims rest on a 1QL layer and a stoichiometric film.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): multi-peak, Dynes, BdG and MZM-profile fits carry key numbers.

Considered and not selected: T-ARPES (ARPES is mentioned only for Figs. S6–S7, which were not supplied; no ARPES data in the paper to check), CL-TOPOLOGICAL-INSULATORS (the paper argues 1QL Bi2Te3 is not topological; it does not claim a TI), T-VAN-DER-WAALS (no layer-number, twist or device claims beyond the moiré, covered by STM items), T-CRYOGENICS-THERMOMETRY (no temperature-dependent claims).

Techniques without a card: STM vortex-core spectroscopy of Majorana zero modes in vortices (the Majorana card is written for nanowire devices). Ad hoc items AH-1 to AH-5 below cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 19 |
| P-2 | Is analysis code available or the analysis described well enough to redo? | C-AVAILABILITY 2 | Fits in Figs. 1I, 3F–I, S3B, S8A |
| P-3 | Same quantity, same value throughout? | C-CONSISTENCY 1 | Δ, EF, L levels, spacing, ZBCP amplitude |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Δ²/EF spacing, vF, vortex counts |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2G, 2I, 3G, 4B–D |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2A and 3A vortices |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Bare FeTe, zero field, non-topological vortices |
| P-8 | Protection against expectation (blind analysis, pre-fixed selection)? | C-CONTROLS 2 | Choice of vortex and linecuts |
| P-9 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | ZBCP origin, layer assignment |
| P-10 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | MZM, stacked vortex, number control |
| P-11 | More than one independent kind of measurement per headline claim? | C-EVIDENCE 2 | MZM, FeTe superconductivity |
| P-12 | Conclusions in abstract matched to results, no stronger? | C-EVIDENCE 3 | Abs-2, Abs-5, Abs-6 |
| P-13 | Values beyond established limits flagged? | C-EVIDENCE 4 | kF/EF/vF |
| P-14 | Every processing step described? | C-PROCESSING 1 | FFT, filtering, fits |
| P-15 | Unprocessed data available for headline results? | C-PROCESSING 2 | Figs. 3B–E |
| P-16 | Features robust to processing choices? | C-PROCESSING 3 | Peak extraction in Fig. 3G |
| P-17 | Number of independent samples and unit of replication stated? | C-STATISTICS 1 | Vortices, islands, samples |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Level ratios, gap modulation |
| P-19 | Analysis choices (which vortex shown as representative) disclosed? | C-STATISTICS 3 | Fig. 3 |
| P-20 | Scatter consistent with stated uncertainty? | C-STATISTICS 4 | Fig. 3G points versus quoted ± |
| P-21 | Uncertainty stated and how obtained? | C-UNCERTAINTY 1 | Gaps, kF, EF, L levels |
| P-22 | Uncertainty carried through to derived quantities? | C-UNCERTAINTY 2 | Level ratios, ξ |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | Scanner calibration, energy resolution |
| P-24 | Measured signal justified as LDOS? | T-STM-STS 1 | All maps |
| P-25 | Tip and junction independence shown? | T-STM-STS 2 | ZBCP, vortex spectra |
| P-26 | Surface identified; bulk/buried-layer conclusions justified? | T-STM-STS 3 | FeTe-layer assignment |
| P-27 | Setpoint effects checked? | T-STM-STS 4 | ZBCP, QPI maps (Fig. 2 vs 3 setpoints differ) |
| P-28 | Features resolved at stated energy resolution? | T-STM-STS 5 | ZBCP width 0.5 meV vs resolution 0.37 meV; L levels |
| P-29 | How gaps and energies were extracted, with fit quality and spread? | T-STM-STS 7 | ±1.85, ±2.92 meV; L levels |
| P-30 | Scanner calibration and processing (drift correction, filtering, symmetrisation) stated? | T-STM-STS 8 | Figs. 1, 2 |
| P-31 | Trivial origins of zero-bias peak considered and separated? | CL-MAJORANA-MODES 1 | ZBCP |
| P-32 | Topological band in the right place, independently shown? | CL-MAJORANA-MODES 2 | FeTe topology (Figs. S6–S7) |
| P-33 | Clean (hard) gap at zero field and disorder estimated? | CL-MAJORANA-MODES 3 | Fig. 2I red spectrum |
| P-34 | Stability across parameter space and fraction of explored space showing the feature? | CL-MAJORANA-MODES 4 | "All measured vortices" |
| P-35 | Which phase superconducts? | CL-SUPERCONDUCTIVITY 6 | Interface vs FeTe |
| P-36 | Growth conditions given? | T-THIN-FILM-GROWTH 1 | Methods (absent) |
| P-37 | Thickness determined on the measured films? | T-THIN-FILM-GROWTH 2 | 1QL, 20 UC |
| P-38 | Composition measured, not assumed? | T-THIN-FILM-GROWTH 4 | "Stoichiometric" |
| P-39 | Interface abruptness and intermixing measured? | T-THIN-FILM-GROWTH 6 | 1QL claims; HR-STEM mentioned in acknowledgements only |
| P-40 | Signal from film, not substrate/buffer changed by growth? | T-THIN-FILM-GROWTH 7 | FeTe beneath Bi2Te3 changed by Te-rich growth |
| P-41 | Model form and number of components justified? | T-MODEL-FITTING 1 | Multigap Dynes, multi-peak, MZM profile |
| P-42 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Figs. 3H–I, S3B |
| P-43 | Model comparison criterion (integer vs half-integer) stated? | T-MODEL-FITTING 5 | Fig. 3G |
| P-44 | Fixed parameters stated with basis? | T-MODEL-FITTING 6 | Δ = 4.4 meV, EF = 20 meV fixed in Figs. 3H–I |
| P-45 | How fitted uncertainties were obtained? | T-MODEL-FITTING 7 | L-level ± values |
| P-46 | Resolution included where widths/splittings near resolution? | T-MODEL-FITTING 8 | ZBCP width; ±0.3–0.4 meV unresolved pair |
| AH-1 | Is the level sequence around the ZBCP tested against both integer and half-odd-integer quantization, with ratios and their uncertainties, over more than one vortex? | ad hoc; benchmark [C-001] | Fig. 3G |
| AH-2 | Is the fraction of vortices hosting a ZBCP reported, with the number of vortices examined and the field? | ad hoc; benchmark [C-007] | Abs-5 |
| AH-3 | Is the ZBCP followed as a function of tunnel coupling (setpoint or tip height), to separate a robust zero mode from setpoint artefacts? | ad hoc; benchmark [C-008] | Fig. 2I, 3 |
| AH-4 | Is a trivial zero-bias peak from unresolved low-lying CdGM states (small Δ/EF) excluded? | ad hoc; benchmark [C-009] | ZBCP vs X-branch |
| AH-5 | Is the topological band structure of the layer said to host the MZM shown directly in the same samples? | ad hoc; benchmark [C-001] | FeTe layer |

Dropped as not applicable: T-STM-STS 6 (tip-induced band bending: metallic, superconducting sample); CL-MAJORANA-MODES 5 (quantized conductance: not claimed), 6 (non-locality: not claimed), 7 (qubit readout: not claimed), 8 (fusion and braiding: proposed only, not performed); CL-SUPERCONDUCTIVITY 1–5 (no transport, magnetization or heat-capacity data; interfacial superconductivity is taken from earlier work); T-THIN-FILM-GROWTH 3 (no RHEED shown), 5 (no strain claim), 8 (ALD); T-MODEL-FITTING 2 and 3 (folded into P-41, P-45 for this paper).

## Part B: Reference triage

`scripts/verify_citations.py` was run on all 61 references with their DOIs (61 matches). Ref. 51 carries an author correction (doi:10.1038/s41567-020-0870-4) which, on reading it, changes only the acknowledgements. No retractions or expressions of concern were found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 51 Kong et al., Nat. Phys. 15, 1181 (2019) | Basis of method (integer CdGM criterion for MZM) | pp. 5, 6 | matches | author correction (acknowledgements only) | high |
| 50 Chen et al., Nat. Commun. 9, 970 (2018) | Basis of CdGM quantum-limit interpretation | p. 5 | matches | none | high |
| 42 Chen et al., PRB 108, 184512 (2023) | Comparison: star-shaped vortex in 1QL Bi2Te3/Fe(Te,Se) | p. 4 | matches | none | high |
| 56 Yan et al., Nature 652, 342 (2026) | Sole support for FeTe superconductivity after Te annealing | p. 7 | matches | none | high |
| 55 Xu et al., ACS Nano 20, 16426 (2026) | Co-support for FeTe superconductivity | p. 7 | matches | none | medium |
| 41 Wang et al., Nature 652, 335 (2026) | Comparison: moiré modulation of gaps | p. 4 | matches | none | high |
| 48 Li et al., Adv. Mater. 22, 4002 (2010) | Source of ARPES kF/EF; 1QL gapped | p. 5 | matches | none | high |
| 34 Caroli et al., Phys. Lett. 9, 307 (1964) | Cited for "consistent with MZMs" | p. 3 | matches | none | medium |
| 35 Hayashi et al., PRL 80, 2921 (1998) | Cited for "consistent with MZMs" | p. 3 | matches | none | medium |
| 32 Qin et al., Nano Lett. 20, 3160 (2020) | Background: SC in 1QL Bi2Te3/FeTe | p. 3 | matches | none | medium |
| 31, 33 | Background: interfacial SC | p. 3 | matches | none | low |
| 14 / 49 Xu et al., PRL 114, 017001 (2015) | Comparison: CdGM in Bi2Te3/NbSe2 | pp. 2, 5 | matches (49 duplicates 14) | none | medium |
| 52, 53 | Theory/experiment of multiple vortex cores | p. 6 | matches | none | medium |
| 54 Zhao et al., JPCM 34, 325801 (2022) | Listed, not cited in text; probably "another group" on Dirac-like states | p. 6 (uncited) | matches | none | medium |
| 57, 58 | Charge transfer and SOC from Bi2Te3 | p. 7 | matches | none | low |

Background, low priority, all matching their records with no notices: 1–13, 15–30, 36–40, 43–47, 59–61.

### Incomplete or placeholder citations

- "a Dirac-like surface states has been detected by our ARPES measurements and another group" (p. 6): no citation; ref. 54 appears in the list without an in-text call.
- Ref. 49 duplicates ref. 14.
- The "Methods" section and the Supplementary Materials are cited but not included.

### Relevant work not cited

- S. Zhu et al., Nearly quantized conductance plateau of vortex zero mode in an iron-based superconductor, Science 367, 189 (2020), doi:10.1126/science.aax0274 [C-008]: the standard tunnel-coupling test of vortex ZBCPs in iron-based superconductors (AH-3).
