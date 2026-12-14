# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards selected (paths relative to `skill/references/checklists/`):

- Core, all seven: `core/availability.md` (C-AVAILABILITY), `core/uncertainty.md` (C-UNCERTAINTY), `core/controls.md` (C-CONTROLS), `core/processing.md` (C-PROCESSING), `core/evidence.md` (C-EVIDENCE), `core/consistency.md` (C-CONSISTENCY), `core/statistics.md` (C-STATISTICS).
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): Tc claims from resistance.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe R(T) and I-V.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD films, thickness and strain.
- `physics/condensed-matter/xrd.md` (T-XRD): phase, lattice parameter and orientation claims.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): TEM thickness and "crystalline quality".
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): thermal history, sweep rate, field.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): two films, single runs.

Not selected: `physics/methods/cryogenics-thermometry.md` (its applies_when line is for measurements below about 4 K; the thermometry issue here is covered by ad hoc items P-27 to P-29). `physics/condensed-matter/ultrafast-spectroscopy.md` (no pump-probe or photoluminescence data). `physics/condensed-matter/phase-transitions.md` (the paper does not claim a thermodynamic transition or critical behaviour). Techniques with no card: continuous-wave laser illumination of a sample inside a cryostat (ad hoc items below).

The questions are condensed here; the cards carry the full text. Where an item was dropped as plainly not applicable it is listed at the end.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-5 available, and is the supplementary material (Note 1, S1-S7) supplied? | C-AVAILABILITY 1 | Data availability statement; all figures |
| P-2 | Is the analysis detail (Tc definitions, Rn choice, Tc0.5, derivatives) enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Sec. on Fig. 1g, 2d, 4 |
| P-3 | Does each reported quantity (Tc, Rn, lattice parameters, power density) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Tc values, c-axis values, power densities |
| P-4 | Is the laser power density calibrated and is it the power absorbed by the film or only incident? | C-UNCERTAINTY 3 | Fig. S2, all power axes |
| P-5 | Is there a comparison where the claimed effect should be absent (dark run, bare substrate, repeat run, reversed order of powers)? | C-CONTROLS 1 | Figs. 2, 3, 4 |
| P-6 | Were the order of powers, sweep direction and blinding fixed and stated? | C-CONTROLS 2, T-SAMPLE-ENVIRONMENT 2, 3 | Figs. 2g, 3c |
| P-7 | Is every ordinary alternative (heating, thermometer offset, contact or geometry artefact) tested by measurement, not only argued? | C-CONTROLS 3 | Dome I and II, mechanism |
| P-8 | Do the processed Tc values come with raw R(T) curves for every point plotted? | C-PROCESSING 2 | Fig. 2e vs 2g, 3b vs 3c |
| P-9 | Do the dome features survive other Tc criteria and another choice of Rn temperature? | C-PROCESSING 3 | Figs. 2f, 2g |
| P-10 | Is the evidence proportionate to the size of the tier-3 claims (phase diagram, nonequilibrium mechanism)? | C-EVIDENCE 1 | Domes, mechanism |
| P-11 | Is there more than one independent kind of evidence for the oxygen, carrier and lattice mechanisms? | C-EVIDENCE 2 | Abstract mechanism sentence |
| P-12 | Does each conclusion match a specific result stated no more strongly? | C-EVIDENCE 3 | Abstract, summary |
| P-13 | Is any value beyond an established limit (Tc, c-axis parameter, penetration depth)? | C-EVIDENCE 4 | Sec. on Fig. 1, p. 9 |
| P-14 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Tc, Rn baselines across Figs. 1-3, text vs figures |
| P-15 | Can quoted derived numbers be recomputed (photon energy, penetration fractions, power)? | C-CONSISTENCY 2 | 1.38 eV, one-fourth penetration, spot area |
| P-16 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2g vs text; Fig. 4a "two bumps"; Fig. 5 |
| P-17 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2b/2e, 1g/2, 3 |
| P-18 | Number of independent samples stated; what counts as a replicate? | C-STATISTICS 1, T-REPRODUCIBILITY 1, 2 | Whole paper |
| P-19 | Effect sizes with uncertainties against run-to-run baseline scatter | C-STATISTICS 2, 4 | Dome I (about 1 K), wavelength series (about 0.3 K) |
| P-20 | Analysis choices (which points and runs are shown) disclosed? | C-STATISTICS 3 | Omitted 833 mW/cm2 point |
| P-21 | Is zero resistance shown with residual resistance and the criterion for Tc stated? | CL-SUPERCONDUCTIVITY 1, 4 | Fig. 1g, 2g, 3c |
| P-22 | Is there agreement between probes (a bulk or shielding signal) for the shifted Tc? | CL-SUPERCONDUCTIVITY 3, 4 | Only resistive evidence offered |
| P-23 | Does the transition respond to field and current as expected, with the criterion stated? | CL-SUPERCONDUCTIVITY 5 | Fig. 4, Fig. 2h |
| P-24 | Which contacts carried current, are they ohmic under illumination, and is the excitation current stated and tested for heating? | T-TRANSPORT 1, 6 | R(T), Fig. 2h |
| P-25 | How was resistance converted to Rn and is the geometry stated? | T-TRANSPORT 2 | Rn values (ohm only) |
| P-26 | Is the current distribution under partial illumination uniform? | T-TRANSPORT 5 | Spot vs sample size |
| P-27 | Ad hoc: is the film temperature under illumination established (offset between thermometer and film), for example from the film's own R(T) or a second sensor? | ad hoc; benchmark C-006 (thermal and optical stimulation compared); otherwise unverified judgement | All power-series claims |
| P-28 | Ad hoc: is the absorbed power and the thermal path (film, substrate, grease, puck) quantified to give an expected temperature rise? | ad hoc; unverified judgement | Heat-dissipation paragraph, p. 10 |
| P-29 | Ad hoc: is the bolometric response of the film excluded as the cause of apparent Tc shifts under continuous light? | ad hoc; benchmark C-007 (bolometric component in 15-50 nm YBCO films under optical pulses) | Dome I and II |
| P-30 | Ad hoc: is the persistence or reversibility of the light effect tested (return to dark, thermal cycling)? | ad hoc; benchmark C-005 (persistent photodoping in YBCO) | Dome I |
| P-31 | Growth conditions fully stated (fluence, anneal, cooling, oxygen loading) and thickness measured on the films measured? | T-THIN-FILM-GROWTH 1, 2 | PLD paragraph |
| P-32 | Oxygen content of the films measured, not assumed? | T-THIN-FILM-GROWTH 4 | "Optimally doped", mechanism |
| P-33 | Strain state measured with in-plane and out-of-plane parameters? | T-THIN-FILM-GROWTH 5 | c-axis 11.714 vs 11.697 A |
| P-34 | Is the signal shown to come from the film, with a bare-substrate control under light? | T-THIN-FILM-GROWTH 7 | "Not substrate" claim |
| P-35 | Every XRD peak assigned, a-axis and secondary phases quantified, and epitaxy shown by more than a symmetric scan? | T-XRD 1, 2, 8 | Fig. 1e, 99.95% |
| P-36 | Peak position and angle calibration for the lattice-parameter differences claimed | T-XRD 4 | 0.017 A difference |
| P-37 | Do TEM images support "crystalline quality" and thickness, and how representative is the field of view? | T-ELECTRON-MICROSCOPY (thin-film items) | Fig. 1b-d |
| P-38 | Thermal and field history, sweep rate and direction stated; hysteresis between sweeps shown? | T-SAMPLE-ENVIRONMENT 2, 3 | R(T) series |
| P-39 | Is the field direction, and the field at the sample, stated? | T-SAMPLE-ENVIRONMENT 1 | 9 T data |
| P-40 | Is the best sample the typical one, and do independent preparations show the effect? | T-REPRODUCIBILITY 1, 2, 3 | 300 nm and 15 nm films |

Dropped: T-TRANSPORT items 3 and 4 (Hall effect, not measured); T-THIN-FILM-GROWTH items 3, 6 and 8 (no in situ probe, no claim about an abrupt interface, no ALD); T-XRD items 3, 5, 6 and 7 (no intensity, size, refinement or phase-fraction analysis other than the 99.95% figure, which is P-35); T-SAMPLE-ENVIRONMENT items 4 and 5 (no strain cell, atmosphere not an issue beyond oxygen history, covered in P-30); CL-SUPERCONDUCTIVITY items 2 and 6 (no magnetization data; single known phase).

## Part B: Reference triage

All 23 references were looked up in Crossref with `skill/scripts/verify_citations.py` (output saved in the work folder). Every record matches as cited by first author, year and title (refs 6, 7, 8, 10, 11, 12 and 14 had titles that the script could not compare automatically; the titles were compared by hand and agree). Reference 7 is cited without an article number (Phys. Rev. Mater. 3, 114806). No record carried a correction or retraction flag in the Crossref data returned by the script. Notices on the publisher pages were not opened.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 7 Hartman | Source of key numbers (formation energies 1.35-1.91 eV) and vacancy sites; basis for the 900 nm "matches vacancy energy" conjecture | Intro p. 2; p. 10 | matches | none found | high |
| 9 Markowitsch 2004 | Sole outside support for Dome I ("also confirmed in previous work") | p. 10 | matches | none found | high |
| 14 Tolpygo | Cited for apical phonon mode and for "oxygen vacancy formation in the visible laser range" | pp. 2, 11 | matches | none found | high |
| 20 Yang | Sole support for "low concentration of oxygen defects" from absent photovoltage | p. 7 | matches | none found | high |
| 21 Li | Source of the 70-80 nm penetration depth, which drives the Fig. 4 interpretation | p. 9 | matches | none found | high |
| 22 Kadin, 23 Walko | Support for photon-induced vortex-antivortex pairs behind the two-bump interpretation and the Dome II story | pp. 9, 10 | matches | none found | medium |
| 18 Il'in, 19 Stockhausen | Support for hot-spot formation "under light illumination" in the I-V discussion | pp. 6-7 | matches | none found | medium |
| 17 Tafuri | Support for weak-link and multiple-region explanation of hysteretic I-V | p. 6 | matches | none found | low |
| 11 Markowitsch 2009, 10 Federici | Support for light-enhanced Tc in underdoped YBCO | p. 2 | matches | none found | medium (read as part of G-05) |
| 12 Kaiser, 13 Hu | Transient photoinduced coherence | p. 2 | matches | none found | low (abstracts read) |
| 3 Cava | Source of the delta values | p. 2 | matches | none found | low |

Background, low priority, record matches and no notice found: refs 1, 2, 4, 5, 6, 8, 15, 16. Ref 15 and 16 (T* and the pseudogap) are used for the pseudogap temperature in Fig. 1f.

Incomplete citations: none found; every superscript maps to an entry. Reference 7 lacks its article number; reference 14 is cited also for apical-mode phonons (p. 2) although its title concerns irradiation defects.

Relevant uncited work (each opened in this run, abstracts only): Liu et al., Appl. Phys. Lett. 67, 3022 (1995), a continuous-wave laser illumination study of a YBCO film in which thermal and optical stimulation give an identical superfluid response at 0.6 Tc (C-006), and Probst et al., Phys. Rev. B 85, 174511 (2012), which finds a bolometric component in the optical response of 15-50 nm YBCO films (C-007). A reader would expect a discussion of the bolometric response of YBCO films, which are used as transition-edge bolometers, when continuous illumination is applied near Tc.

Reading list for Phase 4: refs 7, 9, 11, 14, 18, 19, 20, 21, 22, 23.
