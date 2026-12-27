# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523, v1 (29 October 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a sputtered 128 nm Mo film shows different switching currents for positive and negative current in one cryostat and much less difference in another, and explains this by Joule heating and cooling. The hysteresis is real, and the warning not to read it as an intrinsic superconducting diode effect is right. The polarity asymmetry itself is absent from the data, within the current step. In Figs. 1b, 1c and 4a the film leaves the superconducting state at the same current in both directions (±12 mA at 4.5 K, ±17 mA at 4 K). A single sweep looks lopsided because the film goes normal at a high current and returns at a low one, and the paper's figure of merit compares those two currents (B-02, C-03). The comparison between cryostats does not isolate cooling either: the switching current fell threefold and the normal-state resistance by a factor of 2.7, and neither change is mentioned (C-01, C-04).

**In plain language.** A superconductor carries current without resistance up to a limit. Once past the limit it heats up, so the current must drop well below the limit before resistance vanishes again. The paper treats the gap between these two currents as a difference between current directions. Its own plots show the same limit in both directions, so there is no pronounced diode-like effect to explain, only ordinary switching with memory.

## 2. What the paper establishes

- The Mo film becomes superconducting between 5.4 and 5.8 K, far above bulk Mo (A-01), and is continuous and about 128 nm thick (A-07).
- Its I-V curves in the closed-cycle refrigerator are strongly hysteretic: switching at 12-14 mA, return at 2-4 mA (B-01). The switching current falls from 17 to 12 mA between 0 and 0.5 T (B-04).
- By the paper's own measure, the hysteresis is much smaller in the 14 T system (C-02), and the stated numbers can be reproduced from the figures.
- Heating hysteresis is well established in superconducting films (F-05), and these data are a clear case of hysteresis that is not nonreciprocity (F-02).
- In the thermal model, adding convection speeds equilibration (E-01).

Two choices of method help the reader: both sweep directions are plotted for Mo in both systems, and a second material was measured in the CCR. The paper also states the limits of its simulation and of its weak-link evidence.

## 3. Main problems

### 3.1 Critical

#### I-1: The switching currents are the same for both polarities (B-02, B-03, C-03, C-05, D-03, F-01)

The paper says "the switching currents differ between the two current polarities" (p. 4). Read from the figures, the jump out of the superconducting state starts at:

| Data | Positive | Negative | Reading uncertainty |
|---|---|---|---|
| Mo, CCR, 4.5 K (Fig. 1b, 4a) | 12 mA | 12 mA | 0.2 mA |
| Mo, CCR, 4 K, 0 T (Fig. 1c) | 17 mA | 17 mA | 0.3 mA |
| Mo, CCR, 4 K, 0.5 T (Fig. 1c) | 12 mA | 12 mA | 0.3 mA |
| NbN, CCR, 10 K (Fig. 4c) | 11.5 mA | 12 mA | 0.3 mA |

No difference exceeds the current step (1-2 mA for Mo, about 0.5 mA for NbN). A diode effect smaller than the step, an efficiency of up to about 8% at 4.5 K or 3% at 4 K for Mo, is not excluded; a pronounced one is. The backward sweep is the mirror image of the forward sweep, which is what a reciprocal, hysteretic film gives.

The paper does say that the asymmetry is not direct evidence of unequal intrinsic critical currents (p. 8), but it still reports and quantifies one. Its eta (Eq. 1, p. 8) uses the usual diode formula, but takes for Ic- the current at which the film returns to the superconducting state. For Fig. 4a this gives (12 - 2)/(12 + 2) = 0.71, the stated value. The standard efficiency compares the critical currents of the two directions [C-001] and gives (12 - 12)/(12 + 12) = 0. Eta is therefore a measure of hysteresis width.

What follows: the claim of polarity-dependent switching is contradicted (B-02), also in a magnetic field (B-03) and for NbN (C-05). The account of the asymmetry by relaxation, sweep history and boundary conditions (D-03) has only the sweep history left to explain. The message that heating can generate diode-like transport (F-01) narrows to this: hysteresis can be mistaken for a diode effect if unlike transitions are compared.

Resolved by: switching currents from repeated ramps starting at zero, at each polarity, with their spread, and eta recomputed with the standard definition.

### 3.2 Major

#### I-2: The comparison between cryostats does not isolate cooling (C-01, C-04, D-01, D-04, E-03, F-03)

For the same film at the same nominal 4.5 K, Fig. 4a and 4b differ in two ways the paper does not mention.

- The resistance at 20 mA is 7.4 ohm in the CCR and 2.7 ohm in the 14 T system. The contacts, the current path or the state of the film changed (C-04).
- The switching current is 12-14 mA in the CCR and 4-5 mA in the better-cooled system. Below switching the film dissipates almost nothing, so better cooling cannot lower this current. A different film temperature, trapped flux or another current path could.

A lower switching current and resistance also mean less heat after switching, about 0.07 mW against 1.5 mW, so less hysteresis is expected in the 14 T system whatever the cooling. Heating remains a plausible source of the hysteresis in the CCR: with an assumed tape conductivity of 0.01 W/(m K), 1.5 mW warms the film by about 1.2 K, close to the 1.3 K between bath and Tc. No film temperature or thermalization time was measured, although the text says faster thermalization was "observed experimentally" (E-03). For the same reason the conclusion that the response is not due solely to weak links is not shown; only the part about a diode mechanism holds (D-04).

Resolved by: I-V curves in one cryostat and one mounting with exchange gas as the only variable, plus sweep-rate or pulsed data.

#### I-3: The NbN control changes temperature and range, and shows one sweep (C-06, C-07, C-08, D-05)

NbN was measured at 10 K to ±20 mA in the CCR and at 12 K to ±4 mA in the 14 T system, though the methods say "identical electrical conditions". At 12 K the film is closer to its transition, whose temperature is not given, and less hysteresis is expected in any cryostat. Fig. 4d shows the forward sweep only, although the text refers to both, so "no appreciable hysteresis" cannot be judged, and eta of zero comes from a smooth curve with no switching event. The CCR data do support a cause that is not specific to Mo.

Resolved by: both sweeps at 10 K over 20 mA in the 14 T system, and R(T) of the NbN film.

#### I-4: The simulation does not represent either cryostat (E-02)

The model runs between 0 and 50 deg C with room-temperature properties and no Joule heating, and follows minutes of warming from a hot plate. The paper says that it does not model the cryogenic conditions (p. 10), but the conclusion says it reproduces "the distinct equilibration dynamics of the two cooling configurations". No such dynamics were measured.

Resolved by: a model at 4.5 K with about 1 mW in the film and cryogenic properties, compared with a measured film temperature.

#### I-5: The main phase of the film is not securely identified (A-04)

The wavelength is not given. The ratios of sin(theta) for the five sharp peaks in Fig. 3a are 1, 1.148, 1.623, 1.900 and 1.987, each within 1% of the values for one face-centred cubic phase: 1, 1.155, 1.633, 1.915 and 2.000. The paper assigns these peaks to two oxides. A cubic Mo compound is a candidate the paper does not discuss: sputtered cubic Mo2N has Tc between 4.2 and 7.95 K [C-006]. This is an inference from peak positions read off the figure, not an identification. It matters because the film is presented as an elemental superconductor with oxide weak links. The conclusions about hysteresis do not depend on it; the oxide basis for weak links does.

Resolved by: the wavelength, a refinement that includes cubic Mo2N, and a nitrogen and carbon analysis.

## 4. Minor and cosmetic points

- The cause of the raised Tc is named but not tested (A-02).
- The text gives the prominent XRD peaks to Mo; the figure labels them MoO2 (A-03).
- The Raman hump is broad and the 992 cm-1 line of crystalline MoO3 is absent (A-05).
- Grains are not resolved in the SEM image as printed (A-06).
- Oxide weak links are a proposal, as the paper says (A-08); the NbN film's lack of them is assumed (C-09).
- The stated 1 mA step does not fit Fig. 1b and 4a (B-05).
- A role for relaxation time, as against steady heating, is not tested (D-02).
- The cooling power of the CCR has no source and looks high (D-06, unverified).
- Reference [15] should be [27] for the 2007 proposal, and the 2009 Py/Nb work is cited as a 2010 paper (F-04).
- "Intrinsic" and "observed" switching current densities carry the same symbol, Jsw (p. 8 and 11).
- Fig. 2b repeats the forward sweep of Fig. 1b without saying so, and its caption mentions two branches where one is shown.

## 6. References

- [3] defines the diode efficiency in terms of the critical currents of the two directions; Eq. 1 uses the same formula for a different pair of currents.
- [31]: only the abstract was read. It concerns MoO2, and does not settle whether the paper supports the MoO3 assignment.
- [32] and [33] could not be read. The statement they are cited for is confirmed by other work [C-002, C-003].
- Earlier work on sputtered Mo films with Tc up to 5.5 K [C-004] and on granular Mo with an oxide-containing matrix [C-005] is not cited.

## 7. Methods

- I-V measurement: both sweep directions shown, which is sound; unlike transitions compared, coarse steps, no repeats.
- Cryostat comparison: a good idea, but resistance and switching current also changed.
- NbN control: useful in the CCR; not usable in the 14 T system.
- Phase identification: no wavelength, reference patterns or composition.
- Thermal evidence: no measured thermal quantity; the model's limits are stated but dropped in the conclusion.
- Replication and data: one film of each material, no uncertainties, no data statement.

## 8. What would settle the open questions

1. **Smallest set for the Critical finding:** switching currents for both polarities from repeated ramps starting at zero current, with the standard eta. The existing data already allow a first answer.
2. I-V curves of one mounted film in one cryostat, with exchange gas pressure as the only variable.
3. Return current against sweep rate, or pulsed I-V, to test heating directly.
4. R(T), tap spacing and film width for each mounting, to explain 7.4 against 2.7 ohm.
5. NbN at one temperature and range in both systems, with both sweeps.
6. X-ray wavelength, refinement and N/C/O analysis of the Mo film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Tc about 5.8 K | established |
| B-01: hysteresis in the CCR | established |
| B-02: switching currents differ between polarities | contradicted |
| C-01: more symmetric in the better-cooled system | established in part |
| D-01: difference due to Joule heating and thermal relaxation | established in part |
| D-03: asymmetry due to relaxation, sweep history and boundaries | established in part |
| D-05: NbN supports the electrothermal reading | established in part |
| F-01: heating generates apparent diode-like transport | established in part |
| F-02: thermal switching must be told apart from nonreciprocity | established |
| F-03: thermalization is a critical parameter for diode tests | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition temperature | 2 | Supported | none | High |
| A-02 | Cause of the enhanced Tc | 2 | Partially Supported | Minor | Medium |
| A-03 | Which phase gives the prominent peaks | 1 | Contradicted | Minor | High |
| A-04 | Phase identification | 2 | Partially Supported | Major | Medium |
| A-05 | Raman hump | 1 | Partially Supported | Minor | Medium |
| A-06 | Granular morphology | 1 | Partially Supported | Cosmetic | Medium |
| A-07 | Film thickness | 1 | Supported | none | Medium |
| A-08 | Oxide weak links | 2 | Unsupported | Minor | High |
| B-01 | Hysteresis in the CCR | 1 | Supported | none | High |
| B-02 | Different switching currents for the two polarities | 2 | Contradicted | Critical | High |
| B-03 | Asymmetry persisting in field | 2 | Contradicted | Major | High |
| B-04 | Critical current falls with field | 1 | Supported | none | High |
| B-05 | Current step | 1 | Partially Supported | Minor | Medium |
| C-01 | More symmetric response in the 14 T system | 2 | Partially Supported | Major | High |
| C-02 | Values of eta for Mo | 2 | Supported | none | High |
| C-03 | Eta as a measure of diode-like shift | 2 | Partially Supported | Major | High |
| C-04 | Same measurement configuration | 2 | Unsupported | Major | High |
| C-05 | NbN in the CCR | 2 | Partially Supported | Major | High |
| C-06 | No hysteresis in NbN in the 14 T system | 2 | Unsupported | Major | High |
| C-07 | Identical electrical conditions for NbN | 2 | Contradicted | Major | High |
| C-08 | NbN eta falls to zero | 2 | Unsupported | Major | High |
| C-09 | NbN lacks weak links | 2 | Unsupported | Minor | Medium |
| D-01 | Attribution to Joule heating and thermal relaxation | 2 | Partially Supported | Major | High |
| D-02 | Residual heating lowers the return current | 1 | Partially Supported | Minor | Medium |
| D-03 | Origin of the polarity asymmetry | 2 | Partially Supported | Major | High |
| D-04 | Not solely an intrinsic mechanism | 2 | Partially Supported | Major | High |
| D-05 | NbN supports the electrothermal reading | 2 | Partially Supported | Major | High |
| D-06 | CCR cooling capacity | 1 | Unsupported | Minor | Low |
| E-01 | Simulated equilibration is faster with convection | 1 | Supported | none | High |
| E-02 | Simulation reproduces the two cryostats | 2 | Unsupported | Major | High |
| E-03 | Faster thermalization observed experimentally | 2 | Unsupported | Major | High |
| F-01 | Heating generates apparent diode-like transport | 2 | Partially Supported | Major | High |
| F-02 | Need to separate thermal switching from nonreciprocity | 1 | Supported | none | High |
| F-03 | Thermalization is a critical parameter | 2 | Partially Supported | Major | High |
| F-04 | 2007 proposal of a Josephson diode | 1 | Partially Supported | Cosmetic | High |
| F-05 | Known electrothermal feedback | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Nadeem, M. S. Fuhrer, X. Wang, The superconducting diode effect, Nature Reviews Physics 5, 558-577 (2023) | full_text | confirmed |
| C-002 | W. J. Skocpol, M. R. Beasley, M. Tinkham, Self-heating hotspots in superconducting thin-film microbridges, Journal of Applied Physics 45, 4054-4066 (1974) | abstract | confirmed |
| C-003 | H. Courtois, M. Meschke, J. T. Peltonen, J. P. Pekola, Origin of Hysteresis in a Proximity Josephson Junction, Physical Review Letters 101, 067002 (2008) | abstract | confirmed |
| C-004 | S. Sharma, E. P. Amaladass, N. Sharma, V. Harimohan, S. Amirthapandian, A. Mani, Enhanced superconductivity and superconductor to insulator transition in nano-crystalline molybdenum thin films, Physica B 514, 89-95 (2017) | full_text | confirmed |
| C-005 | S. Sharma et al., Studies on DC transport and terahertz conductivity of granular molybdenum thin films for microwave radiation detector applications, arXiv:2007.13094 (2020) | abstract | confirmed |
| C-006 | N. Haberkorn, S. Bengio, S. Suárez, P. D. Pérez, M. Sirena, J. Guimpel, Effect of the nitrogen-argon gas mixtures on the superconductivity properties of reactively sputtered molybdenum nitride thin films, arXiv:1708.05219 (2017) | full_text | confirmed |
| C-007 | S. A. Ali et al., Helicity-selective Raman scattering from in-plane anisotropic α-MoO3, arXiv:2107.12097 (2021) | full_text | corrected |
| C-008 | H. Wu et al., Ultrathin Molybdenum Dioxide Nanosheets as Uniform and Reusable Surface-Enhanced Raman Spectroscopy Substrates with High Sensitivity, Small 14, 1802276 (2018) | abstract | confirmed |
| C-009 | J. Hu, C. Wu, X. Dai, Proposed Design of a Josephson Diode, Physical Review Letters 99, 067004 (2007) | abstract | confirmed |
| C-010 | G. Hu et al., Tunable zero-field superconducting diode effect in two-dimensional ferromagnetic/superconducting Fe3GeTe2/NbSe2 heterostructure, Nano Research 18, 94907068 (2025) | metadata | unverified |
| C-011 | G. Carapella, P. Sabatino, G. Costabile, Bistable Abrikosov vortex diode made of a Py-Nb ferromagnet-superconductor bilayer structure, Applied Physics Letters 94, 242504 (2009) | metadata | unverified |
| C-012 | G. Carapella, P. Sabatino, G. Costabile, Asymmetry, bistability, and vortex dynamics in a finite-geometry ferromagnet-superconductor bilayer structure, Physical Review B 81, 054503 (2010) | metadata | unverified |
| C-013 | A. V. Gurevich, R. G. Mints, Self-heating in normal metals and superconductors, Reviews of Modern Physics 59, 941-999 (1987) | metadata | unverified |
| C-014 | J. Viña et al., Self-heating effects on the transition to a highly dissipative state at high current density in superconducting YBa2Cu3O7-δ thin films, Physical Review B 68, 224506 (2003) | metadata | unverified |
| C-015 | Sumitomo (SHI) Cryogenics, RDK-101D(L) 4K Cryocooler Series, product page | none | unverified |

## Appendix C: Limits of this review

- All currents and voltages were read from published figures; no raw data are available. Reading uncertainties are given.
- Six sources are unverified (C-010 to C-015). C-010 to C-012 are used only for title and year; [32] and [33] (C-013, C-014) were not read; the cold-head capacity (C-015) comes from a search summary, because the maker's page could not be opened. No Critical or Major finding rests on them.
- Reference [31] and several outside sources were read as abstracts only.
- The heating estimate assumes a tape conductivity and ignores contact resistance; it is an order of magnitude.
- The paper has no supplementary material and no data statement.
