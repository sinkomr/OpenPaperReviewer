# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used (paths under `references/checklists/core/`): availability.md, uncertainty.md, controls.md, processing.md, evidence.md, consistency.md, statistics.md.

Technique and claim cards: no technique cards installed (ablation). Techniques used in the paper, all with no card: single-crystal x-ray diffraction in a DAC at 15 K; powder neutron diffraction in a Paris-Edinburgh press with magnetic Rietveld refinement; Fe Kβ x-ray emission spectroscopy (IAD analysis) in a DAC; four-probe resistivity in a DAC. Concerns from intake: none (standard review).

Items dropped as plainly not applicable: controls.md item 2 (randomization and blinding) is kept only as a note since it does not apply to a materials-physics measurement; statistics.md item 2 (effect sizes versus thresholds) is kept as the question of uncertainty on A and the moments. No item was removed outright.

### Core items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data for the main results available and where? | C-AVAILABILITY 1 | Data availability; XES, transport, moments |
| P-2 | Is the analysis described well enough to redo (IAD, magnetic refinement, resistivity fit)? | C-AVAILABILITY 2 | Methods; SI Note 2 |
| P-3 | Does each reported quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | Pressures, Tc, moments, A |
| P-4 | Are uncertainties carried into derived quantities (S/S0, ranges of SC and AFM windows)? | C-UNCERTAINTY 2 | Fig. 3b, "6.5 ± 1" and "9.0 ± 0.8 GPa" |
| P-5 | Is each calibration described (pressure gauges, IAD reference, energy scale)? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | XES (S = 0 reference), SC (non-SC pressures), magnetic (9.9 GPa) |
| P-7 | Protection against expectation (note only; not applicable in the usual sense) | C-CONTROLS 2 | Whole paper |
| P-8 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS 3 | Orbital selectivity; coexistence |
| P-9 | Is every processing step described (IAD windows, rescaling, background subtraction)? | C-PROCESSING 1 | Figs. 2, 3 |
| P-10 | Are unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 2 background-subtracted, XES |
| P-11 | Do the features survive reasonable processing choices (IAD window, fit range)? | C-PROCESSING 3 | Fig. 3b; Fig. S3 |
| P-12 | Is the strength of evidence in proportion to each tier-3 claim? | C-EVIDENCE 1 | Coexistence |
| P-13 | Do independent lines of evidence support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-14 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | Abstract; Discussion |
| P-15 | Does any value lie beyond established limits or others' best values? | C-EVIDENCE 4 | Ordered moment; Tc; SC pressure |
| P-16 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | Moments, pressures, Tc |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Volumes (Table S1), ranges, A |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3b, 4b |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3a, 4a, S3 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | All techniques |
| P-21 | Effect sizes with uncertainties, not thresholds | C-STATISTICS 2 | Moments; A coefficient |
| P-22 | Analysis choices disclosed (which data shown, exclusions, comparisons) | C-STATISTICS 3 | Which pressures and temperatures were measured |
| P-23 | Scatter consistent with the measurement | C-STATISTICS 4 | Figs. 3b, S3 |

### Ad hoc items (techniques with no card)

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | Is the Kβ' (IAD) analysis calibrated against reference compounds of known spin and similar bonding, and are a spin-state crossover and changing Fe-S covalency separated from a loss of local moment? Benchmark: Vankó et al. 2006 (C-004), Rueff et al. 1999 (C-005), Rueff et al. 2001 (C-012). | ad hoc | Fig. 3; D claims |
| P-25 | Is superconductivity in a DAC resistivity experiment shown by more than a resistance downturn (zero resistance, field and current dependence, or diamagnetic shielding)? Benchmark: Takahashi et al. 2015 (C-001), who used field dependence, current dependence, zero resistance and ac susceptibility. | ad hoc | Fig. 4; E claims |
| P-26 | Are pressures on different probes cross-calibrated and inside the calibrated range of each gauge? Benchmark: Strässle et al. 2014 (C-008) for the Pb equation of state; Klotz et al. 2009 (C-009) for medium hydrostaticity. | ad hoc | Methods; coexistence window |
| P-27 | Is the magnetic structure behind an ordered moment determined from enough reflections to fix the model, with alternatives tried? Benchmark: Zheng et al. 2022 (C-003), who tested several stripe models against the data. | ad hoc | Fig. 2, SI Note 2 |
| P-28 | Is coexistence of two phases shown on one sample, or is phase separation tested? Benchmark: Zheng et al. 2022 (C-003), who state that their experiment cannot totally exclude coexistence of weak order with superconductivity. Marked as unverified judgement beyond that statement. | ad hoc | Coexistence claims |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 22 references that carry a DOI in the paper, or whose DOI I supplied from journal, volume and page (ref 16, 24, 11, and others; DOIs not given in the paper are marked "supplied"). The script confirmed the records for all 22 (first author, year); it cannot compare titles with the paper's wording for some entries. Ref 16 needs a hand note (below).

### High priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 9 Takahashi et al., Nat. Mater. 14, 1008 (2015) | One of several supports (discovery of SC; metallization); cited alone for "Tc ≈ 24 K"; comparison of transport behaviour | Intro; Results (transport); Methods | matches (doi:10.1038/nmat4351) | none found | high |
| 16 Caron et al., "Magnetic order in the iron-based spin-ladder compound BaFe2S3", PRB 85, 180405(R) (2012) | Source of numbers: TN and ordered moment at ambient pressure; basis of growth method | Intro; Methods | mismatch: the volume and page resolve to a paper on Ba1-xKxFe2Se3 ("Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3", doi:10.1103/PhysRevB.85.180405); no BaFe2S3 paper with the cited title was found in Crossref | none found | high |
| 22 Zheng et al., Commun. Phys. 5 (2022) | Source of numbers (ordered moment in BaFe2Se3 "2.8 muB"); comparison; supports orbital selectivity | Intro; Discussion | matches (doi:10.1038/s42005-022-00955-7); page range "5-10" given in paper is not the article number (183) | none found | high |
| 24 Chi et al., PRL 117, 047003 (2016) | Sole support for the "anomaly in TN and localized jump in the ordered moment" that the structural transition is matched to | Results; Discussion; SI | matches (doi supplied: 10.1103/PhysRevLett.117.047003) | none found | high |
| 28 Vankó et al., J. Phys. Chem. B 110, 11647 (2006) | Theoretical basis of the XES moment | Results | matches | none found | high |

### Medium priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 Yamauchi et al., PRL 115, 246402 (2015) | One of several supports (discovery); the actual source of "24 K" | Intro | matches | an erratum exists (PRL 116, 159901); its content could not be opened | medium |
| 23 Oubaid et al., Front. Phys. 21, 055201 (2026) | Basis of sample characterization and the low-temperature structure | Results; Methods | matches (abstract only reachable) | none found | medium |
| 26 Rueff et al., PRL 82, 3284 (1999) | Basis of XES spin-state analysis | Results | matches | an erratum exists (PRL 83, 3343), not read | medium |
| 27 Rueff et al., PRB 63, 132409 (2001) | Basis of the IAD method | Methods | matches | none found | medium |
| 29 Lafuerza et al., Inorg. Chem. 59, 12518 (2020) | Source of the statement that IAD is sensitive to covalency | Discussion | matches | none found | medium |
| 32 Craco and Leoni, PRB 101, 245133 (2020) | Theory support for itinerant population in BaFe2Se3 | Discussion | matches | none found | medium |
| 40 Strässle et al., PRB 90, 014101 (2014) | Basis of the Pb pressure marker | Methods | matches | none found | medium |
| 44 Klotz et al., J. Phys. D 42, 075413 (2009) | Justification of the pressure medium for transport | Methods | matches | none found | medium |
| 6 (SI) Zheng et al., PRB 98, 180402 (2018) | Magnetic model for the refinement | SI Note 2 only | matches | none found | medium |

### Low priority (background)

Refs 1-8, 10, 12-15, 17-21, 25, 30-31, 33-39, 41-43: background or instrument references. Records for 10, 15, 19, 20, 34, 37, 38, 43 match; refs 1, 2, 4-8, 12-14, 17, 18, 21, 25, 30, 31, 33, 35, 36, 39, 41, 42 were not checked (no identifier in the paper; not looked up). Ref 3 matches. Ref 12 has a garbled author list ("Lei, H., Ryu, H., I., F. A. & Petrovic, C."), ref 15 reads "Herbrych, J. e. a.". No record was found to carry a notice.

### Incomplete or placeholder citations

- Ref 16 title and bibliographic data do not match (see above).
- Ref 22 page range "5-10" for a Communications Physics article numbered 183; ref 15 "J. e. a."; ref 12 garbled authors.
- Ref 44 (Klotz 2009) is cited for properties of Daphne 7373; its abstract lists 11 media that do not include Daphne 7373 (see claim A-04).
- Zheng et al. 2018 (SI ref 6), which reports no change in ordered moment and a gradual rise of TN up to 2.6 GPa, is cited only in the SI as a source of the magnetic model; the main text does not discuss it when matching the structural transition to the "anomaly" of ref 24.

### Relevant work not cited

None specific enough to name beyond the above.
