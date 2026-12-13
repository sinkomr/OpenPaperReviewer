# Phase 1: Checklist and reference triage

Done in the main agent (short paper; no sub-agent tool available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper claims superconducting films from a resistance drop.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered films; thickness, composition, interface.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification, texture, epitaxy from XRD.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): structure and stacking claims from STEM.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity data.
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): the paper asserts the stoichiometry.
- `physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): structure assigned from images, fields of view chosen.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results apparently from one film.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): Tc below 1 K.

Techniques without a card: X-ray reflectivity fitting (minor; covered by core/processing and model fitting is not central); AFM roughness (scanning-probe card not opened: roughness is not load-bearing). No ad hoc items were needed beyond those listed, since the cards cover the headline techniques.

Dropped card items: T-XRD 5 (no size/strain from widths), 6 (no refinement), 7 (no phase fractions); T-THIN-FILM-GROWTH 3 (no in situ monitoring), 8 (not ALD); T-ELECTRON-MICROSCOPY 4 (no SAED/CBED), 6 (no SEM); T-TRANSPORT 3, 4 (no Hall), 5 (no MR); T-COMPOSITION-ANALYSIS 2–5, 7 (no analysis performed to assess); T-IMAGE-ANALYSIS 6, 8 (no segmentation or ML); T-CRYOGENICS-THERMOMETRY 3, 6 (no device electron temperature, no field); T-REPRODUCIBILITY 7 (no round robin); C-CONTROLS 2 (blinding not applicable to this kind of study).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (XRR fit, image assignment) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 1d, Fig. 3 |
| P-3 | Same quantity, same value everywhere (Tc, labels, captions)? | C-CONSISTENCY 1 | abstract, p. 4, p. 7, Fig. 1f |
| P-4 | Can derived numbers be recomputed (b from peaks, ΔTc, thickness from fringes)? | C-CONSISTENCY 2 | Fig. 1b, 1d, 1f |
| P-5 | Does each figure show what the text says, with usable axes and labels? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-6 | Is there a comparison where the effect should be absent (e.g. bare MgO through same thermal cycle; Cmcm reference region)? | C-CONTROLS 1 | transport, TEM |
| P-7 | Is every ordinary alternative tested by a measurement (impurity superconductivity; twin overlap or mistilt in TEM)? | C-CONTROLS 3 | C-02, E-01 |
| P-8 | Is evidence matched to claim size? | C-EVIDENCE 1 | E-01, E-03 |
| P-9 | More than one independent kind of measurement per headline? | C-EVIDENCE 2 | C-02, E-01 |
| P-10 | Do abstract and summary conclusions match body results in strength? | C-EVIDENCE 3 | abstract, p. 8 |
| P-11 | Any values beyond established limits? | C-EVIDENCE 4 | Tc, ρ |
| P-12 | Processing steps described (background, filtering of images, fitting)? | C-PROCESSING 1 | Fig. 1d, Figs. 2–3 |
| P-13 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 2–3 |
| P-14 | Features robust to processing choices? | C-PROCESSING 3 | Fig. 3 |
| P-15 | Number of samples and what counts as one stated? | C-STATISTICS 1 | all |
| P-16 | Effect sizes with uncertainties? | C-STATISTICS 2 | Tc, FWHM, thickness |
| P-17 | Choice of representative data disclosed? | C-STATISTICS 3 | Fig. 3b "representative" |
| P-18 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 1f |
| P-19 | Uncertainty stated for each quantity? | C-UNCERTAINTY 1 | Tc, ΔTc, FWHM, t, σ |
| P-20 | Uncertainties propagated? | C-UNCERTAINTY 2 | ρ from R |
| P-21 | Instrument calibration described? | C-UNCERTAINTY 3 | XRD, thermometry, TEM scale |
| P-22 | Zero resistance within stated resolution, four terminals? | CL-SUPERCONDUCTIVITY 1 | Fig. 1f |
| P-23 | Diamagnetic shielding shown? | CL-SUPERCONDUCTIVITY 2 | none shown |
| P-24 | Bulk thermodynamic signature? | CL-SUPERCONDUCTIVITY 3 | none shown |
| P-25 | Tc criterion stated; probes agree? | CL-SUPERCONDUCTIVITY 4 | p. 4, p. 7 |
| P-26 | Transition shifts in field; Hc2 criterion? | CL-SUPERCONDUCTIVITY 5 | none shown |
| P-27 | Shown that the claimed phase, not an impurity, superconducts? | CL-SUPERCONDUCTIVITY 6 | C-02 |
| P-28 | Growth conditions sufficient to repeat? | T-THIN-FILM-GROWTH 1 | p. 3 |
| P-29 | Thickness measured on the reported films? | T-THIN-FILM-GROWTH 2 | Fig. 1d |
| P-30 | Composition measured on the film? | T-THIN-FILM-GROWTH 4; T-COMPOSITION-ANALYSIS 1 | B-01 |
| P-31 | Strain state measured? | T-THIN-FILM-GROWTH 5 | Fig. 1b |
| P-32 | Interface abruptness / interdiffusion measured? | T-THIN-FILM-GROWTH 6 | Fig. 2b |
| P-33 | Signal from film not substrate (bare MgO control)? | T-THIN-FILM-GROWTH 7 | transport |
| P-34 | Every peak assigned and reference pattern accounted for? | T-XRD 1 | Fig. 1b |
| P-35 | Detection limit for undetected phases stated? | T-XRD 2 | "No diffraction peaks from secondary crystalline phases" |
| P-36 | Relative intensities used? preferred orientation controlled? | T-XRD 3 | Fig. 1b |
| P-37 | Angular calibration for lattice parameters? | T-XRD 4 | Fig. 1b |
| P-38 | Thin-film phase/epitaxy claims supported by more than symmetric scan? | T-XRD 8 | Fig. 1c |
| P-39 | TEM specimen preparation described, artefacts excluded? | T-ELECTRON-MICROSCOPY 1 | Figs. 2–3 |
| P-40 | Electron dose reported, beam-induced change excluded? | T-ELECTRON-MICROSCOPY 2 | Figs. 2–3 |
| P-41 | Imaging conditions given and images compared with simulations of proposed structure and alternatives? | T-ELECTRON-MICROSCOPY 3 | E-01, E-02 |
| P-42 | How much of the sample was examined, how regions chosen? | T-ELECTRON-MICROSCOPY 5; T-IMAGE-ANALYSIS 7 | E-03 |
| P-43 | Terminal configuration and contacts? | T-TRANSPORT 1 | Fig. 1f |
| P-44 | Geometry and conversion to resistivity? | T-TRANSPORT 2 | Fig. 1f |
| P-45 | Excitation level, heating? | T-TRANSPORT 6 | Fig. 1f |
| P-46 | Sampled volume of any composition measurement? | T-COMPOSITION-ANALYSIS 6 | B-01 |
| P-47 | Image background/detector correction? | T-IMAGE-ANALYSIS 1 | Figs. 2–3 |
| P-48 | Linear range, original files? | T-IMAGE-ANALYSIS 2 | Figs. 2–3 |
| P-49 | Pixel calibration / scale bar calibration? | T-IMAGE-ANALYSIS 3 | Figs. 2–3 |
| P-50 | Scan distortion and drift in STEM? | T-IMAGE-ANALYSIS 4 | Fig. 3b |
| P-51 | Filtering or denoising of images shown? | T-IMAGE-ANALYSIS 5 | Figs. 2–3 |
| P-52 | Yield, best vs typical specimen? | T-REPRODUCIBILITY 1 | all |
| P-53 | Independent preparations? | T-REPRODUCIBILITY 2 | all |
| P-54 | Variation related to measured properties? | T-REPRODUCIBILITY 3 | Tc |
| P-55 | Preparation details for another lab? | T-REPRODUCIBILITY 4 | p. 3 |
| P-56 | Ageing, storage, air exposure? | T-REPRODUCIBILITY 5 | all |
| P-57 | Comparison with other labs' values (bulk Tc, ΔTc) against spread? | T-REPRODUCIBILITY 6 | C-03, C-04 |
| P-58 | Thermometer and calibration below 1 K? | T-CRYOGENICS 1 | Fig. 1f |
| P-59 | Sample at thermometer temperature? | T-CRYOGENICS 2 | Fig. 1f |
| P-60 | Thermometer self-heating? | T-CRYOGENICS 4 | Fig. 1f |
| P-61 | RF heating / wiring filtering? | T-CRYOGENICS 5 | Fig. 1f |
| P-62 | Settling time? | T-CRYOGENICS 7 | Fig. 1f |

## Part B: Reference triage

`scripts/verify_citations.py` was run on refs [1]–[11] (all with DOIs): 11 matches, no correction or retraction reported. Ref. [12] has no identifier; Crossref and arXiv searches (author + LaNiGa2 + NQR) found no record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Badger et al., Commun. Phys. 5, 22 (2022) | theoretical and structural basis: Cmcm assignment by SCXRD, nonsymmorphic band degeneracies, lattice parameters, bulk Tc | p. 2, 3, 4, 6 | matches | none found | high |
| [6] Quan, Taufour, Pickett, PRB 105, 064517 (2022) | theoretical basis (Dirac lines/loop); source of the 12.7 meV/atom energy difference | p. 2, 6, 7 | matches | none found | high |
| [11] Ghimire et al., PRB 109, 024515 (2024) | source of number (bulk ΔTc range); one side of pairing debate | p. 7 | matches | none found | medium |
| [9] Li et al., PRB 113, 104505 (2026) | source of lattice parameters (with [5],[10]); XRD reference | p. 3 | matches | none found | medium |
| [10] Zeng and Lee, PRB 66, 092503 (2002) | source of Cmmm lattice parameters | p. 3 | matches | none found | medium |
| [2] Weng et al., PRL 117, 027001 (2016) | bulk Tc ~2 K; two-gap SC; INT proposal | p. 2, 4 | matches | none found | medium |
| [3] Sundar et al., PRB 109, 104517 (2024) | two-gap SC, supports INT | p. 2, 7 | matches | none found | low |
| [12] Sherpa et al., PRL 136, 186001 (2026) | NQR Hebel–Slichter peak | p. 7 | not found (no identifier; searches found nothing) | not checked | low |

Background, low priority: [1] Hillier 2012, [4] Ghosh 2020, [7] Staab 2024, [8] Li 2025 — all records match, no notices.

### Incomplete citations

- Ref. [12] lacks title and DOI (only journal, volume, article number, year).
- The Cmcm lattice parameters are attributed collectively to [5,9,10]; the values do not match the refinement in [5] (see Q-12), so the specific source is unclear.

### Relevant work not cited

None identified with a specific, nameable source. A Crossref search for LaNiGa2 thin films returned no prior film reports.
