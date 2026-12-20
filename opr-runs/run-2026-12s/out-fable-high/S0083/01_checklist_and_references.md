# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 13 |
| P-2 | Is the analysis code available, or described well enough to repeat (deconvolution, fits, FFT)? | C-AVAILABILITY 2 | pp. 4, 6, 12 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | 48.5 ps, 14.2 ps, 4.4 and 7.5 GHz, 44.6 ps, τ_ph-ph |
| P-4 | Are uncertainties carried into derived quantities (bandwidths, lifetime comparison)? | C-UNCERTAINTY 2 | Fig. 1c, Fig. 4c |
| P-5 | Is the calibration of each instrument described (time zero, time resolution, current scale, position scale)? | C-UNCERTAINTY 3 | pp. 4, 11-12 |
| P-6 | Is there a control in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Fig. 2b (WSe2/Au); Fig. 2d (pump on metal) |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 5-6, 9 |
| P-8 | Is each processing step described well enough to repeat (deconvolution, background subtraction, normalization, FFT, fitting)? | C-PROCESSING 1 | Fig. 1b-c, Fig. 3, Fig. 4 |
| P-9 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 1b, Fig. 4c |
| P-10 | Do the features the claims rest on survive reasonable changes to the processing (baseline, fit window, fit model)? | C-PROCESSING 3 | lifetimes, bandwidths, τ_ph-ph |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | super-diffusion; phonon bottleneck; synchronization |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | mechanism claims |
| P-13 | Does each conclusion in the abstract and discussion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 10-11 |
| P-14 | Does any value lie beyond an established limit or far beyond values reported by others, and is that addressed? | C-EVIDENCE 4 | hot-carrier duration of tens of ps; bandwidth against prior work |
| P-15 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | 48.5 / 44.6 / 38 ps; ±4 µm against ±6 µm; sample lists |
| P-16 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | lifetime to bandwidth; mobility to transit time |
| P-17 | Does each figure show what the text and caption say it shows? | C-CONSISTENCY 3 | Fig. 3e; Fig. 4 call-outs; Fig. 2c-d |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1b, 2b, 2c |
| P-19 | Is the number of independent devices stated for each result? | C-STATISTICS 1 | all figures |
| P-20 | Are conclusions based on effect sizes with uncertainties ("virtually unchanged", "quantitatively tracks")? | C-STATISTICS 2 | Fig. 2c inset, 3e, 4c |
| P-21 | Are the choices that affect the result disclosed (which devices and traces are shown, exclusions)? | C-STATISTICS 3 | all figures |
| P-22 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Fig. 2c inset, 3e, 3f, 4c |

Dropped: C-CONTROLS 2 (randomization and blinding). It plainly does not apply to a device-physics measurement of this kind, where there is no allocation of subjects; the related question of disclosed analysis choices is kept as P-21.

### Techniques and ad hoc items

Techniques the paper uses: (T1) on-chip photoconductive (Auston-switch) sampling of photocurrent transients; (T2) evaporated metal contacts to exfoliated TMDC flakes; (T3) position-resolved photocurrent with a focused pump; (T4) bias-dependent transients with two-component fitting; (T5) Fourier analysis of a transient to quote a bandwidth; (T6) two-colour transient reflectance with bi-exponential fitting; (T7) a phonon-dispersion argument for a hot-phonon bottleneck. Ad hoc items were written for T1, T2, T3, T5, T6 and T7. T4 is covered by the core items on processing and statistics.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | T1: Is the time resolution of the sampling circuit measured and shown, and is it short compared with the fastest time constant reported? | ad hoc | [C-003], which states the resolution of its circuit and compares its fastest component with it | p. 4; Fig. 1b |
| P-24 | T1: Are the circuit's own contributions (stripline geometry, distance to the switch, reflections, device resistance and capacitance) described, so that "intrinsic" can be told from circuit response? | ad hoc | [C-003], which gives the stripline dimensions and the distance to the switch | pp. 4, 11-12 |
| P-25 | T1: Is a constant level or long-lived component in the sampled signal identified and assigned? | ad hoc | [C-003], which separates an offset and assigns it | Fig. 2b, 2c |
| P-26 | T1: Is the pump fluence stated, and are lattice heating and laser-induced changes to the contact considered? | ad hoc | [C-003] and [C-001], which state their fluences; [C-003] reports contact changes under a focused laser | p. 12 |
| P-27 | T2: Is the contact type shown by transport data (current-voltage curves, barrier height), and not inferred from the deposition method? | ad hoc | [C-012], [C-011] | p. 4; Fig. 2a-b |
| P-28 | T3: Is the spot size stated and small compared with the scan step, and is signal with the beam on the opaque electrode accounted for? | ad hoc | [C-007], which states its spot size and treats photocurrent generated inside the electrode area; [C-016] for heat spreading in gold | Fig. 2c-d |
| P-29 | T5: Is the bandwidth convention stated, and is the time record long enough to resolve the quoted frequencies? | ad hoc | none opened: this rests on properties of the Fourier transform (unverified judgement). [C-002] is an example of a stated lifetime-to-bandwidth conversion | Fig. 1c |
| P-30 | T6: Is each fitted time constant assigned to a physical process on independent evidence, with recombination, trapping and surface recombination addressed? | ad hoc | [C-009], [C-008] | p. 9; Fig. 4 |
| P-31 | T6: Are the fit model, window and all fitted parameters reported, and is the decomposition unique over the measured window? | ad hoc | none opened (unverified judgement) | Fig. 4a, 4c |
| P-32 | T7: Do the phonon energies satisfy the condition for closing the two-acoustic-phonon decay channel, and is the optical-phonon lifetime measured or calculated? | ad hoc | [C-017] for the channel; [C-005] and [C-006] for MoS2 phonon energies and calculated lifetimes | p. 9 |

## Part B: Reference triage

Record checks used Crossref (through `scripts/verify_citations.py` for the 28 references to which a DOI could be matched) and OpenAlex lookups by journal, volume and first page. No reference record carries a correction, expression of concern or retraction notice in the Crossref records returned.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Block et al., "Observation of giant hot-carrier superdiffusion in semiconductors", Nat. Nanotechnol. 16, 631-636 (2021) | Main outside support for the mechanism (super-diffusion; D_hot ≫ D_cold; sustained by phonons) | pp. 2, 5, 6 (three times), 9 (twice), 10: eight citations | **not found**. No Crossref or OpenAlex record has this title. Nature Nanotechnology 16, 630-643 (2021) is a different article [C-020]. The nearest record by first author, journal and year is Nat. Nanotechnol. 16, 1195-1200 (2021), on a different subject [C-023] | n/a | high |
| [21] Sung et al., "Long-range hot-carrier transport in two-dimensional semiconductor heterostructures", Nat. Mater. 19, 171-176 (2020) | One of two supports for D_hot ≫ D_cold and for the duration of super-diffusion | pp. 3, 6, 9, 10 | **mismatch**. No record with this title; Nature Materials 19, 170-175 is a different article [C-021]. A record with the same first author, year and pages exists in another journal: Nature Physics 16, 171-176 (2020), with a different title, on perovskite films [C-013] | none | high |
| [28] Wang, Q. et al., "Ultrafast hot-carrier cooling in single-layer MoSe2 and WSe2", ACS Photonics 5, 3105-3112 (2018) | Sole support for faster cooling in MoSe2 | p. 9 | **not found**. No record with this title; ACS Photonics 5, 3097-3106 and 3107-3115 are other articles [C-022] | n/a | high |
| [7] Wang, H. et al., Nat. Commun. 6, 8831 (2015) | Support for "microsecond or even millisecond" response of TMDC detectors; also prior art | pp. 2, 11 | matches | none | high |
| [5] Kaasbjerg et al., PRB 85, 115317 (2012) | Source of mobility range, phonon gap, transit scaling | pp. 2, 4, 6, 9, 11 | matches | none | high |
| [6] Li, X. et al., PRB 87, 115418 (2013) | Source of mobility range and phonon gap, for MoS2 and for MoSe2 | pp. 2, 9, 11 | matches | none | high |
| [23] Klemens, PR 148, 845 (1966) | Theoretical basis: decay of optical into acoustic phonons | pp. 3, 9, 10 | matches (single author; cited "et al.") | none | high |
| [26] Shi et al., ACS Nano 7, 1072 (2013) | Basis of the pump-probe comparison | p. 9 | matches | none | high |
| [24] Ridley, Semicond. Sci. Technol. 4, 1142 (1989) | Hot-phonon effect | pp. 3, 9, 10, 11 | **mismatch**: title as cited "The hot-phonon effect in low-dimensional semiconductors"; record "Hot phonons in high-field transport" (single author; cited "et al.") | none | medium |
| [27] Lugli et al., PRB 39, 7852 (1989) | Hot-phonon effect | pp. 9, 10 | matches | none | medium |
| [25] Nie et al., ACS Nano 8, 10931 (2014) | Fast electron-phonon thermalization | p. 9 | **mismatch**: title as cited "Ultrafast carrier relaxation by intra- and intervalley electron-phonon scattering in monolayer MoS2"; record "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" | none | medium |
| [12] Hong et al., Light Sci. Appl. 12, 280 (2023) | Support for Ohmic evaporated contacts; trap-assisted slow response | pp. 2, 4, 10, 11 | matches | none | medium |
| [20] Liu et al., Nature 557, 696 (2018) | Ohmic contact engineering | p. 3 | matches | none | medium |
| [16] Allain et al., Nat. Mater. 14, 1195 (2015) | Contacts; barrier-related delays | pp. 3, 4, 6 | matches | none | medium |
| [15] Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) | Support for "purely optical techniques cannot probe the actual electrical extraction of carriers" | p. 2 | matches | none | medium |
| [9] Buscema et al., Nano Lett. 13, 358 (2013) | Photothermoelectric effect at MoS2 contacts | p. 2 | matches | none | medium |
| [10] Zhang et al., Sci. Rep. 5, 7938 (2015) | PTE and PV at contacts; Schottky "nanosecond tails" | pp. 2, 6 | matches | none | medium |
| [13] Guo et al., Science 356, 59 (2017) | Super-diffusive transport "within TMDCs" | p. 2 | matches; the title names hybrid perovskites, not TMDCs | none | medium |
| [8] Kufer et al., Nano Lett. 15, 7307 (2015) | Slow response of TMDC detectors | p. 2 | matches | none | low |
| [17] Auston, APL 26, 101 (1975); [18] Smith et al., IEEE JQE 24, 255 (1988) | Basis of the sampling method and its time resolution | pp. 3, 4, 10 | match ([17] is single-author; cited "et al.") [C-028] | none | low |
| [22] Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) | Background for hot-carrier extraction | p. 3 | **mismatch** in title: as cited "…on a sub-picosecond timescale through efficient carrier thermalization"; record "…on a femtosecond timescale through efficient carrier heating" [C-027] | none | low |

Background, low priority, records match with no notice: [1], [2], [3], [4], [11], [19] (the record's title ends "…sources and applications"), [29], [30].

### Incomplete or placeholder citations

None in the text. Three entries in the list do not resolve as cited ([14], [21], [28]) and three more carry a title that differs from the record ([22], [24], [25]). The text cites "Fig. 4d", and "Fig. 4a" as a phonon dispersion; the figure has no such panels.

### Relevant work the paper does not cite

- Parzinger et al., npj 2D Mater. Appl. 1, 40 (2017) [C-003]: the same kind of on-chip sampling circuit applied to MoS2 with metal contacts, at zero and finite bias, with components of about 3 ps and about 100 ps at the contacts and a long-lived offset. A reader would expect it because it bears on the novelty statement and on the assignment of a tens-of-picoseconds contact signal.
- Wang, Zhang and Rana, Nano Lett. 15, 8204 (2015) [C-008]: pump-probe lifetimes in few-layer MoS2 that rise with layer number and are assigned to surface recombination. A reader would expect it for a thickness-dependent pump-probe decay.
- Cai et al., PRB 89, 035438 (2014) [C-006]: calculated anharmonic lifetimes of the optical modes of monolayer MoS2. A reader would expect a phonon-lifetime source where a phonon-decay time is the central quantity.
- Zhou et al., Ultrafast Science 2022, 0002 (2022) [C-015] and Najafi et al., Nat. Commun. 8, 15177 (2017) [C-014]: published observations of transient super-diffusion (in TMDC monolayers and in silicon). A reader would expect these where reference [14] is cited.

## Citation ids assigned so far

| Id | Source | Paper ref | Access reached |
|---|---|---|---|
| C-001 | H. Wang et al., Ultrafast response of monolayer molybdenum disulfide photodetectors, Nat. Commun. 6, 8831 (2015) | [7] | full text |
| C-002 | M. Massicotte et al., Picosecond photoresponse in van der Waals heterostructures, Nat. Nanotechnol. 11, 42 (2016) | [15] | full text |
| C-003 | E. Parzinger et al., Contact morphology and revisited photocurrent dynamics in monolayer MoS2, npj 2D Mater. Appl. 1, 40 (2017) | not cited | full text |
| C-004 | K. Kaasbjerg et al., Phonon-limited mobility in n-type single-layer MoS2 from first principles, PRB 85, 115317 (2012) | [5] | full text |
| C-005 | X. Li et al., Intrinsic electrical transport properties of monolayer silicene and MoS2 from first principles, PRB 87, 115418 (2013) | [6] | full text |
| C-006 | Y. Cai et al., Lattice vibrational modes and phonon thermal conductivity of monolayer MoS2, PRB 89, 035438 (2014) | not cited | full text |
| C-007 | M. Buscema et al., Large and tunable photothermoelectric effect in single-layer MoS2, Nano Lett. 13, 358 (2013) | [9] | full text |
| C-008 | H. Wang, C. Zhang, F. Rana, Surface recombination limited lifetimes of photoexcited carriers in few-layer transition metal dichalcogenide MoS2, Nano Lett. 15, 8204 (2015) | not cited | full text |
| C-009 | H. Shi et al., Exciton dynamics in suspended monolayer and few-layer MoS2 2D crystals, ACS Nano 7, 1072 (2013) | [26] | abstract |
| C-010 | Z. Nie et al., Ultrafast carrier thermalization and cooling dynamics in few-layer MoS2, ACS Nano 8, 10931 (2014) | [25] | abstract |
| C-011 | C. Hong et al., Engineering electrode interfaces for telecom-band photodetection in MoS2/Au heterostructures via sub-band light absorption, Light Sci. Appl. 12, 280 (2023) | [12] | full text |
| C-012 | Y. Liu et al., Approaching the Schottky-Mott limit in van der Waals metal-semiconductor junctions, Nature 557, 696 (2018) | [20] | abstract |
| C-013 | J. Sung et al., Long-range ballistic propagation of carriers in methylammonium lead iodide perovskite thin films, Nat. Phys. 16, 171 (2020) | nearest record to [21] | abstract |
| C-014 | E. Najafi et al., Super-diffusion of excited carriers in semiconductors, Nat. Commun. 8, 15177 (2017) | not cited | abstract |
| C-015 | Y.-K. Zhou et al., Transient superdiffusion of energetic carriers in transition metal dichalcogenides visualized by ultrafast pump-probe microscopy, Ultrafast Science 2022, 0002 (2022) | not cited | abstract |
| C-016 | A. Block et al., Tracking ultrafast hot-electron diffusion in space and time by ultrafast thermomodulation microscopy, Sci. Adv. 5, eaav8965 (2019) | not cited | full text |
| C-017 | P. G. Klemens, Anharmonic decay of optical phonons, Phys. Rev. 148, 845 (1966) | [23] | abstract |
| C-018 | B. K. Ridley, Hot phonons in high-field transport, Semicond. Sci. Technol. 4, 1142 (1989) | [24] | abstract |
| C-019 | Y. Zhang et al., Photothermoelectric and photovoltaic effects both present in MoS2, Sci. Rep. 5, 7938 (2015) | [10] | abstract |
| C-020 | J. A. Kulkarni et al., The current landscape of nucleic acid therapeutics, Nat. Nanotechnol. 16, 630-643 (2021) | occupies the pages cited for [14] | abstract |
| C-021 | L. A. Benítez et al., Tunable room-temperature spin galvanic and spin Hall effects in van der Waals heterostructures, Nat. Mater. 19, 170-175 (2020) | occupies the pages cited for [21] | abstract |
| C-022 | D. F. Swearer et al., Monitoring chemical reactions with terahertz rotational spectroscopy, ACS Photonics 5, 3097-3106 (2018) | occupies the page cited for [28] | abstract |
| C-023 | A. Block et al., Observation of giant and tunable thermal diffusivity of a Dirac fluid at room temperature, Nat. Nanotechnol. 16, 1195-1200 (2021) | nearest record to [14] | abstract |
| C-024 | A. Allain et al., Electrical contacts to two-dimensional semiconductors, Nat. Mater. 14, 1195 (2015) | [16] | abstract |
| C-025 | Z. Guo et al., Long-range hot-carrier transport in hybrid perovskites visualized by ultrafast microscopy, Science 356, 59 (2017) | [13] | abstract |
| C-026 | D. Kufer et al., Highly sensitive, encapsulated MoS2 photodetector with gate controllable gain and speed, Nano Lett. 15, 7307 (2015) | [8] | abstract |
| C-027 | K. J. Tielrooij et al., Generation of photovoltage in graphene on a femtosecond timescale through efficient carrier heating, Nat. Nanotechnol. 10, 437 (2015) | [22] | abstract |
| C-028 | D. H. Auston, Picosecond optoelectronic switching and gating in silicon, Appl. Phys. Lett. 26, 101 (1975) | [17] | abstract |

C-024 to C-026 were added during Phase 3, when claims C-03, D-05 and F-02 came to cite them. C-027 and C-028 were added in Phase 7: the sources had been opened for the record checks on [22] and [17] but had no entry.
