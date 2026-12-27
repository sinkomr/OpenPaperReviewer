# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards are in `references/checklists/INDEX.md`. Dropped core items: C-CONTROLS item 2 (randomization and blinding; the experiments are physical pump-probe measurements on one film, so the item does not apply; analysis-choice disclosure is covered by P-21). No user concerns (standard review).

### Core items

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement p. 28 |
| P-2 | Is the analysis code available, or described well enough to redo? | C-AVAILABILITY 2 | Methods pp. 27-28 |
| P-3 | Does each headline quantity (times, Δq, ΔI/I, f, τ, φ) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Figs. 2-3, pp. 13-16 |
| P-4 | Are uncertainties carried into derived quantities (Δc/c, sound velocity, 100-fs, 1-ns, 15-ps timescales)? | C-UNCERTAINTY 2 | pp. 14-15, 21 |
| P-5 | Are calibrations described: time zero, IRF, fluence, absorbed energy, pump spot overlap? | C-UNCERTAINTY 3 | Methods pp. 25-27 |
| P-6 | Is there a control in which the effect should be absent (unpumped data, a reference material, a different reflection)? | C-CONTROLS 1 | Figs. 1-2 |
| P-7 | For each headline interpretation, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Claims on mechanism, pp. 16-23 |
| P-8 | Is every step between raw data and plotted traces described (background model, normalisation, fits)? | C-PROCESSING 1 | Methods pp. 27-28; Fig. 3a |
| P-9 | Is unprocessed data shown or available for the key traces? | C-PROCESSING 2 | Figs. 2b, 3a |
| P-10 | Do the oscillation and timescales survive reasonable changes in background model and fit window? | C-PROCESSING 3 | Fig. 3a-b |
| P-11 | For tier-3 claims, is the evidence proportionate? | C-EVIDENCE 1 | H5, H6, H7, H8 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-13 | Does each conclusion in abstract and Discussion match a specific result at the same strength? | C-EVIDENCE 3 | Abstract, pp. 21-24 |
| P-14 | Does any quoted value lie beyond an established limit? | C-EVIDENCE 4 | Quoted values pp. 7, 14, 21 |
| P-15 | Does each quantity have one value wherever it appears? | C-CONSISTENCY 1 | Abstract, text, captions, SI |
| P-16 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | pp. 12-14, 21 |
| P-17 | Do figures show what the text says they show? | C-CONSISTENCY 3 | Figs. 2-3, SI Figs. 4-7 |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b vs SI Fig. 7a; Fig. 3a |
| P-19 | Is the number of independent samples and scans stated? | C-STATISTICS 1 | One film, number of scans per trace |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Timescales, amplitudes |
| P-21 | Are analysis choices (data shown, excluded, fit windows) disclosed? | C-STATISTICS 3 | Methods |
| P-22 | Does the scatter match the stated uncertainty and measurement noise? | C-STATISTICS 4 | Fig. 2a, SI Fig. 4 |

### Ad hoc items

Techniques the paper uses: time-resolved X-ray diffraction (XFEL and synchrotron) on a film; time-resolved SHG; coherent-phonon analysis (DECP); epitaxial film growth and static characterization; Landau-type coupling model. Ad hoc items written for the first three (the ones the headline depends on); film growth and the Landau model carry only the core items. Benchmark sources that have been opened in this run are marked (opened); the others are an unverified judgement.

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Is the absorbed energy density and resulting temperature rise estimated, and are the transient superlattice and (0 0 9) responses compared with the static temperature dependence, to test whether late-time (ps-ns) changes are thermal? | Pump-probe XRD | Static T dependence in ref. 25 (opened, full text) and the paper's own SI Fig. 2b; unverified judgement for standard practice | pp. 12-14, 21-23; SI p. 6 |
| P-24 | Were structure factors calculated to show how (1/3 1/3 14.5) and (0 0 9) respond to in-plane shear, out-of-plane breathing and charge-modulation amplitude, and can non-resonant diffraction separate charge order from displacement? | Pump-probe XRD | Rettig et al. 2019 [48] (abstract opened): uses resonant spectra to separate the two | pp. 16-18 |
| P-25 | Is the pump penetration depth compared with the film thickness, and is the "strain wave transit" reading of the ~15-ps rise supported by the excitation profile and an independent sound velocity for this material? | Pump-probe XRD, strain | Thomsen et al. 1986 (doi:10.1103/PhysRevB.34.4129; abstract read in Phase 7; the standard-practice judgement is unverified) | pp. 13-14, 21 |
| P-26 | Is the 1.4-THz assignment supported by independent phonon data or calculation, and are f, τ and φ stable against background model, window and frequency resolution? | Coherent-phonon analysis | Zeiger et al. 1992 [47] (abstract opened) for the model; unverified judgement for fit practice | pp. 15-19 |
| P-27 | Is the cosine-phase criterion applied to a quantity linear in the displacement, with finite electronic rise time and IRF taken into account? | DECP | Zeiger et al. 1992 [47] (abstract opened) | p. 19 |
| P-28 | Does the SHG measurement have the sensitivity, probed depth and symmetry discrimination needed to link its signal to the in-plane polarization component, and to distinguish Cm from higher symmetry? | Time-resolved SHG | Refs. 22, 25 (opened, full text) | pp. 10, 14, 21; SI Note 2, 4 |
| P-29 | Is the claim that SHG is insensitive to inter-layer charge-order decorrelation consistent with what the cited static work shows about SHG and c-axis correlation? | Time-resolved SHG | Ref. 25 (opened, full text) | pp. 20-22 |

## Part B: Reference triage

Record check by `scripts/verify_citations.py` (Crossref and arXiv records, run once on all 55 references with identifiers found by Crossref bibliographic search and confirmed by the script; 3 initial mismatches were wrong search hits, re-checked with the correct identifiers: refs 11, 37, 38). All 55 records exist and match the first author, year and title as cited.

### Reading list candidates (not background)

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 22 Yu 2024 (SHG on LuFe2O4) | Comparison/benchmark for SHG dynamics and the excitation scheme; basis of the same pump and of the persistent in-plane SHG at 200 ps | pp. 7, 10-11, 14, 27 | matches doi:10.1103/PhysRevMaterials.8.064402 | none found | high |
| 25 Fujiwara 2021 (YbFe2O4 neutron + SHG) | Basis of polar Cm ground state, P = 12.9 µC cm^-2 and 16.5° tilt, SHG-vs-correlation-length relation, and the high-T decorrelation analogue | pp. 7, 11, 16, 20-22 | matches doi:10.1038/s41598-021-83655-6 | none found | high |
| 42 Lee 2015 (acoustic phonons, LuFe2O4) | Sole source of the sound velocity 5.88 nm ps^-1 used to support the strain-wave interpretation | p. 14 | matches doi:10.1063/1.4927739 | none found | high |
| 47 Zeiger 1992 (DECP) | Theoretical basis of the phase argument for a displacive coherent mode | pp. 18-19 | matches doi:10.1103/PhysRevB.45.768 | none found | high |
| 46 Liu 2017 (THz mode, LuFe2O4) | Supporting evidence for a collective mode near the oscillation frequency | p. 18 | matches doi:10.1002/pssr.201700177 | none found | high |
| 48 Rettig 2019 (resonant XRD, manganite) | Precedent for separating charge order from lattice during coherent motion | pp. 18-19 | matches doi:10.1103/PhysRevB.99.134302 | none found (APS lists a 2020 correction adding an affiliation) | high |
| 8 Hoang 2025 (BaTiO3) | Basis for the statement that photoexcitation can reduce polarization faster than the ions move; defines the contrast with conventional ferroelectrics | pp. 4, 23 | matches doi:10.1038/s41467-025-63045-6 | none found | medium |
| 28 Konishi 2023 (TmFe2O4) | Basis for polarization can be reversed by electric field and the electronic mechanism in RFe2O4 | p. 7 | matches doi:10.1103/PhysRevB.108.014105 | none found | medium |
| 44, 45, 43 (shear modes: graphite, MoS2, review) | Frequency analogy used to assign the 1.4-THz mode | p. 17 | match | none found | medium |
| 36 Yu 2023 and 37 Wang 2025 (YbFe2O4 film SHG) | Support for the same film as before, symmetry and d-ratio in SI | pp. 10; SI Note 2 | match (37: doi:10.7566/JPSJ.94.094802) | 37: an erratum exists, doi:10.7566/jpsj.94.118001, Nov 2025; content not read (the publisher site was not reachable) | medium |
| 35 Sakagami 2021 (film growth) | Basis of the growth process and the single-domain claim | pp. 10, 24; SI p. 4 | matches | none found | medium |
| 29 Kikkawa 2026 (arXiv:2607.09425) | Support for current-induced reversal of polar order | p. 7 | matches (arXiv) | none found | low |
| 53 Xu 2008; 22/36 | Basis of the 1.55-eV excitation scheme (cited together) | p. 25 | match | none found | low |
| 51 Amano 2024 | Comparison case (V2O3 strain-front) | p. 23 | matches | correction doi:10.1038/s41567-024-02699-3 (not examined) | low |
| 33 Beaud 2014, 32 de Jong 2013, 48 | Comparison with other XFEL studies of electronic vs lattice response | p. 8-9 | match | none found | low |

### Background references

References 1-7, 9-21, 23, 24, 26, 27, 30-34, 38-41, 49-50, 52, 54, 55: background or technique references, low priority. Record check: all match. Notices on the record: ref. 11 (Chen 2016) has a published Comment (Durbin, Phys. Rev. B 97, 226101 (2018); abstract read in Phase 7: it argues that standard Debye-Waller theory models the diffraction intensities better); ref. 31 (Buzzi 2018) has a correction (doi:10.1038/s41578-018-0028-5). No record mismatches or missing records. Ref. 30 (Itoh 2025) and ref. 29 (arXiv 2026) are very recent and were found.

### Incomplete or placeholder citations

- p. 7: "a three-dimensional charge order develops below ~400 K, yielding a point-charge-model polarization of ~12.9 µC cm^-2, tilted ~16.5° from the c axis" carries no citation on that sentence; the values are in ref. 25 (opened).
- p. 14: "independently measured via coherent acoustic-phonon oscillations in bulk LuFe2O4 [42]" is the only source for the sound velocity; the printed text reads "LuFe2O442", i.e. the citation number is attached to the formula without a space.
- SI p. 7 cites refs. 3 and 4 (SI numbering = main refs. 36, 37) for the ratio 1 : -1.1 : 1.5; ref. 25 (opened) reports 1 : -1.1 : 1.2.
- No placeholders ("[ref]") and no citation without an entry were found.

### Relevant work not cited

- Thomsen et al., Phys. Rev. B 34, 4129 (1986), doi:10.1103/PhysRevB.34.4129: the standard reference for photoinduced strain-pulse generation and propagation in solids, which a reader would expect for the strain-wave transit argument (p. 13-14); record verified; abstract read in Phase 7, full text not read.
