# Phase 1: Checklist and reference triage

Run note: this agent had no tool for spawning sub-agents, so Part A was done in the main context, not by a card-selector sub-agent (SKILL.md allows a single-agent run). The whole review was run by one agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): steady-state and transient through-thickness heat transfer; Seebeck coefficient.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): two-terminal resistance and resistivity, forward/reverse polarity.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): sigmoidal and exponential fits whose parameters (τ, ΔT∞) carry the headline ratios; linear fit for the Seebeck coefficient.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): few specimens, one apparatus, remounting.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase identification of the layers.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): SEM-EDS maps assigning a ~300 nm Mo layer.

Techniques without a card: XRF composition of a layered specimen (minor; not a headline basis, no item added); Schottky-diode electrical characterization (current-voltage curves, rectification ratio) and the direction-reversal method for thermal rectification, which carry headline claims: ad hoc items P-31 to P-34 are added.

Items dropped as not applicable: T-THERMAL-TRANSPORT 3-8 (no 3ω, laser flash, Lorenz split, thermal Hall, transverse signal or zT); T-TRANSPORT 3-5 (no Hall or magnetoresistance); T-MODEL-FITTING 5 (no model comparison) and 8 (no instrument-response convolution claim); T-REPRODUCIBILITY-ACROSS-SAMPLES 5-7; T-XRD 3-7 (no intensity, lattice-parameter, size, refinement or phase-fraction claims); T-ANALYTICAL-EM 1, 2, 6-8; C-CONTROLS 2 (blinding not standard here).

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY 1 | "available ... upon request" |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | fits, averaging of trials, exclusions |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | specimen counts (3-5, four, five); 0.5 vs 0.46 mm; SD vs SE error bars |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | ρ from R, A, L; τ and ΔT∞ ratios; 20% bias figure |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2a Si(111) peak; Fig. 3 Mo layer; Fig. 6 "faster" |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4-6 vs S2 |
| P-7 | Control where the effect should be absent? | C-CONTROLS 1 | symmetric reference specimen flipped in the apparatus |
| P-8 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | contact resistance, heater/plate asymmetry, Joule heating, thermocouple offsets |
| P-9 | Evidence strength vs claim size | C-EVIDENCE 1 | "thermal rectification", "bias-tunable" |
| P-10 | Independent lines of evidence? | C-EVIDENCE 2 | transient and steady-state from the same runs |
| P-11 | Conclusions matched to results? | C-EVIDENCE 3 | title "bias-tunable"; "practical platforms" |
| P-12 | Values beyond established limits? | C-EVIDENCE 4 | τ vs Si diffusion time; S vs Si Seebeck; ρ vs doped Si |
| P-13 | Every processing step described? | C-PROCESSING 1 | averaging of trials before fitting; exclusions |
| P-14 | Unprocessed data shown? | C-PROCESSING 2 | only averaged curves |
| P-15 | Robustness to processing choices? | C-PROCESSING 3 | sigmoid vs other forms; fit range; extrapolated asymptotes |
| P-16 | Number of samples stated? | C-STATISTICS 1 | thermal specimens not counted |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | 0.85 ratios, 20%, Seebeck slope |
| P-18 | Analysis choices disclosed? | C-STATISTICS 3 | excluded runs |
| P-19 | Scatter fits the measurement? | C-STATISTICS 4 | remount-to-remount spread |
| P-20 | Uncertainty stated? | C-UNCERTAINTY 1 | τ, ΔT∞, S without uncertainty |
| P-21 | Uncertainty carried through? | C-UNCERTAINTY 2 | into ratios |
| P-22 | Calibration described? | C-UNCERTAINTY 3 | thermocouples; "calibration check" without specimen |
| P-23 | Heat flow through the sample determined; losses? | T-THERMAL-TRANSPORT 1 | Q not measured; air, quartz wool |
| P-24 | Seebeck: T and V at the same place, slope, contact checks | T-THERMAL-TRANSPORT 2 | voltage and thermocouples on Cu plates |
| P-25 | Terminal configuration; ohmic contacts | T-TRANSPORT 1 | two-terminal multimeter on a diode |
| P-26 | Geometry and conversion to resistivity | T-TRANSPORT 2 | ρ = RA/L on a junction device |
| P-27 | Excitation level stated and tested | T-TRANSPORT 6 | multimeter test current; forward bias current |
| P-28 | Model form justified; parameters matched to data | T-MODEL-FITTING 1 | logistic and exponential forms called "empirical" |
| P-29 | Parameter correlation; each parameter determined | T-MODEL-FITTING 2 | τ correlated with extrapolated Tmax |
| P-30 | Residuals shown; more than R² | T-MODEL-FITTING 4, 7 | only R² given; no parameter uncertainties |
| P-31 | Schottky rectification shown by I-V curves and rectification ratio at stated bias | ad hoc; benchmark: Pompidou et al. [24] (C-002) | Table 1 |
| P-32 | Direction-reversal thermal rectification: heat current measured in both directions, compared with a model built from component κ(T) | ad hoc; benchmark: Kobayashi et al. [7] (C-003), Tian et al. [8] (C-004) | Figs. 4-5 |
| P-33 | Is the specimen's own thermal resistance a measurable fraction of the measured resistance (contacts excluded)? | ad hoc; benchmark: Si κ from Hase et al. (C-001) | Figs. 4-5 |
| P-34 | Bias effect separated from Joule/Peltier heating, current stated, both polarities and directions measured | ad hoc; benchmark: Pompidou et al. [24] (C-002) applies current and measures interface TBC | Fig. 6 |
| P-35 | Number of specimens, which specimen was measured thermally, best vs typical | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | thermal data from "the specimen" |
| P-36 | Independent replicates vs repeats of one specimen | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | trials are remounts |
| P-37 | Characterization on the specimens showing the effect | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | XRD/SEM/XRF/electrical vs thermal specimen |
| P-38 | Preparation details (chip extraction from package) | T-REPRODUCIBILITY-ACROSS-SAMPLES 4 | commercial device |
| P-39 | All peaks assigned; reference entries | T-XRD 1 | Fig. 2 |
| P-40 | Absence-of-phase claims with detection limit | T-XRD 2 | "no secondary phases" |
| P-41 | Oriented/thin-film phases beyond 2θ/ω | T-XRD 8 | Al/Mo layers |
| P-42 | EDS quantification and detection limits | T-ANALYTICAL-EM 3 | XRF/EDS compositions |
| P-43 | Spatial origin of EDS signal vs feature size | T-ANALYTICAL-EM 5 | ~300 nm Mo layer at 15 kV |

P-32 and P-33 rest on sources opened in this run (C-002, C-003, C-004, C-001); P-31's further reference Sze [18] (a book, no identifier) was not opened.

## Part B: Reference triage

Record checks: crossref lookups and `scripts/verify_citations.py` on 25 references with DOIs found via Crossref (the paper gives no DOIs); [18] is a book, not checked. The script reported all 25 as matching on first author, year and title; a manual comparison of the full author lists, titles and numbers found the mismatches noted below.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Martin, Tritt, Uher, JAP 108, 121101 (2010) | basis of a method (Seebeck from slope of ΔV vs ΔT) | p. 10 | matches (doi:10.1063/1.3503505) | none found | high |
| [25] Krali et al., APL 102, 143102 (2013) | sole support: negative sign consistent with n-Si | p. 23 | mismatch: authors as cited are 12 names (Nirmalraj, Ababou-Girard, ..., Gotsmann); record lists E. Krali and Z. Durrani only (doi:10.1063/1.4800778) | erratum (doi:10.1063/1.4813109) | high |
| [24] Pompidou et al., JAP 139, 025302 (2026) | one of several supports: bias modulation of interfacial transport; coupling | pp. 3-4 | matches (doi:10.1063/5.0303997; arXiv:2602.16725) | none found | high |
| [4] Malik & Fobelets, J. Semicond. 43, 103101 (2022) | comparison: rectification magnitudes "comparable to those reported here" | p. 3 | matches | none found | medium |
| [7] Kobayashi et al., APL 95, 171905 (2009) | source of a number (1.43) | p. 3 | matches | none found | medium |
| [8] Tian et al., Sci. Rep. 2, 523 (2012) | source of a number (1.21) | p. 3 | mismatch: author list as cited omits G. Zhang (record has 10 authors) | none found | medium |
| [10] Shrestha et al., Nat. Commun. 11 (2020) | source of a number (~50%) | p. 3 | matches; article number 4346 missing from the citation | none found | medium |
| [14] Kanô et al., JAP 37, 2985 (1966) | Mo/Si forms a Schottky barrier | pp. 3-4 | matches | none found | medium |
| [22] Hamaoui et al., Sci. Rep. 8 (2018) | one of several supports: electronic contribution at M/SC interfaces | pp. 3-4 | mismatch: cited article number 14462, record 11352; cited co-authors (Adjizian, Renard, Gomès) differ from record (Horny, Hua, Zhu, Robillard, Fleming, Ban, Chirtoc) | none found | medium |
| [21] Fonash, Ashok, Singh, APL 39, 423 (1981) | Mo-Si Schottky literature | p. 3 | mismatch: record title ends "in silicon", cited "in molybdenum/silicon diodes" | none found | low |
| [18] Sze & Ng, Physics of Semiconductor Devices (2006) | Schottky bias dependence | p. 3 | not checked (book) | not checked | medium |

Background, low priority: [1], [2], [3], [5], [6], [9], [11], [12], [13], [15], [16], [19], [20], [23], [26]. Records match; [23] carries a publisher's note (doi:10.1063/5.0081631).

### Incomplete or placeholder citations

None in the text. [10] lacks its article number. No reference gives a DOI.

### Relevant work not cited

- Measured room-temperature Seebeck coefficients and conductivities of n-type Si single crystals versus carrier density, e.g. Hase et al., Sci. Rep. 13, 13463 (2023) (C-001). A reader would expect a comparison of -12 μV/K and of ρ ≈ 95 Ω m with such data, because the paper attributes both to the n-Si substrate.

## Reading list for Phase 4 (provisional, fixed in Phase 2)

[17], [25], [24] (high); [4] (main outside support for the comparison claim).
