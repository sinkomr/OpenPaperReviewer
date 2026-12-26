# Phase 1: Checklist and reference triage

Done in the main agent; no sub-agent was used (the tool offers no foreground sub-agent).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): ellipsometry, R/T spectra, Drude-Smith carrier response.
- `references/checklists/physics/condensed-matter/ultrafast-spectroscopy.md` (T-ULTRAFAST-SPECTROSCOPY): pump-probe transient reflection/transmission, recombination rate constants.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): eTTM + spectral-function model fitted to data; B, C, dEg/dT, CS from it.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results rest on two films.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PECVD films whose thickness sets the interference pattern.

Techniques with no card: transfer-matrix optical modelling and two/three-temperature models of coupled carrier-phonon heating. Both are covered here through the model-fitting and ultrafast cards; no ad hoc items were written, so no extra benchmark sources were introduced.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 10 |
| P-2 | Is the analysis code available, or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. III C-D, SM II-IV |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Tables I, II; dEg/dT; CS |
| P-4 | Are uncertainties carried through from model assumptions and calibrations (fluence, absorbed density, heat capacities)? | C-UNCERTAINTY 2 | B, C, dEg/dT |
| P-5 | Is the calibration of fluence, spot size and reflectance reference described? | C-UNCERTAINTY 3 | Sec. II B, II D |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. model without a term, or a constant-CS/constant-D model)? | C-CONTROLS 1 | B, C, CS, D(t) |
| P-7 | Are ordinary alternatives tested by analysis, not only argued? | C-CONTROLS 3 | Recombination order; homogenization; localization |
| P-8 | Is each processing step (Delta-R, Delta-T, Delta-Abs, chirp, time zero) described? | C-PROCESSING 1 | Sec. II D, App. A |
| P-9 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 3, S2, S5 |
| P-10 | Do results survive reasonable changes to processing or model choices? | C-PROCESSING 3 | Mesh, BF approximation, CS form |
| P-11 | Is the evidence in proportion to the claim (headline significance claims)? | C-EVIDENCE 1, 3 | Abstract last sentence; conclusions |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Depth profiles, D(t), homogenization |
| P-13 | Do any quoted values lie beyond established limits or far from others' values, and is that addressed? | C-EVIDENCE 4 | B vs Esser; C vs Scholz; Te |
| P-14 | Does each quantity have the same value everywhere (main text vs SM)? | C-CONSISTENCY 1 | CS timing; fluence series; delay labels |
| P-15 | Can derived numbers be recomputed from given inputs? | C-CONSISTENCY 2 | Spot areas, N*, 65x, tau_c, densities |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 5, 6 |
| P-17 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 3, S2-S7 |
| P-18 | Number of independent samples stated, and what counts as one? | C-STATISTICS 1 | Two films |
| P-19 | Are analysis choices (which data shown, which fluences) disclosed? | C-STATISTICS 3 | Fluence series 12.5-50 uJ/cm2 |
| P-20 | Is the scatter consistent with the measurement noise; calculated curves marked? | C-STATISTICS 4 | Figs. 5e-f, S3, S6 |
| P-21 | Is thin-film interference handled with an optical model, film thickness measured? | T-OPTICAL-SPECTROSCOPY 1 | Sec. II C, III A |
| P-22 | Is the band-gap extraction procedure and the edge model (tails) stated and justified? | T-OPTICAL-SPECTROSCOPY 2 | CL model, Table I |
| P-23 | How was reflectance put on an absolute scale? | T-OPTICAL-SPECTROSCOPY 3 | Silver-mirror reference |
| P-24 | Ellipsometry: layer model, dispersion model, figure of merit, parameter uncertainties and correlations? | T-OPTICAL-SPECTROSCOPY 5 | Sec. II B, Fig. S1 |
| P-25 | When localization is inferred from a conductivity model, are the model and alternatives stated? | T-OPTICAL-SPECTROSCOPY 8 | Drude-Smith CS |
| P-26 | Excitation density: fluence, spot, repetition rate, absorbed fraction, density dependence shown? | T-ULTRAFAST 1 | Sec. II D; fluence series |
| P-27 | Heating, damage and sample stability checked? | T-ULTRAFAST 2 | Not described |
| P-28 | IRF, time zero, chirp and coherent artefacts treated? | T-ULTRAFAST 3 | Sub-ps claims |
| P-29 | Is the decay set by recombination, not diffusion or density dependence, when rate constants are reported? | T-ULTRAFAST 4 | B, C, tau_c |
| P-30 | How were transient features assigned, and was the imposed kinetic model tested? | T-ULTRAFAST 6 | Eqs. (4)-(8) |
| P-31 | Is the model's functional form justified and the number of free parameters matched to the data? | T-MODEL-FITTING 1 | eTTM + spectral functions |
| P-32 | Are parameter correlations reported; is each headline parameter determined on its own? | T-MODEL-FITTING 2 | B, C, dEg/dT, CS, CBF |
| P-33 | Which objective function and weights? | T-MODEL-FITTING 3 | "fit" not described |
| P-34 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Figs. 5e-f, S3, S6 |
| P-35 | When one model is preferred (both B and C, evolving CS), which test? | T-MODEL-FITTING 5 | E-group claims |
| P-36 | Fixed parameters and bounds stated, and effect of changing them shown? | T-MODEL-FITTING 6 | SM II, III |
| P-37 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Table II, dEg/dT |
| P-38 | Model convolved with IRF where times approach the resolution? | T-MODEL-FITTING 8 | Sub-ps cooling |
| P-39 | How many samples were made and measured; best or typical? | T-REPRODUCIBILITY 1 | Two films |
| P-40 | Independent preparations? | T-REPRODUCIBILITY 2 | Not stated |
| P-41 | Sample-to-sample variation related to measured properties? | T-REPRODUCIBILITY 3 | Thickness only |
| P-42 | Comparison with other laboratories: differences in conditions and uncertainties discussed? | T-REPRODUCIBILITY 6 | Esser, Scholz comparisons |
| P-43 | Growth conditions given (substrate temperature, pressure)? | T-THIN-FILM-GROWTH 1 | Sec. II A |
| P-44 | How was film thickness determined, and on the measured films? | T-THIN-FILM-GROWTH 2 | Sec. II A |
| P-45 | Is the signal from the film and not the substrate? | T-THIN-FILM-GROWTH 7 | Fused silica substrate |

Dropped as plainly not applicable: C-CONTROLS 2 (blinding; no such design choice in a spectroscopy-model study, noted only), C-STATISTICS 2 (no significance testing), T-OPTICAL-SPECTROSCOPY 4 (no reflectance-only KK analysis; KK used inside the CL model), 6 (isotropic amorphous film), 7 (no THz); T-ULTRAFAST 5, 7 (no photoluminescence); T-REPRODUCIBILITY 4 (folded into P-43), 5 (ageing; noted under P-27), 7 (no round robin); T-THIN-FILM-GROWTH 3-6, 8 (no RHEED, no stoichiometry, strain or epitaxial interface claims, no ALD).

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on 58 references with a DOI (DOIs found through Crossref bibliographic search; input and output kept in the run's scratch directory). Result: 56 matches, 2 reported mismatches (refs. [9] and [56]), both only because the record gives full given names ("Min Gu Kang", "Hiroshi Wada") where the paper gives initials; authors, title, venue and year agree, so both are treated as matches. No correction or retraction notice was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [21] Esser et al., PRB 41, 2879 (1990) | Comparison: earlier bimolecular coefficient B; framing of the "long-standing" disagreement | pp. 2, 8, 9 | matches | none found | high |
| [31] Esser et al., PRB 47, 3593 (1993) | Comparison (B value), tau_D, m* | pp. 2, 7, 9; SM IV | matches | none found | medium |
| [32] Esser et al., JAP 73, 1235 (1993) | Comparison (B value; delay range of Esser fits) | pp. 2, 7, 9 | matches | none found | high |
| [24] Scholz et al., ACS Appl. Electron. Mater. 1, 2396 (2019) | Comparison: third-order rate constant and its regime | pp. 2, 8, 9 | matches | none found | high |
| [36] Park and Han, JAP 65, 4456 (1989) | Benchmark for dEg/dT | pp. 2, 8 | matches | none found | high |
| [41] Ferlauto et al., JAP 92, 2424 (2002) | Basis of the CL dielectric model (Eg, Et, Eu) | pp. 3, 4 | matches | none found | medium |
| [60] Cocker et al., PRB 96, 205439 (2017) | Basis for CS in [-1, 0] | p. 7 | matches | none found | medium |
| [23] White et al., JAP 84, 4984 (1998) | Source of hot-carrier lifetime tau_ep ~ 0.3 ps (SM [2]) | p. 6; SM II A | matches | none found | medium |
| [47] Liu et al., PRB 112, 155301 (2025) | Source of Gep (polycrystalline Si) | SM II A | matches | none found | medium |
| [63] Lin et al., ACS Energy Lett. 9, 298 (2024) | Support for slow OP decay keeping Te elevated (perovskite work) | p. 9 | matches | none found | medium |
| [18] Hall et al., RSI 94, 043005 (2023) | Basis of the spectrometer | p. 4 | matches | none found | low |
| [44] Supplemental Material | Parameters and fits | throughout | ancillary file read | n/a | n/a |

Background, low priority, record matched: [1]-[8], [10]-[17], [19], [20], [22], [25]-[30], [33], [34], [37]-[40], [42], [45], [46], [48], [49], [51]-[59], [61]. Not checked (no DOI found or book/thesis/proceedings): [35] (IEEE PVSC 1990 proceedings), [43] (Springer book), [50] (PhD thesis), [62] (Handbook of Ellipsometry). Ref. [9] and [56]: see note above.

### Incomplete or placeholder citations

- [44] reads "See Supplemental Material at [URL will be inserted by publisher]" — a publisher placeholder; the material itself is on arXiv as an ancillary file.
- SM refs. [1]-[20] duplicate main-text refs. [45], [23], [47], [19], [46], [48]-[58], [31], [21], [32], [29]. Consistent.

### Relevant work not cited

None named. The review did not search for uncited work beyond what the references opened here show.
