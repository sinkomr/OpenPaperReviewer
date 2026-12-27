# Phase 1: Checklist and reference triage

Standard review; no user concerns. Run in a single agent: the tool session had no sub-agent facility, so Part A was written here and not by a separate card selector.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): graphene/hBN stacks, twist and alignment.
- `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): FTIR detection and assignment of a phonon mode.
- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): infrared absorption-type spectra and optical response.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): dual-gated tuning of D and n.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Fano fits and the one-parameter model comparison.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): synchrotron IR beamlines at NSLS-II.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device per configuration.

Not selected: `physics/methods/first-principles-evidence.md` (the model is a tight-binding continuum model, not DFT); `physics/optics-photonics/photodetectors.md` (no detector figures of merit are claimed).

Techniques with no card: FTIR photocurrent spectroscopy as an absorption proxy in 2D devices. Ad hoc items P-31 and P-32 cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis code available or described in enough detail to rewrite? | C-AVAILABILITY 2 | model (Figs. 2-3), Fano fits |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | λM, γ values, E0 |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | "2-3 times bigger", λM, twist |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1c, 1d, 3b, 4d |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1d traces, Fig. 4d traces |
| P-7 | Is there a control in which the effect should be absent, shown absent? | C-CONTROLS 1 | Fig. 1c moiréless device |
| P-8 | Were steps taken against expectation shaping data? | C-CONTROLS 2 | not applicable in practice (spectroscopy) |
| P-9 | Is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | ZO assignment, Fano origin, zone folding |
| P-10 | Is evidence for tier-3 claims strong enough? | C-EVIDENCE 1 | none tier 3; applied to novelty claim |
| P-11 | Does more than one independent measurement support each headline? | C-EVIDENCE 2 | Figs. 1, 3, 4 |
| P-12 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, summary |
| P-13 | Do any values lie beyond established limits? | C-EVIDENCE 4 | γ0, γ vs resolution |
| P-14 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | background removal |
| P-15 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 1c vs 1d |
| P-16 | Do features survive changes to processing choices? | C-PROCESSING 3 | background, Fano fit |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | devices per configuration |
| P-18 | Are effects stated with uncertainties? | C-STATISTICS 2 | γ, EΩ, q |
| P-19 | Are analysis choices (which spectra shown) disclosed? | C-STATISTICS 3 | Fig. 1d selection of D |
| P-20 | Does scatter fit the measurement? | C-STATISTICS 4 | Fig. 3b scatter vs error bars |
| P-21 | Does each quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | γ, EΩ, λM, twist |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | η, model comparison |
| P-23 | Is the calibration of the instrument described? | C-UNCERTAINTY 3 | FTIR energy axis |
| P-24 | How were twist angle and alignment determined in the finished device? | T-VAN-DER-WAALS 2 | TLG/hBN λM, tBLG 1.8° |
| P-25 | Is twist and strain homogeneity shown over the probed region? | T-VAN-DER-WAALS 3 | IR spot vs device |
| P-26 | Is the dielectric environment stated for each data set? | T-VAN-DER-WAALS 8 | hBN thickness, gates; moiré vs moiréless devices |
| P-27 | Spectral axis calibration and resolution vs claimed widths and shifts? | T-VIBRATIONAL-SPECTROSCOPY 2 | γ ≈ 0.3 meV, shifts ≈ 1 meV |
| P-28 | Background subtraction and band fitting stable under alternatives? | T-VIBRATIONAL-SPECTROSCOPY 3 | Fig. 1d |
| P-29 | Is the band assigned by comparison with modes allowed by the structure, with alternatives accounted for? | T-VIBRATIONAL-SPECTROSCOPY 4 | ZO assignment |
| P-30 | Are polarization and selection rules stated? | T-VIBRATIONAL-SPECTROSCOPY 5 / T-OPTICAL-SPECTROSCOPY 6 | "in-plane polarized" light |
| P-31 | Is photocurrent shown to be proportional to absorption over the spectral window (responsivity, mechanism)? | ad hoc; benchmark: Tang et al. [54] use absorption, not photocurrent, for the same Fano analysis (C-005) | Figs. 1, 4 |
| P-32 | Are out-of-plane field components and hBN Reststrahlen (epsilon-near-zero) effects considered at the hBN out-of-plane LO frequency? | ad hoc; benchmark: Caldwell et al. 2014, hBN lower Reststrahlen band 760-825 cm⁻¹ (C-013) | ZO assignment |
| P-33 | Infrared measurement geometry and optical effects accounted for? | T-VIBRATIONAL-SPECTROSCOPY 8 | device stack interference |
| P-34 | How was the carrier density and D obtained from the gates? | T-FIELD-EFFECT-DEVICES 5 | D values, Vg in tBLG |
| P-35 | Is the fit model, line shape and background stated and justified, parameters matched to data? | T-MODEL-FITTING 1 | Eq. 1, background |
| P-36 | Are fitted parameters correlated or poorly determined? | T-MODEL-FITTING 2 | q, γ, Ae |
| P-37 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Figs. 1d, 3b, 4d |
| P-38 | Which parameters were fixed, on what basis? | T-MODEL-FITTING 6 | η, γ0, E0 |
| P-39 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Fig. 3b error bars |
| P-40 | Widths close to instrument resolution: was resolution accounted for? | T-MODEL-FITTING 8 / T-LARGE-FACILITIES 3 | γ ≈ 0.3 meV |
| P-41 | Region of the sample the beam sees, characterised independently? | T-LARGE-FACILITIES 2 | IR spot on 3-µm device |
| P-42 | Instrument configuration reported for each data set? | T-LARGE-FACILITIES 7 | beamlines 22-IR-1/2 |
| P-43 | Yield: how many devices made, measured, and showing the effect? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | TLG/hBN, control, tBLG, MLG |
| P-44 | Spread between samples related to measured properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | MLG λM series, moiré vs moiréless |

Dropped as plainly not applicable: T-VAN-DER-WAALS 1 (layer number not disputed), 4 (bubbles; covered by P-25 only as homogeneity), 5 (strain vs doping), 6 (contacts), 7 (processing history); T-VIBRATIONAL-SPECTROSCOPY 1 (laser heating; broadband IR), 6, 7; T-OPTICAL-SPECTROSCOPY 1-5, 7, 8 (no absorption coefficient, band gap, reflectance, KK, ellipsometry, THz or conductivity model); T-FIELD-EFFECT-DEVICES 1-4, 6-8 (no mobility, threshold or electrolyte gating claims); T-MODEL-FITTING 3, 5; T-LARGE-FACILITIES 1, 4, 5, 6; T-REPRODUCIBILITY-ACROSS-SAMPLES 2, 4-7.

## Part B: Reference triage

Record checks: 69 of the 69 references with a findable identifier were matched to their DOIs by `scripts/verify_citations.py` (summary "69 matches"). [42] is the Supplemental Material and has no record. DOIs were found through Crossref bibliographic queries, and by hand for the "et al." entries; the script then compared first author and year. Years differing by online versus issue date ([16], [20], [33], [54]) were accepted, because volume and pages match.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Chen et al., Nature 572, 215 (2019) | source of a number (λM ≈ 14.5 nm) and of the device | p. 1 | matches (doi:10.1038/s41586-019-1393-y) | none found | high |
| [33] Jin et al., Nat. Phys. 13, 127 (2017) | comparison: prior interlayer EPC, silent hBN phonons; one of several for ZO ≈ 102 meV | p. 1, p. 3 | matches (doi:10.1038/nphys3928) | none found | high |
| [41] Ju et al., Science 358, 907 (2017) | basis of method (FTIR photocurrent); sole support for "no ZO feature in BLG" | p. 1, p. 4 | matches (doi:10.1126/science.aam9175) | none found | high |
| [51] Geick et al., Phys. Rev. 146, 543 (1966) | one of two supports for ZO silence | p. 2 | matches (doi:10.1103/physrev.146.543) | none found | medium |
| [52] Serrano et al., PRL 98, 095503 (2007) | one of two supports for ZO silence; phonon dispersion | p. 2 | matches (doi:10.1103/physrevlett.98.095503) | none found | high |
| [53] Fano, Phys. Rev. 124, 1866 (1961) | theoretical basis of Eq. 1 | p. 2, p. 4 | matches | none found | low (textbook) |
| [54] Tang et al., Nat. Nanotechnol. 5, 32 (2010) | basis of Fano analysis; benchmark for intralayer EPC broadening | p. 2, p. 4, p. 5 | matches (doi:10.1038/nnano.2009.334) | none found | high |
| [55]-[58] tight-binding / moiré band models | theoretical basis of the model | p. 3 | all match | none found | medium |
| [59] Jung et al., Sci. Rep. 5, 16642 (2015) | one of several for ZO ≈ 102 meV | p. 3 | matches | none found | medium |
| [60] Hu et al., Nat. Commun. 7, 12334 (2016) | one of several for ZO ≈ 102 meV | p. 3 | matches | none found | medium |
| [61] Li et al., Nat. Commun. 14, 2382 (2023) | one of several for ZO ≈ 102 meV | p. 3 | matches | none found | medium |
| [62] Kuzmenko et al., PRL 103, 116804 (2009) | benchmark for intralayer EPC broadening; Fano | p. 4 | matches | none found | high |
| [63] Li et al., PRL 108, 156801 (2012) | benchmark for intralayer EPC broadening; Fano | p. 4 | matches | none found | high |
| [64] Cao et al., PRL 117, 116804 (2016) | supports "dips = moiré gaps" in tBLG | p. 4 | matches | none found | medium |
| [39] Chen et al., Nature 636, 342 (2024); [40] Birkbeck et al., Nature 641, 345 (2025) | prior EPC in graphene moiré; context for novelty claim | p. 1 | match | none found | medium |
| [65] Nam & Koshino, PRB 96, 075311 (2017) | background (lattice relaxation) | p. 5 | matches | erratum: PRB 101, 099901 (2020), doi:10.1103/physrevb.101.099901; no claim leans on the corrected content | low |

Background, low priority, all records match: [1]-[10], [12]-[32], [34]-[38], [43]-[50], [66]-[70]. Of these, only [65] carries a notice (the erratum above).

### Incomplete or placeholder citations

- [42] Supplemental Material: "[URL will be inserted by publisher]". It is cited at least 8 times for evidence (see `00_extraction.md` §6).

### Relevant work not cited

- J. D. Caldwell et al., Nat. Commun. 5, 5221 (2014) (doi:10.1038/ncomms6221): gives the out-of-plane (A2u) TO and LO frequencies of hBN, 760 and 825 cm⁻¹. 825 cm⁻¹ = 102.3 meV, which coincides with the feature. A reader would expect the assignment to a silent ZO mode to be separated from the IR-active out-of-plane mode and its Reststrahlen edge (Q-2).
- F. C. B. Maia et al., arXiv:1704.08980 (2017): reports a gate-tunable Fano coupling between graphene plasmons and hBN hyperbolic phonon polaritons in non-moiré graphene/hBN. This is a route by which an hBN out-of-plane mode can couple to graphene without a moiré, relevant to Q-3.
