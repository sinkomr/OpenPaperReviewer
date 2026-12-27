# Phase 1: Checklist and reference triage

Standard review; no user concerns. Run in a single agent (no sub-agent tool available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): Tc, critical/switching currents and critical fields are reported.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, RRR, I-V characteristics.
- `physics/condensed-matter/photoelectron-spectroscopy.md` (T-PHOTOELECTRON-SPECTROSCOPY): XPS surface and sputter-depth chemistry.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PE-ALD films, XRR thickness.
- `physics/condensed-matter/xrd.md` (T-XRD): GIXRD phase identification, crystallite size, texture.
- `physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): ρopt and Drude parameters from ellipsometry (reported from Ref. [23]).
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): KL fits, Tcfit extraction, Bc2 slope.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one chip per dose; claims rest on comparing samples.
- `physics/methods/vacuum-surfaces.md` (T-VACUUM-SURFACES): Ar+ sputtered surfaces, air exposure before XPS.
- `physics/plasma/low-temperature-plasmas.md` (T-LOW-TEMPERATURE-PLASMAS): rf O2 plasma used for materials processing.

Considered and not opened: `physics/methods/cryogenics-thermometry.md` (applies to measurements below ~4 K; here 4.2–13 K; the thermometry questions are covered by CL-SUPERCONDUCTIVITY item 4 and C-UNCERTAINTY item 3). No technique used in the paper lacks a card that matters to the headline, so no ad hoc items were written.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures/tables; no statement |
| P-2 | Is the analysis described well enough to repeat (KL fit, Tcfit, W-H, XPS normalization)? | C-AVAILABILITY 2 | Sec. III.B.2, II.B.1 |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Abstract vs Tables I, II, text |
| P-4 | Can derived numbers be recomputed from the values given (Jsw, Jdep, η, ξ, λ, D, percentages)? | C-CONSISTENCY 2 | Tables I, II; Eqs. 1–3, A1 |
| P-5 | Do figures show what the text says (Fig. 1 peaks, Fig. 2 intensities, Fig. 3 endpoints)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-6 | Is there a comparison where the effect should be absent (untreated replicate, chip-to-chip baseline)? | C-CONTROLS 1 | A_0s only reference; no replicate |
| P-7 | Are ordinary alternatives to the near-Tc oxygen signature tested by measurement (thermometry offsets between cooldowns, chip-to-chip variation, etch differences)? | C-CONTROLS 3 | Sec. IV.C |
| P-8 | Is each conclusion in abstract/conclusion matched to a body result and not stated more strongly? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-9 | Does more than one independent measurement support each headline? | C-EVIDENCE 2 | Surface-only oxidation (XPS + XRR + ellipsometry); near-Tc signature (Isw only) |
| P-10 | Is each step from raw to plotted data described (GIXRD baseline and smoothing; XPS background and normalization; Isw selection)? | C-PROCESSING 1 | Figs. 1–3 |
| P-11 | Do features survive changes in processing choices (Tcfit window, max-of-two Isw, ρopt vs ρdc)? | C-PROCESSING 3 | Sec. III.B.2 |
| P-12 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | One chip per dose; one XPS pair |
| P-13 | Are effects stated with uncertainties (Tc differences, Jsw differences, endpoint shifts)? | C-STATISTICS 2, C-UNCERTAINTY 1 | Tables I, II; Fig. 3 |
| P-14 | Is the scatter consistent with the measurement (Tc spread 0.42 K vs 0.01 K accuracy; Tcfit offsets 0.6–1.6 K)? | C-STATISTICS 4 | Table I, Sec. III.B.2 |
| P-15 | Are analysis choices disclosed (data exclusions < 1 µA, max of two sweeps)? | C-STATISTICS 3 | Sec. III.B.2 |
| P-16 | Are uncertainties propagated into Jdep, η, ξ, λ (β0, D, ρopt, thickness)? | C-UNCERTAINTY 2 | Table II |
| P-17 | Is thermometer calibration and placement described for R(T) and Isw(T)? | C-UNCERTAINTY 3 | Sec. II.B.2 |
| P-18 | Which criterion defines each Tc, and do the transitions seen by different probes (R(T) vs Isw(T)) agree? | CL-SUPERCONDUCTIVITY 4 | Table I vs Fig. 3(a), Tcfit |
| P-19 | Is zero resistance shown within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | R(T) curves not shown |
| P-20 | Are criteria for critical current/critical field stated; does the transition move with field? | CL-SUPERCONDUCTIVITY 5 | Isw definition; Appendix A |
| P-21 | How was resistance converted to resistivity, with which thickness of the conducting layer? | T-TRANSPORT 2 | Table I ρdc |
| P-22 | Excitation level and heating: does the result depend on bias current; is self-heating in hysteretic I-V considered? | T-TRANSPORT 6 | R(T) at 300 nA; Isw sweeps |
| P-23 | Is the energy scale calibrated and binding-energy referencing stated? | T-PHOTOELECTRON-SPECTROSCOPY 2 | Fig. 2 (NbN 204.1 eV used as reference) |
| P-24 | Is peak fitting physically constrained, or are assignments made without fitting? | T-PHOTOELECTRON-SPECTROSCOPY 3 | Fig. 2 (no fits shown) |
| P-25 | On what basis is each chemical state assigned? | T-PHOTOELECTRON-SPECTROSCOPY 4 | Nb–C, oxynitride, N–O |
| P-26 | How was composition quantified? | T-PHOTOELECTRON-SPECTROSCOPY 5 | "same oxygen content", "same nitrogen content" |
| P-27 | Is information depth related to the claim; are sputter artefacts excluded for a bulk claim? | T-PHOTOELECTRON-SPECTROSCOPY 6, T-VACUUM-SURFACES 7 | "bulk chemically identical" |
| P-28 | Sample history: air exposure and transfer before XPS; survey spectrum shown? | T-PHOTOELECTRON-SPECTROSCOPY 7, T-VACUUM-SURFACES 5 | XPS duplicate pair |
| P-29 | Ar+ sputter recipe and depth calibration given? | T-VACUUM-SURFACES 4 | 15 min, ~5 nm |
| P-30 | How was thickness determined, with what uncertainty? | T-THIN-FILM-GROWTH 2 | XRR from [23] |
| P-31 | Is film composition measured on the film by a suitable method? | T-THIN-FILM-GROWTH 4 | XPS only, not quantified |
| P-32 | Is the measured signal from the film and not the substrate/buffer (XPS pair on a different substrate)? | T-THIN-FILM-GROWTH 7 | XPS pair on HF-Si vs Al2O3/Si |
| P-33 | Are all peaks assigned and relative intensities compared with a reference pattern? | T-XRD 1 | Fig. 1 |
| P-34 | How much amorphous/crystalline secondary phase could go undetected? | T-XRD 2 | "no secondary phase" |
| P-35 | Was preferred orientation inferred from relative intensities tested or controlled? | T-XRD 3 | "(111) most intense ... preferred orientation" |
| P-36 | Was instrumental broadening removed for crystallite size; how were size and strain separated? | T-XRD 5 | W-H size-only, one reflection |
| P-37 | Is a thin-film phase/texture claim supported by more than one scan geometry? | T-XRD 8 | GIXRD only |
| P-38 | Ellipsometry model, fit quality and uncertainties of ρopt? | T-OPTICAL-SPECTROSCOPY 5, 8 | ρopt, N, µ from [23] |
| P-39 | Is the fit model justified and are fixed parameters (Tcfit, β0, D) varied to show robustness? | T-MODEL-FITTING 1, 6 | Eqs. 1–3 |
| P-40 | Are residuals shown; is fit quality judged by more than R²? | T-MODEL-FITTING 4 | Fig. 3(a) |
| P-41 | How were fitted uncertainties obtained (Tcfit, Jsw(0), "extrapolation uncertainty")? | T-MODEL-FITTING 7 | Sec. III.B.2 |
| P-42 | Is model preference (KL vs alternatives) tested? | T-MODEL-FITTING 5 | "follows KL" |
| P-43 | How many samples were made/measured; is the result typical? | T-REPRODUCIBILITY 1 | n = 1 per dose |
| P-44 | Are replicates independent preparations (same deposition run for all four chips)? | T-REPRODUCIBILITY 2 | Sec. II.A |
| P-45 | Is spread between samples related to measured properties (etch time, thickness)? | T-REPRODUCIBILITY 3 | B_20s outlier |
| P-46 | Is the time between preparation and measurement and storage stated (ageing)? | T-REPRODUCIBILITY 5 | Not stated |
| P-47 | When agreeing with values elsewhere (η vs [37]), is the comparison like for like? | T-REPRODUCIBILITY 6 | Sec. IV.C |
| P-48 | Power delivered, sample temperature during plasma, and chamber wall condition reported? | T-LOW-TEMPERATURE-PLASMAS 1, 3, 6 | Sec. II.A (50 W rf only) |

Dropped as not applicable: C-CONSISTENCY 4 (no duplicated-panel concern), C-CONTROLS 2 (blinding not usual here; noted only), C-EVIDENCE 1 and 4 (no tier-3 claims; no values beyond limits), C-PROCESSING 2 (raw data not shown; folded into P-10), CL-SUPERCONDUCTIVITY 2, 3, 6 (no claim of new superconductivity), T-TRANSPORT 1, 3, 4, 5 (four-point stated; no Hall data), T-PHOTOELECTRON 1, 8 (conducting films; no UPS), T-THIN-FILM-GROWTH 1, 3, 5, 6, 8 (growth recipe from established process; no strain, RHEED or interface claims; ALD saturation not claimed here), T-XRD 4, 6, 7, T-OPTICAL 1–4, 6, 7, T-MODEL-FITTING 2, 3, 8, T-REPRODUCIBILITY 4, 7, T-VACUUM-SURFACES 1–3, 6, 8, T-LOW-TEMPERATURE-PLASMAS 2, 4, 5, 7, 8.

## Part B: Reference triage

Record checks: DOIs found by Crossref bibliographic search and checked with `scripts/verify_citations.py` (46 references with an identifier; all 46 "matches"). Refs [23] (unpublished), [25] (handbook, no DOI) and [37] (PhD thesis) have no identifier and were not checked by script.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Teke et al. (2026) unpublished | Source of numbers: XRR thicknesses, ρopt, N, µ, 4.9 eV band, pre-treatment ellipsometry; basis of thickness-saturation and surface-only arguments | Secs. I, II.B.1, III.A.1, III.B.1, IV.A, IV.B; Table I | not found (unpublished, no identifier) | none known | high (cannot be read) |
| [32] Clem & Kogan, PRB 86, 174521 (2012) | Theoretical basis: Eq. (3) prefactor 0.74 and KL saturation 0.386 | Sec. III.B.2, Fig. 3 caption | matches | none | high |
| [35] Kupriyanov & Lukichev (1980) | Theoretical basis of the Jsw(T) form | Sec. III.B.2 | matches (doi:10.1063/10.0030039) | none | high |
| [36] Charaev et al., PRB 96, 184517 (2017) | Basis of method (closed-form KL, D formula), comparison (η ~ 1/2, D = 0.56), proximity-layer model (twice resistivity) | Secs. III.B.2, IV.C, App. A | matches | none | high |
| [37] Knehr, PhD thesis KIT (2022/2023) | Comparison/benchmark: η width dependence (0.55 at 100 nm to 0.2 at 10 µm; 0.43 at 500 nm) | Sec. IV.C; abstract | not checked (no DOI/arXiv) | not checked | high |
| [38] Hortensius et al., APL 100, 182602 (2012) | Sole support that a Tcfit–resistive Tc offset is comparable to one reported in NbTiN | Sec. III.B.2 | matches | none | high |
| [33] Bolle et al., PRB 114, 144505 (2026) | Source of number β0 = 2.0 | Sec. III.B.2 | matches | none | high |
| [21] Tyan & Lue, JAP 75, 325 (1994) | Source of number for the 0.06 K Tc-shift estimate; RRR definition; grain-boundary transport | Secs. I, III.B.1, IV.B, IV.C | matches | none | high |
| [11] Darlinski & Halbritter, SIA 10, 223 (1987) | Main support for oxidation pathway, oxide thicknesses (0.4 nm, >3 nm), grain-boundary dielectrics | Secs. I, III.A.2, IV.A, IV.B | matches | none | high |
| [40] Ermolieff et al., Appl. Surf. Sci. 21, 65 (1985) | Comparison: oxide thicknesses 2 nm / 3 nm / >8 nm | Sec. IV.A | matches | none | medium |
| [31] Cirillo et al., PRB 75, 174510 (2007) | Basis of method (reduced representation) | Sec. III.B.2, Fig. 3 | matches | none | medium |
| [24] de Gennes RMP 36, 225 (1964); [48] Fominov & Feigel'man PRB 63, 094518 (2001) | Theoretical basis of proximity interpretation | Secs. I, IV.C | matches | none | medium |
| [46] Henrich et al., PRB 86, 144504 (2012) | Support for vortex-entry/constriction argument | Sec. IV.C | matches | none | medium |
| [8] Knehr et al. SUST 32, 125007 (2019); [34] Lorenz et al. SUST 39, 065011 (2026) | Comparison values β0 = 2.05, 2.14 | Sec. III.B.2 | matches | none | medium |
| [10] Semenov et al. PRB 80, 054510 (2009) | Source of numbers: native oxide 0.5–1 nm; D = 0.51–0.66 cm²/s | Sec. I, App. A | matches | none | medium |
| [12] Jouve et al.; [26] Lubenchenko et al.; [27] Ziegler et al. IEEE TASC 27, 7501307 (2017); [47] Ermolieff & Bernard | XPS assignments, sputter artefacts, carbide origin | Secs. III.A.2, IV.A | matches | none | medium |
| [49] Helfand & Werthamer PRB 147, 288 (1966) | Basis of method (Bc2(0) = 0.69 Tc slope) | App. A | matches | none | medium |
| [44] Anderson (1959) | Theoretical basis (Anderson theorem) | Sec. IV.B | matches | none | low (textbook result) |
| [14] Henry et al., IEEE TASC 27, 1100505 (2017) | Background (oxygen penetration in sputtered NbN) | Sec. I, I (bulk disorder) | matches | A correction notice exists: "Corrections to 'Degradation of Superconducting Nb/NbN Films by Atmospheric Oxidation'" (doi:10.1109/tasc.2017.2698538); only its record was seen | low |

Background, low priority, records checked and matching: [1]–[7], [9], [13], [15]–[20], [22], [28]–[30], [39], [41]–[43], [45]. [25] (Moulder handbook) not checked (no identifier). [14] carries a correction notice (above).

### Incomplete or placeholder citations

- [23] "M. Teke et al. (2026), (unpublished)" carries numbers and analysis central to the paper (thickness, ρopt, Drude parameters) and cannot be consulted.
- [37] is a thesis without DOI; the specific page or figure for the 0.55/0.2/0.43 values is not given.
- Sec. II.B.2 says the "measurement setup determines Tc with an accuracy of approximately 0.01 K" without a calibration reference.

### Relevant work not cited

None named with confidence; no additional source was added.
