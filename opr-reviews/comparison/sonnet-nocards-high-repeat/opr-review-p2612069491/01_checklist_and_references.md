# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected.** Core cards, all seven: `references/checklists/core/availability.md` (C-AVAILABILITY), `uncertainty.md` (C-UNCERTAINTY), `controls.md` (C-CONTROLS), `processing.md` (C-PROCESSING), `evidence.md` (C-EVIDENCE), `consistency.md` (C-CONSISTENCY), `statistics.md` (C-STATISTICS).

**Technique and claim cards:** no technique cards installed (ablation). Techniques used in the paper, all counting as techniques with no card: pulsed laser deposition of YBCO on MgO; XRD and cross-section STEM; four-point resistance measurement in a PPMS; continuous-wave visible-laser illumination of a sample in a cryostat while measuring R-T and I-V; resistive determination of Tc and T*; transport in a 9 T field.

**Concerns from intake:** none (standard review).

Card items dropped: none. C-EVIDENCE item 4 (values beyond established limits) and C-UNCERTAINTY item 2 (propagation) apply only lightly (no value in the paper exceeds a known limit; there are few derived quantities) and are kept so that the close-out can say so.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement; Figs. 2-4 |
| P-2 | Is the analysis described well enough to redo it (Tc extraction, Rn, dR/dT)? | C-AVAILABILITY 2 | Tc and Rn extraction; pp. 4, 6 |
| P-3 | Does each reported quantity (Tc, Rn, lattice parameters, powers) carry an uncertainty and its source? | C-UNCERTAINTY 1 | Figs. 1g, 2d, 2g, 3c; p. 3 lattice parameters |
| P-4 | Are uncertainties carried into derived quantities (penetration fraction, strain, c-axis fraction)? | C-UNCERTAINTY 2 | p. 3, p. 9 |
| P-5 | Is the calibration of each instrument described (thermometer under illumination, laser power, spot)? | C-UNCERTAINTY 3 | Methods p. 3; Figs. S2, S5 |
| P-6 | Is there a control in which the claimed effect should be absent and is it shown absent (thermal and illumination controls)? | C-CONTROLS 1 | Figs. 2-4 |
| P-7 | Were randomization, blinding or a pre-fixed analysis used (e.g. power order)? | C-CONTROLS 2 | power series |
| P-8 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | mechanism, heating, substrate, oxygen |
| P-9 | Is every processing step between raw data and plotted Tc, Rn, dR/dT described? | C-PROCESSING 1 | Figs. 2g, 3c, 4 |
| P-10 | Is unprocessed data shown or available beside the processed version for key results? | C-PROCESSING 2 | Figs. 2e, 3b raw R-T |
| P-11 | Do the features survive reasonable changes of processing (Tc criterion, Rn temperature, derivative smoothing)? | C-PROCESSING 3 | Dome I, Dome II, two-bump dR/dT |
| P-12 | Does each headline claim have evidence in proportion to its tier? | C-EVIDENCE 1 | double dome; non-thermal origin |
| P-13 | Is there more than one independent line of evidence for each headline claim? | C-EVIDENCE 2 | mechanism; intrinsic origin |
| P-14 | Does each abstract and conclusion sentence match a result, no more strongly stated? | C-EVIDENCE 3 | Abstract; p. 11 |
| P-15 | Does any value exceed a limit set by established theory or the best reported? | C-EVIDENCE 4 | Tc, Rn (applies lightly) |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Tc and Rn across Figs. 1-4 and text |
| P-17 | Can quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | 1.38 eV; 75/300; text values versus figures |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2 versus Fig. 1 and Fig. 4; Fig. 3 versus Fig. 1 |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | one film per thickness |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Dome I (1 K, 0.4 K), wavelength effect (0.3 K) |
| P-22 | Are analysis choices (data shown, excluded, stopping, order) disclosed? | C-STATISTICS 3 | which powers and curves are plotted |
| P-23 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Rn(P) jitter; Tc(P) near 155 mW/cm2 |

### Ad hoc items for techniques with no card

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is the temperature of the film (not only of the cryostat thermometer) known under illumination, and are thermal (bolometric) and non-thermal photoresponse separated? Standard practice in laser studies of superconducting films is to separate the thermal effect before attributing a Tc change to a non-thermal mechanism; the benchmark found shows that for films thicker than the optical penetration depth only the thermal effect was seen (Pb films) [C-007]. | ad hoc; benchmark C-007 (Testardi 1971) | Figs. 2-3; p. 10 heating paragraph |
| P-25 | Are photoinduced changes tested for reversibility and history dependence (return to dark, repeated sweeps, dwell time)? Photoinduced Tc changes in YBCO films are known to be persistent with slow relaxation, so an ordered power series can accumulate history [C-008]. | ad hoc; benchmark C-008 (Nieva 1992) | power series; Dome I and II |
| P-26 | Is the light power density calibrated at the sample and is the absorbed fraction (reflectance and transmittance of film and substrate at each wavelength and thickness) given? | ad hoc; unverified judgement (no benchmark source opened) | Methods p. 3; Figs. S2; wavelength and thickness comparisons |
| P-27 | Does the paper report the film's quality metrics that matter for photoresponse (transition width, residual resistivity, Tc against the 92 K optimum, second phases) and tie the photoresponse samples to them? | ad hoc; unverified judgement | Fig. 1 versus Figs. 2-4 |

## Part B: Reference triage

Record check: all 23 references were located in Crossref by their printed text and the records match the references as cited (first author, year, title, venue, volume and pages) using `scripts/verify_citations.py` on a list of 23 DOIs I identified from the reference text (output: "summary: 23 matches"). No record carries a correction, expression of concern or retraction notice in what Crossref returned. Records are not content: see Phase 4 for what each source says.

Small incompleteness in the paper's list: reference 7 (Hartman) lacks an article number or pages (record: Phys. Rev. Materials 3, 114806); reference 2's record has article number 064525 as cited.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 3 (Cava 1988) | source of numbers (optimum delta = 0.07, Tc gone above delta 0.55) | p. 2 | matches | none found | medium |
| 7 (Hartman 2019) | source of numbers (vacancy formation energies 1.35-1.91 eV; site preferences); basis of the 900 nm anomaly explanation | pp. 2, 10 | matches | none found | high |
| 9 (Markowitsch 2004) | sole prior-work support for "Tc increases slightly with laser power" (Dome I) | pp. 2, 10 | matches | none found | high |
| 10 (Federici 1995), 11 (Markowitsch 2009) | one of several supports for photoinduced superconductivity by oxygen migration and charge transfer | p. 2 | matches | none found | medium |
| 12 (Kaiser 2014), 13 (Hu 2014) | one of several supports for photoinduced transient superconductivity | p. 2 | matches | none found | medium |
| 14 (Tolpygo 1996) | source cited for apical-oxygen/Cu-O phonon modes and for "oxygen vacancy formation (in the visible laser range)"; one of the supports of the Tc-Rn argument | pp. 2, 11 | matches | none found | high |
| 15 (Hussey 2008), 16 (Solovjov 2019) | basis of the T* determination | p. 4 | matches | none found | medium |
| 17 (Tafuri 2005) | basis of the weak-link interpretation of the I-V loops | p. 6 | matches | none found | medium |
| 18 (Il'in 2005), 19 (Stockhausen 2012) | support for "hot spots under light illumination" | p. 7 | matches | none found | medium |
| 20 (Yang 2015) | sole support for "no photovoltage indicates a low concentration of oxygen defects" | p. 7 | matches | none found | high |
| 21 (Li 1996) | source of the 70-80 nm penetration depth used in the Fig. 4 argument | p. 9 | matches | none found | high |
| 22 (Kadin 1990), 23 (Walko 1994) | theoretical basis of the vortex-antivortex interpretation of the two bumps | pp. 9, 10 | matches | none found | high |

Background (low priority), records match, no notices: refs 1 and 2 (YBCO nanowire single-photon detectors, introduction), 4 (Talantsev, Jc versus doping), 5 (Deutscher, pseudogap and pinning), 6 (Jorgensen, oxygen ordering), 8 (Filippetti, chain metallicity).

Incomplete or placeholder citations: none found by number. Two textual inconsistencies: Fig. S6 is cited both for I-V classification and for the 9 T R-T data (p. 8), and Fig. S7 is listed in the supplementary list but never cited.

Relevant work the paper does not cite, each opened in this run at abstract level (verification in Phase 7):

- Testardi, Phys. Rev. B 4, 2189 (1971), "Destruction of Superconductivity by Laser Light": for films thicker than the optical penetration depth and the coherence length only the thermal effect was observed; the electron gas may be heated above the lattice temperature [C-007]. A reader would expect a discussion of it because the paper claims a non-thermal origin for a laser-induced Tc change.
- Nieva et al., Appl. Phys. Lett. 60, 2159 (1992), "Photoinduced enhancement of superconductivity": in YBCO and GdBCO films, illumination raises Tc and lowers resistivity with relaxation over days [C-008]. It is the closest prior observation of a Tc increase by laser illumination in YBCO films and its persistence bears on the order of the power steps and on Dome I.
- Mankowsky et al., Nature 516, 71 (2014): crystal structure of resonantly lattice-driven YBa2Cu3O6.5; the proper reference for the lattice-mode statement the paper attaches to ref. 14 [C-010].

## Reading list (fixed in Phase 2)

References 7, 9, 14, 20, 21, 22, 23 (high priority). Refs. 3, 18, 19 are medium priority and were not deep-dived; refs. 9 and 3 could not be read beyond bibliographic records.
