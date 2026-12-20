# Phase 5: Methods deep-dive

## Topic 1: I-V sweeps and how an asymmetry is defined

**What the paper does.** Continuous current sweeps through both polarities (±20 mA in Figs. 1b, 4a-c; 0 → +25 → −25 → 0 mA in Fig. 1c). The two sweep directions are labelled "I+ (forward)" and "I- (backward)". The asymmetry η (Eq. 1, p. 8) is computed within one sweep from the switching current on the positive side and the return current on the negative side.

**What standard practice requires.** The diode efficiency compares the critical currents for the two directions, and return currents are a separate pair [C-001, Eq. 7 and Fig. 1 caption]. In work on plain films the low return current is set aside as self-heating before the diode effect is evaluated from the switching currents [C-002].

**Assessment.** Gap in the analysis, sound in the raw data. The raw I-V curves are shown in full, for both sweep directions, and are clean enough to read every transition; Fig. 1 is vector data from which the plotted points can be recovered exactly. Those data show equal switching currents for the two polarities at 4.5 K and at 4 K in six fields, and equal return currents. The labelling of sweep directions as "I+" and "I-" and the pairing in Eq. 1 turn hysteresis into an apparent polarity asymmetry. No sweep starts from zero in each direction separately except in Fig. 1(c), which confirms the symmetry.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, E-02, F-02.

**What would close it.** A table of four currents per condition (switching and return, each polarity), the standard efficiency from like pairs, and the hysteresis parameter reported under its own name.

## Topic 2: The two-cryostat comparison as a controlled experiment

**What the paper does.** Measures "the same thin film" at a nominal 4.5 K in a conduction-cooled CCR and in a vapour-cooled 14 T system with "the same four-probe configuration" (pp. 3-4, Fig. 4a, b, Fig. 5), and attributes the difference to thermalization.

**What standard practice requires.** A comparison that changes one thing. Here that means showing the film is in the same state in both systems: same contacts and geometry, same normal-state resistance, same Tc on each system's thermometer, and the same switching current, which is reached from a dissipation-free state (P-22; no published benchmark was found for this, so it is the reviewer's judgement).

**Assessment.** Gap. Fig. 4 itself shows the state differs: the resistive branch is 7.4 Ω in the CCR and 2.7 Ω in the 14 T system, and the switching current is 12 to 14 mA against 4.0 ± 0.4 mA. The return current, 2 to 4 mA against 3.0 ± 0.4 mA, does not differ. The paper does not report R(T) in the second system, where each thermometer sits, the helium pressure, whether contacts were remade, or the order and dates of the runs. With these unknown, a warmer film, a different current path or a changed film explain Fig. 4(b) as well as better cooling does.

**Claims affected.** D-01, D-02, D-03, E-01, E-05, F-03, F-04.

**What would close it.** R(T) through the transition and I-V at matched reduced temperature in both systems with the same contacts; or a single-cryostat test in which only the cooling is changed (exchange gas in and out) while everything else stays fixed.

## Topic 3: The NbN control

**What the paper does.** Measures one 100 nm NbN film in the CCR at 10 K over ±20 mA (both sweep directions) and in the 14 T system at 12 K over ±4 mA (one sweep direction) (Fig. 4c, d). No growth conditions, Tc, R(T) or structural data are given for this film.

**What standard practice requires.** A control characterised like the sample it controls for, and measured under the same conditions in the two environments being compared (P-6, P-12, P-17).

**Assessment.** Partly sound, partly a gap. Sound: the CCR measurement shows that a second, unrelated material has the same switching-return hysteresis, which is real evidence that the behaviour is generic. Gap: the two NbN measurements differ in temperature, current range and sweep protocol. The second is a smooth, antisymmetric single sweep with no jump: it shows no hysteresis at 12 K up to 4 mA (so η = 0 by Eq. 1 there), but not that the cryostat suppressed the hysteresis seen at 10 K and 12 mA. The statement that NbN has no weak links is not backed by any data on this film.

**Claims affected.** B-10, D-03, D-04, D-05, D-06, D-07.

**What would close it.** NbN at 10 K, ±20 mA, both directions, in the 14 T system; and the film's R(T) and structure.

## Topic 4: Heat balance and the time domain

**What the paper does.** Argues qualitatively that Joule heating after switching keeps the film warm and lowers the return current, and that "finite thermal relaxation" and "sweep history" shape the response (p. 8). It quotes nominal cooling capacities for the two cryostats.

**What standard practice requires.** The self-heating account is standard [C-003, C-004]. Making it quantitative normally involves the dissipated power at the return point, the return current as a function of bath temperature (the linear hotspot model gives Ihs ∝ √(Tc − Tb) [C-009]), a thermometer on or near the sample, and a comparison of DC with pulsed or slower sweeps to expose any role of relaxation time (P-21).

**Assessment.** Gap. No power, temperature rise or thermal conductance is estimated; no time parameter is varied; the dwell time per step is not stated; the sample geometry (width, contact spacing, patterned or not) and contact resistances are not given, so neither a current density nor the possibility of heating at the current contacts can be assessed. The powers are easily read from the figures (Mo: 1.4 mW just after switching, about 0.12 mW at the return point; NbN: about 10 mW after switching), and such an estimate would have tested the argument. The cooling capacities are uncited, and the one for the CCR could not be verified (E-04); the paper rightly says nominal capacity is not the relevant quantity.

**Claims affected.** E-01, E-02, E-04, E-05.

**What would close it.** Return current against temperature in each cryostat; pulsed against DC I-V; sample geometry and contact resistances; a steady-state estimate of the film temperature from the measured powers.

## Topic 5: Structural characterisation of the Mo film

**What the paper does.** GI-XRD at a synchrotron beam line, room-temperature Raman at 532 nm, plan-view and cross-sectional SEM (Sec. 3.2, Fig. 3). Phases are assigned from peak labels.

**What standard practice requires.** The X-ray wavelength and incidence angle; observed against reference d-spacings for each phase (for example the MoO₂ cell [C-008]); for Raman, the set of characteristic lines of the phase named (α-MoO₃: 820 and 996 cm⁻¹ [C-007]); for a claim of nanoscale phase separation, a spatially resolved probe; for a film whose Tc is six times the bulk value, a composition measurement (P-11, P-23, P-24).

**Assessment.** Gap. The wavelength is not stated, so the indexing cannot be checked. Two wavelength-free checks fail: the labelled Mo (110) and (211) positions do not satisfy the bcc ratio and the "(110)" label sits on no maximum; and the five strong peaks follow the sequence of a single cubic phase (sin²θ ratios 3 : 3.96 : 7.89 : 10.84 : 11.84) while being assigned to MoO₂ and MoO₃. Cubic Mo nitride films made by room-temperature DC sputtering have the same Tc range and resistance ratio as this film [C-005, C-006]; with a base pressure of 3 × 10⁻⁶ mbar and a growth rate of 0.14 nm/s the residual-gas arrival rate is comparable to the metal arrival rate. This alternative is a hypothesis that a stated wavelength and a composition measurement would confirm or remove. The Raman evidence is one weak, broad hump. SEM is of good quality and shows a uniform granular film. The text describes the same SEM image as uniform and as patchy.

**Claims affected.** B-03, B-04, B-05, B-06, B-08, B-09. None of the headline claims depends on the phase assignment, because the paper's final position is that weak links are not the explanation.

**What would close it.** Wavelength and an indexing table; XPS or EDS composition with depth; cross-sectional TEM if the weak-link picture is to be kept.

## Topic 6: The thermal simulation

**What the paper does.** Runs Energy2D [34] on a stack with room-temperature material constants, an imposed temperature difference, no heat source, with and without convection, and compares sample-temperature curves over 30 s to 4 min (Sec. 3.2.5, Fig. 6). It states that no Joule source and no helium flow or cryogenic boundary conditions are modelled.

**What standard practice requires.** Properties at the operating temperature, the real geometry, the heat source and boundary conditions of the experiment (P-25; the reviewer's judgement, no benchmark source was read).

**Assessment.** Gap, partly disclosed. The limitations stated in Sec. 3.2.5 are stated candidly. The conclusion then says the simulations "reproduce the distinct equilibration dynamics of the two cooling configurations", which they cannot: they are at 0 to 50 °C, on time scales of minutes where the stack's own diffusion times with the paper's constants are about 3 ms (silicon) and 0.5 s (tape), with five equally thick layers drawn for layers whose stated thicknesses span 128 nm to 500 µm, and there is no measured dynamics to reproduce.

**Claims affected.** E-06, E-07.

**What would close it.** A steady-state heat-balance estimate at 4 K with Joule power in the film, or removal of the simulation from the argument.

## Topic 7: Replication, uncertainty and consistency of the record

**What the paper does.** Reports one Mo film and one NbN film, one sweep per condition, and no uncertainty on any number (Tc, thickness, η, cooling capacities). The methods give one sweep protocol; the figures show three (C-07). The text speaks of "films" in the plural.

**What standard practice requires.** The number of samples and repeats, and uncertainties on derived quantities (P-3, P-4, P-16).

**Assessment.** Gap, of limited consequence for the qualitative conclusions. The dominant uncertainty in η is the current step: with 2 mA steps the CCR value is 0.50 to 0.75, not 0.71; the percentage reduction "77.5%" is over-precise. The I-V curves themselves are free of visible noise at the plotted scale, as expected for millivolt signals on a nanovoltmeter, and Figs. 1(b), 2(b) and 4(a) are the same data set shown three times under the same label (4.5 K, CCR), which is legitimate. Whether the hysteresis is reproducible between cool-downs or samples is not shown.

**Claims affected.** C-04, C-07, F-03.

**What would close it.** Repeat sweeps, a second film of each kind, and step-limited uncertainties on the currents.

## Topic 8: Availability of data and analysis detail

**What the paper does.** Makes no statement on data or code. There is no supplementary material.

**What standard practice requires.** The data behind the main results in a repository, or a reason why not (P-1, P-2).

**Assessment.** Gap. In practice the vector figures allowed the Fig. 1 and Fig. 3 data to be recovered, which made this review's checks possible, but that is an accident of the file format; Fig. 4, the key comparison, is a raster.

**Claims affected.** none directly.

**What would close it.** The I-V and R(T) data files for both cryostats and the diffraction pattern with its wavelength.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell (η yes; indexing and simulation no) | C-03, C-04; Topics 5, 6 |
| P-3 | Uncertainties stated | departs | B-01, C-04, E-04; Topic 7 |
| P-4 | Uncertainties propagated | departs | C-04; Topic 7 |
| P-5 | Calibration and thermometry described | departs | B-01, B-04, D-01, E-05; Topics 2, 5 |
| P-6 | Control comparison | departs (controls exist but change several things at once) | D-01, D-04, D-06, B-10; Topics 2, 3 |
| P-7 | Alternatives tested by measurement | departs | B-03, B-09, E-01, F-04; Topics 2, 4 |
| P-8 | Processing steps described | complies | C-03 |
| P-9 | Independent lines of evidence | departs | B-08, D-03, E-01; Topic 4 |
| P-10 | Conclusions matched to results | departs | B-09, E-06, E-07, F-02, F-03, F-04 |
| P-11 | Value far from established value explained | departs | B-03; Topic 5 |
| P-12 | Same samples and conditions throughout | departs | B-08, C-07, D-02, D-04, D-07; Topics 3, 7 |
| P-13 | Derived numbers recomputable | complies (0.71, 0.16, 0.84, 77.5%, 4.4-fold all reproduce; "zero" follows from the antisymmetric single sweep of Fig. 4d) | C-04, D-05 |
| P-14 | Figures show what the text says | departs | B-05, C-01, C-02, C-05 |
| P-15 | Separate measurements show separate data | complies | Topic 7 |
| P-16 | Sample numbers and repeats stated | departs | F-03; Topic 7 |
| P-17 | Analysis and selection choices disclosed | departs | D-04, D-05, D-07; Topic 3 |
| P-18 | Scatter fits the measurement | complies | Topic 7 |
| P-19 | Asymmetry from like critical currents | departs | A-01, C-01, C-02, C-03, F-01, F-02; Topic 1 |
| P-20 | Polarity separated from sweep history | departs in the analysis; the data of Fig. 1(c) allow it | C-01, C-02, C-05, E-02; Topic 1 |
| P-21 | Self-heating recognised and quantified | recognised: complies; quantified: departs | A-03, E-01, E-03, E-05; Topic 4 |
| P-22 | Same sample state in both cryostats | departs | D-01, D-02, D-04, D-07, E-05; Topic 2 |
| P-23 | Diffraction wavelength and indexing | departs | B-03, B-04, B-05; Topic 5 |
| P-24 | Raman assignment by characteristic lines | departs | B-06; Topic 5 |
| P-25 | Simulation matched to the experiment | departs | E-06, E-07; Topic 6 |

## Effect on verdicts

No verdict changed. (Phase 7 later corrected the reading of Fig. 4(d) in Topic 3 and lowered the severity of D-05 to Minor; see `07_verification.md`.)
