# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; one item dropped, see below). Cards live in `references/checklists/core/`.

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the data behind Fig. 2B-D available, with a stated location? | Fig. 2; data statement |
| P-2 | C-AVAILABILITY | Is the analysis (event time-splitting, integration, differencing) described well enough to repeat? | Sec. II.B, II.C |
| P-3 | C-UNCERTAINTY | Does each reported quantity (temperatures, base temperature, 2.5 mm waist, 20~50 microseconds, spectral shift) carry an uncertainty? | Sec. II; Fig. 2 |
| P-4 | C-UNCERTAINTY | Are uncertainties carried to the conclusion drawn from the spectral shift? | Fig. 2D; Sec. II.C |
| P-5 | C-UNCERTAINTY | Is the calibration of the neutron instrument, the thermometry and the laser power at the sample described? | Sec. II |
| P-6 | C-CONTROLS | Is there a comparison in which the claimed effect is absent (laser off, same cycling)? | Fig. 2D |
| P-7 | C-CONTROLS | Is each ordinary alternative to the "cooling" reading tested by a measurement, not only argued? | Sec. II.C |
| P-8 | C-PROCESSING | Is each step from raw events to Fig. 2D (time-splitting, integration range, normalisation, subtraction) described? | Fig. 2D; Sec. II.C |
| P-9 | C-PROCESSING | Are unprocessed data shown or available next to the difference spectra? | Fig. 2D |
| P-10 | C-PROCESSING | Does the shift survive a change of integration range and reference frame? | Fig. 2D |
| P-11 | C-EVIDENCE | Is the evidence for the tier-3 "cooling" claim proportionate? | Sec. II.C |
| P-12 | C-EVIDENCE | Does more than one independent measurement support each headline claim? | Abstract; Sec. II.C |
| P-13 | C-EVIDENCE | Does each sentence of the abstract and conclusions trace to a result in the body? | Abstract; Sec. I, II.C |
| P-14 | C-EVIDENCE | Is any plotted or quoted value beyond an established limit? | Fig. 2; Sec. II |
| P-15 | C-CONSISTENCY | Does each quantity have one value wherever it appears (8 K vs 6/10 K; 16 ms vs 60 Hz; 8 pulses vs delays)? | Sec. II.C; Fig. 2 |
| P-16 | C-CONSISTENCY | Can derived numbers be recomputed (frame spacing, 8-frame period, beam irradiance)? | Sec. II.B, II.C |
| P-17 | C-CONSISTENCY | Does each figure show what the text says (Figs. 2 D-G; "spinon excitations"; "taken as a difference")? | Fig. 2; Sec. II.C |
| P-18 | C-CONSISTENCY | Where panels are separate measurements (2B, 2C; the eight traces of 2D), do they show different data? | Fig. 2 |
| P-19 | C-STATISTICS | Is the number of independent samples and runs stated? | Sec. II.C |
| P-20 | C-STATISTICS | Are conclusions based on effect size with uncertainty, not on appearance? | Fig. 2D |
| P-21 | C-STATISTICS | Are analysis choices (which pulses, which energy range, which reference) disclosed? | Fig. 2D |
| P-22 | C-STATISTICS | Does the scatter match counting statistics? | Fig. 2D |

Dropped: C-CONTROLS item 2 (protection against expectation: randomisation or blinding), which does not apply to a neutron instrument demonstration with one sample.

Techniques the paper uses: (a) fibre-coupled laser delivery into a cryostat; (b) laser-pump neutron-probe time-resolved inelastic scattering; (c) inelastic neutron spectroscopy of YbFeO3 and its interpretation through the spectral shift. Ad hoc items were written for all three.

| Item | Source | Question | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | ad hoc (b) | Does the paper separate laser heating from a nonequilibrium population, for example by comparing the creation and annihilation sides or against a laser-off run? | Fig. 2D; Sec. II.C | Hua et al., Rev. Sci. Instrum. 95, 033902 (2024), as arXiv:2310.10540 [C-004]; Hua et al., Nat. Commun. 17, 3535 (2026) [C-001] |
| P-24 | ad hoc (b) | Are the sample temperature under illumination, and the timing, length and repetition of the laser pulses relative to the neutron frames, stated? | Sec. II.A, II.C | [C-004], [C-001] |
| P-25 | ad hoc (b) | Is the achievable time resolution tied to the neutron pulse width of the instrument setting used, with a source? | Sec. II.B | [C-004], [C-001] (about 60 microseconds on HYSPEC) |
| P-26 | ad hoc (c) | Is the direction of the Yb mode shift tied to temperature by a calibrated temperature series across the spin-reorientation transition? | Sec. II.C | Nikitin et al., Phys. Rev. B 98, 064424 (2018) [C-003] |
| P-27 | ad hoc (b) | Is a laser-off, same-cycle control shown, to exclude frame-dependent instrument or background effects? | Fig. 2D | none needed: matter of logic; supported in practice by [C-004] |
| P-28 | ad hoc (a) | Are the absorption of the sample at the pump wavelength, the delivered power and the fibre transmission at low temperature given? | Sec. II.A | unverified judgement: no source opened |

## Part B: Reference triage

Record checks use `scripts/verify_citations.py` (Crossref) on the five references that have a DOI; all five records matched (author, year, title; for [4] the title is not given in the reference text, but author, year and the volume/article number 3535 match the opened article page). No notices were found on any record by the script or on the opened pages of [2] and [4].

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Awschalom et al., Nat. Photon. 12, 516 (2018) | one of several supports (background on rare-earth qubits and quantum memories) | Sec. I, p. 1 | matches | none found | low |
| [2] Kish et al., Nat. Commun. 16, 6594 (2025) | cited as support for "a new fiberoptic platform [2]" and for "Yb-based quantum materials [2] under time-dependent laser excitation" | Sec. I p. 1; Sec. II.C p. 2 | matches | none found | high (sole cited support for the platform claim, and the platform is a headline subject) |
| [3] Zaliznyak et al., J. Phys.: Conf. Ser. 862, 012030 (2017) | background (HYSPEC description) | Sec. II.B, p. 2 | matches | none found | low |
| [4] Hua, Winn, Sarkis et al., Nat. Commun. 17, 3535 (2026) | listed, never cited in the text; comparison and benchmark for any laser-pump neutron-probe claim | not cited | matches | none found | high (nearest prior work at the same instrument; used for alternatives and novelty) |
| [5] Peterson et al., Nucl. Instrum. Methods A 803, 24 (2015) | basis of a method (event-mode time stamps) | Sec. II.B, p. 2 | matches | none found | medium |
| [6] Kish et al., "Unpublished" | would hold the platform description | listed, never cited in the text | not checked (no identifier; unpublished) | n/a | high but cannot be read |

Incomplete or placeholder citations:
- [4] has no entry point in the text (never cited), and its entry gives no title.
- [6] is "Unpublished" and is not cited in the text; the platform description is therefore not available to a reader. The introduction cites [2] where [6] was presumably meant.
- The reference list numbers "[1]" twice in its first entry ("[1] [1] D. D. Awschalom...").
- Reference 5's venue string is garbled ("Accelerators, Spectrometers", Detectors and Associated Equipment").
- Text cites "[5]" for event mode; no citation is given for the neutron pulse widths, the base temperature of the Orange cryostat, the 8 K transition or the Yb absorption wavelengths.

Relevant work not cited (named sources, opened in this run):
- C. Hua et al., "Implementation of a laser-neutron pump-probe capability for inelastic neutron scattering", Rev. Sci. Instrum. 95, 033902 (2024) [C-004]: an earlier laser-pump neutron-probe setup at HYSPEC, with a synchronisation scheme like the one described here. A reader would expect it to be cited and compared with the fibre platform.
- S. E. Nikitin et al., "Decoupled spin dynamics in the rare-earth orthoferrite YbFeO3", Phys. Rev. B 98, 064424 (2018) [C-003]: the spectrum, the 7.6 K transition and the temperature dependence of the Yb mode that Fig. 2B, C and the "spinon" and "8K" statements rest on.

Reading list for Phase 4: [2] (high), [4] (high), [5], [1], [3] (read as far as access allows). [6] cannot be read.
