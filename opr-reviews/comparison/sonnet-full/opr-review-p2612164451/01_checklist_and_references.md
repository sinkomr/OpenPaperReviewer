# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core cards (all): `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md` (under `references/checklists/`).

Technique and claim cards selected (their `applies_when` lines matched the methods and claims in `00_extraction.md`):

- `physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, Hall effect and magnetoresistance, carrier density and mobility.
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): weak antilocalization fits (item 4 only).
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): pulsed laser deposition, strain, substrate contribution.
- `physics/condensed-matter/photoelectron-spectroscopy.md` (T-PHOTOELECTRON-SPECTROSCOPY): Ta 4f XPS and oxidation state.
- `physics/condensed-matter/xrd.md` (T-XRD): thin-film epitaxy, lattice parameters, strain.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): HLN and three-carrier fits.

Cards considered and not used: `condensed-matter/scanning-probe-microscopy.md` (AFM is used only for roughness; no AFM-based claim rests on it), `condensed-matter/electron-microscopy.md` and `analytical-electron-microscopy.md` (the paper reports FESEM but shows no image or claim from it), `condensed-matter/quantum-oscillations.md` (no oscillations), `physics/methods/cryogenics-thermometry.md` (nothing below 2 K), `physics/methods/sample-environment.md` (no hysteresis or field-cooled claim). Items dropped from used cards: T-QUANTUM-TRANSPORT items 1-3 and 5-7 (no plateaus, interference oscillations, nonlocal, dot or noise data); T-THIN-FILM-GROWTH items 3 (no RHEED) and 8 (not ALD); T-PHOTOELECTRON-SPECTROSCOPY item 8 (no work-function claim); T-XRD items 3, 5, 6, 7 (no relative-intensity, size-broadening, refinement or phase-fraction claim); T-MODEL-FITTING item 8 (no resolution-limited widths).

Techniques used in the paper with no card: none that matters to a headline (SEM/FESEM is mentioned in Methods only). No user concerns (standard review). No ad hoc items were needed.

### Items

| Item | Question (short) | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is analysis described well enough to repeat (HLN fit, three-carrier fit)? | C-AVAILABILITY 2 | Sec. III.B, Eq. 2-4 |
| P-3 | Does each reported quantity carry an uncertainty and a stated origin (Ta4+ %, mobility, alpha_R, l_phi, l_so)? | C-UNCERTAINTY 1 | Sec. III.A-B, Figs. 2, 5, 6 |
| P-4 | Are uncertainties carried through to derived quantities (alpha_R, n_2DEG, mu_2DEG)? | C-UNCERTAINTY 2 | Sec. III.B |
| P-5 | Is calibration of instruments (field, temperature, XRD scale, XPS scale) described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a comparison in which the claimed effect should be absent (bare substrate, insulating substrate)? | C-CONTROLS 1 | Sec. III.B |
| P-7 | Were steps taken against expectation effects (fit choices fixed in advance)? | C-CONTROLS 2 | Sec. III.B |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | H2, H4 |
| P-9 | Is every processing step described (symmetrization, sigma conversion, thickness used)? | C-PROCESSING 1 | Sec. III.B |
| P-10 | Is unprocessed data shown alongside processed (raw Rxy, rho_xy, rho_xx)? | C-PROCESSING 2 | Figs. 5-6 |
| P-11 | Do the features survive changes to fit choices (fixed parameters, fit range)? | C-PROCESSING 3 | Sec. III.B |
| P-12 | Number of independent samples per result stated? | C-STATISTICS 1 | Figs. 4-6 |
| P-13 | Effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | Sec. III.B |
| P-14 | Analysis choices disclosed or fixed in advance (which films, representative data)? | C-STATISTICS 3 | Figs. 4-6, S8-S9 |
| P-15 | Scatter in data consistent with the stated measurement? | C-STATISTICS 4 | Figs. 5, 6 |
| P-16 | Is evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H2, H4, H5, H7 |
| P-17 | More than one independent line of evidence for each headline claim? | C-EVIDENCE 2 | H2, H4 |
| P-18 | Does each conclusion match a specific result stated no more strongly than it? | C-EVIDENCE 3 | Abstract, Sec. IV |
| P-19 | Any value beyond established limits or best reported values (alpha ~1e6, Delta sigma, mobility)? | C-EVIDENCE 4 | Eq. 2 text, Fig. 5a |
| P-20 | Same quantity, same value, same units everywhere? | C-CONSISTENCY 1 | text vs captions vs Table S1 |
| P-21 | Can quoted derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | alpha_R, n, mu, strain |
| P-22 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 6d, S4b |
| P-23 | Separate measurements show different data? | C-CONSISTENCY 4 | Figs. 5, S8 |
| P-24 | Contacts and terminal configuration stated, ohmic shown? | T-TRANSPORT 1 | Sec. II |
| P-25 | Geometry factor, thickness used for resistivity, and validity of the formula? | T-TRANSPORT 2 | Sec. II, Fig. 3 |
| P-26 | Hall offsets removed and raw transverse signal shown? | T-TRANSPORT 3 | Sec. III.B |
| P-27 | Model used for Hall data; single-carrier assumption tested; longitudinal and Hall data used together? | T-TRANSPORT 4 | Figs. 6, S9, Eq. 3-4 |
| P-28 | Current distribution and homogeneity for very high-mobility, large-MR samples? | T-TRANSPORT 5 | Fig. 4 |
| P-29 | Excitation level, heating, thermoelectric offsets? | T-TRANSPORT 6 | Sec. II |
| P-30 | WAL formula, regime of validity (dimensionality, diffusive, field range), free parameters, interpretation of prefactor and l_phi, alternatives? | T-QUANTUM-TRANSPORT 4 | Eq. 2, Fig. 5 |
| P-31 | Growth conditions sufficient to repeat (temperature measurement, rate, fluence)? | T-THIN-FILM-GROWTH 1 | Sec. II |
| P-32 | Thickness calibration measured on the films reported? | T-THIN-FILM-GROWTH 2 | Sec. II, Fig. 1b |
| P-33 | Composition (oxygen content) measured on the film or assumed? | T-THIN-FILM-GROWTH 4 | Fig. 2, S6 |
| P-34 | Strain state measured in-plane and out-of-plane for the films relied on? | T-THIN-FILM-GROWTH 5 | Fig. 1e, S4 |
| P-35 | Interface abruptness and interdiffusion shown where an interface claim is made? | T-THIN-FILM-GROWTH 6 | H2, H4 |
| P-36 | Substrate contribution excluded by bare substrate taken through the same heating/atmosphere? | T-THIN-FILM-GROWTH 7 | H2, H6 |
| P-37 | Charge compensation and charging handled in XPS? | T-PHOTOELECTRON-SPECTROSCOPY 1 | Sec. III.A |
| P-38 | Energy-scale calibration and referencing (C 1s)? | T-PHOTOELECTRON-SPECTROSCOPY 2 | Sec. III.A |
| P-39 | Peak fits physically constrained and shown with residuals? | T-PHOTOELECTRON-SPECTROSCOPY 3 | Fig. 2 |
| P-40 | Basis of Ta4+ assignment (references on same instrument)? | T-PHOTOELECTRON-SPECTROSCOPY 4 | Fig. 2 |
| P-41 | Quantification of Ta4+ fraction (sensitivity factors, homogeneity in sampling depth)? | T-PHOTOELECTRON-SPECTROSCOPY 5 | Fig. 2d |
| P-42 | Information depth related to a bulk or buried-layer claim? | T-PHOTOELECTRON-SPECTROSCOPY 6 | Fig. 2, H8 |
| P-43 | Sample history, contamination, beam damage? | T-PHOTOELECTRON-SPECTROSCOPY 7 | Fig. S6 |
| P-44 | Every XRD peak assigned and phase absence stated with detection limit? | T-XRD 1, 2 | Fig. 1a, S3 |
| P-45 | Angular scale calibrated for lattice-parameter and strain claims? | T-XRD 4 | Fig. 1, S4 |
| P-46 | Epitaxy supported by more than a symmetric scan (phi, RSM, on which films)? | T-XRD 8 | Fig. 1d-e |
| P-47 | Model form, number of components and parameter count justified? | T-MODEL-FITTING 1 | Eq. 2-4 |
| P-48 | Parameter correlations reported and each key parameter determined on its own? | T-MODEL-FITTING 2 | Figs. 5b-c, 6 |
| P-49 | Weighting and error model stated? | T-MODEL-FITTING 3 | Sec. III.B |
| P-50 | Residuals shown across the fit range? | T-MODEL-FITTING 4 | Figs. 5a, 6a, S8 |
| P-51 | Comparison of alternative models where one is preferred (HLN vs ILP, two- vs three-carrier)? | T-MODEL-FITTING 5 | Sec. III.B |
| P-52 | Fixed and bounded parameters, and the effect of changing them? | T-MODEL-FITTING 6 | Eq. 4 text |
| P-53 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Figs. 5, 6 |

Total: 53 items. The full wording of each question is in the card named in the Source column.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 23 references (the DOIs printed in the paper's reference list, plus DOIs I found in Crossref for [30], [60] and [62], which are printed without one); output saved in the work folder. Result: 23 matches, 0 mismatches, 0 not found. The only notice found is an erratum (Nature 2006) on [31]; it is a corrigendum to the Ohtomo and Hwang paper (title only was read; its content was not opened). Reference [45] (Hikami, Larkin, Nagaoka) was matched by title, author, year and journal in Crossref (doi:10.1143/PTP.63.707) but not opened. References [1], [2], [5], [6], [7], [9]-[12], [16]-[18], [21]-[24], [26], [27], [32]-[36], [38]-[40], [44], [46]-[57], [61], [64] were not checked (no DOI, or background only).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] (= [37], duplicate entry) | basis of method (three-carrier model), source of numbers (RRR, band alignment, 2DEG), comparison; sole support for "STA/STO generates a high-mobility 2DEG" | Intro p. 2; III.B (Hall fit; "ohmic junction") | matches | none found | high |
| [30] | comparison/benchmark (alpha_R of STA and SNO; critical thickness ~80 nm; rocking-curve quality); only prior STA Rashba study | Intro; III.A; III.B | matches (DOI found by search; not in the paper's list) | none found | high |
| [59] | basis of method and comparison (alpha_R in SrNbO3) | III.B | matches | none found | high |
| [31] | comparison (mobility of LAO/STO) | III.B end; Intro | matches | erratum (2006) on record | high |
| [43] | comparison (MR magnitude "consistent with ... values previously reported") | III.B MR text | matches | none found | high |
| [29] | comparison (STA/KTO mobility, carrier density) and background | III.B | matches | none found | high |
| [45] HLN 1980 | theoretical basis of the WAL fit | Eq. 2 | matches by title, author, year, venue (Crossref); not opened | none found | medium (formula is standard; its validity regime is the issue) |
| [58] Lee and Ramakrishnan | theoretical basis (l_phi ~ T^-p, e-e dephasing) | III.B | matches | none found | medium |
| [56] Caviglia | comparison (LAO/STO B_SO, B_phi ranges) | III.B | matches | none found | medium |
| [60] Vurgaftman, [61] | basis of method (multi-carrier fitting) | III.B | [60] matches | none found | medium |
| [62] Reagor and Butko, [63], [64] | source of numbers (mu_STO, n_STO) | III.B | [62], [63] match | none found | medium |
| [65] Fujioka | comparison (mobility in 5d oxides) | III.B | matches | none found | low |
| [41] Oka, [42] Coulter | comparison (T^2 coefficient) | III.B | match | none found | low |

Background references with matching records: [3], [4], [8], [13], [14], [15], [19], [20], [25] (a self-citation, [25] matches), [41], [42], [65]. None has a notice. [28] and [37] are the same entry, cited for different roles.

### Incomplete or placeholder citations

None of the "[ref]" kind. Reference entries [28] and [37] are duplicates. Reference [30] is cited as reporting the isostructural SrNbO3 ("comparable to the αR = 1.0 × 10−12 eV·m reported for ... SrNbO3 [30, 59]"), but [30] is a paper on SrTaO3 (title: "Large Rashba spin-orbit coupling in metallic SrTaO3 thin films"). Reference [44] (Kohler 1938) and [45] are cited for formulas only.

### Relevant uncited work

None that can be named as a specific source with confidence beyond what the paper cites. The cited reference [28] is the closest prior work and contains the same STA/STO three-carrier analysis (see Phase 4).

### Reading list for Phase 4

[28]/[37], [30], [59], [31], [43], [29]. Full text was reached for [28] (arXiv:2110.12032) and [59] (arXiv:2209.09730); only abstracts for [30], [31], [43], [29] (publisher paywalls or blocked host).
