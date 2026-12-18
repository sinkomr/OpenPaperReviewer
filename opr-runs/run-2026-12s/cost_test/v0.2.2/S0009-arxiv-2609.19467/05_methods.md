# Phase 5: Methods deep-dive

## Topic 1: Growth and in-situ characterization of the starting films

**What the paper does.** MnTe(0001) films were grown by MBE on GaAs(111) (Northeastern; Methods p. 13) and, at Notre Dame, on SrF₂(111) and GaAs(111); the Northeastern film was characterized in a UHV-connected Nano-ESCA system (RHEED, PEEM, XPS, momentum microscopy; Fig. 2). Lattice parameters come from XRD and SAED (Fig. S3).

**What standard practice requires.** A starting surface whose chemistry is known before any exposure, so that later changes can be attributed to exposure [C-002 grows and characterizes similar films].

**Assessment.** Sound. The Northeastern film is shown to be crystalline, flat and free of detectable oxygen before exposure, and the lattice numbers recompute (A-01 to A-04). Gap: the Notre Dame films, the capped film and the crystals have no equivalent characterization, and the Te reference film's growth is not described.

**Claims affected.** A-01, C-05, F-06.

**What would close it.** A short description of the Te reference growth and surface characterization of the capped and SrF₂ films.

## Topic 2: Raman measurements as performed

**What the paper does.** 532 nm excitation with 3.2 mW at the sample, 50×/0.5 NA, on a Renishaw instrument (p. 14); other instruments for the Notre Dame, NIST and George Mason data (pp. 14–15). Fig. 5a uses a fresh spot per time point; Fig. 5b stays on one spot.

**What standard practice requires.** Stated dose and acquisition parameters, a check that the laser does not alter the sample, and replication; in ref. [23] a power series at one position showed laser damage producing new lines [C-001].

**Assessment.** Gap. Acquisition time, accumulations, spot size and spectral resolution are missing for the Northeastern Raman data, so the dose per spectrum in Fig. 5a is unknown (P-25). Power density is ≈2×10⁵ W/cm² by my estimate (F-04), four times the George Mason crystal measurement, and heating of tens to hundreds of kelvin cannot be excluded (assumptions in F-04). The NIST power series is described in Methods but not shown. No Raman measurement is made on a film that has never been in air, even though the paper has the equipment (a UHV-connected system and a vacuum-port arrangement mentioned on p. 12, data not shown).

**Claims affected.** C-01, C-03, C-04, F-01, F-04.

**What would close it.** Acquisition parameters for each spectrum, a power series at fixed dose, and the vacuum-window data.

## Topic 3: Control samples and comparisons

**What the paper does.** The capped film (Notre Dame, AlOₓ ≈6 nm), a Te/GaAs reference film (growth not described), and bulk crystals measured in vacuum after long air exposure (p. 15).

**What standard practice requires.** A control that differs from the test sample in one respect: capped and uncapped pieces of one film, same instrument, power and exposure time.

**Assessment.** Gap. The capped and uncapped traces in Fig. 5d come from different films, instruments and unstated conditions (C-05). Exposure time, which matters because even the uncapped film shows no bands before ≈50 min (Fig. 5a), is not given. The capped film's protective effect is cited to a paper that has no capping result (C-06), and the "expected" pristine spectrum it is compared with is cited to works that report the 120 and 140 cm⁻¹ lines as MnTe's own (C-07, Minor). The Te reference film supports the position match but is a different film on a different growth.

**Claims affected.** C-05, C-06, C-07, F-01.

**What would close it.** One film cleaved into capped and uncapped pieces, measured on one instrument with matched dose and exposure.

## Topic 4: XPS

**What the paper does.** Al Kα XPS of O 1s, Mn 2p₃/₂ and Te 3d₅/₂ at 0 min (UHV), 1 min, 1 hour and 10 days (Fig. 3); assignments from the literature; a Te/GaAs reference at 573.0 eV (Fig. S4).

**What standard practice requires.** Referenced binding energies, particularly for samples acquiring an insulating overlayer, component fits with stated constraints, and an attenuation analysis with stated mean free paths [C-012, C-013; both unverified judgement, records only].

**Assessment.** Gap with sound parts. The trends (oxygen within 1 min, loss of the Mn satellite, a Te peak that falls by a factor of ≈5 and moves ≈0.8 eV) are plain in the figure and the attenuation magnitude agrees with STEM (D-07). Missing: the exposure protocol, energy-scale referencing, fits, and any Te–O check beyond the plotted window (the window reaches 576 eV and shows no feature near the 575.4 eV Te–O position reported in [C-003]). The Te⁰ assignment is therefore plausible and not unique (D-06).

**Claims affected.** D-02, D-04, D-05, D-06, E-04.

**What would close it.** Referenced and fitted Te 3d and Mn 2p spectra for each exposure, with the exposure protocol.

## Topic 5: STEM-EDS

**What the paper does.** A FIB lamella of a film air-exposed for several weeks, Pt cap deposited after exposure, EDS maps and integrated profiles (Fig. 4).

**What standard practice requires.** Stated operating conditions, a quantification route, and a phase-sensitive measurement for a claim about chemical state [C-014; unverified, record only; and the paper's own admission on p. 11].

**Assessment.** Gap with a sound core. The FIB-artefact argument for the oxide is reasonable (E-05) and the Mn/O/Te profiles show Mn depletion under the oxide (E-02). The Te:Mn ratio is relative, unquantified and gives a ≈26–36 % excess over stoichiometry, not "mostly elemental Te" (E-04). No lamella thickness, voltage or counts are given, and no phase-sensitive measurement is shown. The film in Fig. 4 is not stated to be one of the films used for Raman or XPS, and the exposure time (weeks) is far from the Raman time scale (hours).

**Claims affected.** E-02, E-03, E-04, E-06, F-03.

**What would close it.** Phase identification of the near-surface layer and a statement of which film and exposure each technique used.

## Topic 6: Consistency between techniques

**What the paper does.** Links Raman (minutes to hours), XPS (1 min to 10 days) and STEM-EDS (weeks) into one mechanism.

**What standard practice requires.** Quantities from different techniques agree in scale, and time scales line up or the difference is explained.

**Assessment.** Partly sound. The XPS attenuation and the STEM oxide thickness agree in order of magnitude (D-07, with my stated assumption on mean free path). The time scales do not line up: the oxide forms within 1 min (XPS) but the Te-like Raman bands are not resolved until about 50 min (Fig. 5a), a gap the paper bridges by invoking laser-assisted nucleation; its text calls the 150 cm⁻¹ hump "consistent with the timescale of MnOx formation" (C-02) without noting this. The size check in F-01 (Raman efficiency of the Te layer required, ≥ about 3×10² to 10³ times that of MnTe's strongest line) is not addressed by the paper.

**Claims affected.** C-02, F-01, F-03, F-04.

**What would close it.** Raman, XPS and EDS on one film at matched exposure times, with a stated Raman efficiency for Te against MnTe.

## Topic 7: Statistics and replication

**What the paper does.** One time series on one film for Raman (Fig. 5a,c), one XPS series (Fig. 3), one lamella (Fig. 4), one capped film (Fig. 5d).

**What standard practice requires.** Stated numbers of independent samples, repeat series and uncertainties on plotted quantities.

**Assessment.** Gap. No error bars or repeats appear in Fig. 5c, Fig. 4f or Fig. 3; "(3)" and "(5)" are not defined; "markedly accelerated" is not tied to an uncertainty (C-04: fractional rates under the laser and at fresh spots are similar, absolute rates 2–4 times different, without spot-to-spot spread).

**Claims affected.** C-01, C-03, C-04, C-05, D-05.

**What would close it.** Repeat series on independent films and error bars from spot-to-spot spread.

## Topic 8: Data processing

**What the paper does.** Normalization of Fig. 1 traces to their 120 cm⁻¹ peak (stated); background and baselines for Fig. 5, S5 and the EDS profile integration are not described.

**What standard practice requires.** Each step stated, and raw data shown [processing card, C-PROCESSING].

**Assessment.** Gap. Fig. 5 appears to show unprocessed counts, which is useful. The EDS profile integration width and smoothing are not stated, and the Fig. 4e curves are smooth, with no noise visible, unlike the maps in Fig. 4b–d; this suggests smoothing, so the peak height of the ratio in Fig. 4f may depend on it (P-11, E-03).

**Claims affected.** E-03, E-04, B-02.

**What would close it.** The integration width and smoothing for Fig. 4e,f, and the unsmoothed profile.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "Available within the article and its supporting information" (p. 16). A full SI is supplied.

**What standard practice requires.** Data for the main results in a repository or a stated reason (C-AVAILABILITY).

**Assessment.** Gap. No repository; four measurements are "data not shown" (UHV XPS, vacuum-port Raman, high-resolution STEM, NIST power series).

**Claims affected.** C-10, D-08, E-06.

**What would close it.** Deposit the spectra and add the missing data to the SI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; C-10, D-08, E-06 |
| P-2 | Analysis repeatable | departs | Topics 2, 8; A-05 |
| P-3 | Uncertainties on quantities | departs | Topic 7; B-02, C-01, E-03 |
| P-4 | Uncertainties carried through | departs | Topic 7; C-04, E-03 |
| P-5 | Calibration described | departs | Topics 2, 4; D-01 |
| P-6 | Control where effect absent | departs | Topic 3; C-05, C-06, C-07 |
| P-7 | Protection against expectation | departs | Topic 7; C-03, E-02 |
| P-8 | Alternatives tested | departs | Topics 2, 3; F-01, F-02, B-06 |
| P-9 | Processing steps described | departs | Topic 8; B-03, D-05 |
| P-10 | Raw data shown | not enough detail to tell | Topic 8; B-01, E-06 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 8; E-03 |
| P-12 | Evidence for tier-3 claims | departs | F-01, F-02, F-04, F-05, F-06 |
| P-13 | Independent lines of evidence | complies | F-01 (Raman, XPS, EDS); departs for F-04, F-06 |
| P-14 | Conclusions matched to results | departs | F-05, G-03, G-04, G-07 |
| P-15 | Values beyond established limits | complies | B-02; D-06 |
| P-16 | Same samples and values throughout | departs | C-01, C-05; Topic 3 |
| P-17 | Numbers recompute | complies | A-03, A-04 |
| P-18 | Figures show what text says | departs | C-01; Fig. 3b "Mn⁴⁺" marker not discussed |
| P-19 | Separate measurements, separate data | complies | B-05, C-04 (Figs. 5a, 5b, S6 show different spectra) |
| P-20 | Sample size, unit of replication | departs | Topic 7; C-03, C-05, G-01 |
| P-21 | Effect sizes with uncertainties | departs | C-04; Topic 7 |
| P-22 | Analysis choices disclosed | departs | C-03; Topic 7 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-02, C-08, E-03 |
| P-24 | Intrinsic-origin tests (T_N, polarization, power) | departs | F-01, B-04, F-06 |
| P-25 | Laser dose or temperature controlled | departs | C-04, F-04; Topic 2 |
| P-26 | Fitted positions and widths | departs | B-02, B-03, F-02 |
| P-27 | XPS referencing and component fits | departs | D-02, D-04, D-06; Topic 4 |
| P-28 | XPS attenuation against STEM thickness | departs | D-07 (estimate here shows agreement) |
| P-29 | EDS quantification and resolution | departs | E-01, E-03, E-04 |
| P-30 | Phase of the Te-rich layer | departs | E-04, F-03 |

## Effect on verdicts

No verdict changed.
