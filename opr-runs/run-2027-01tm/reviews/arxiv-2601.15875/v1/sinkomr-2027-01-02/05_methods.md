# Methods deep-dive

## Topic 1: Where the current flows

**What the paper does.** Calls the SrTiO3 substrates "undoped, insulating" (p. 19) and converts four-terminal resistances to film resistivity. The substrates are annealed at about 1200 °C before growth at about 500 °C under As (p. 19).

**What standard practice requires.** Exclude substrate conduction when the substrate is SrTiO3 treated in vacuum at high temperature [C-002].

**Assessment.** Gap. No measurement of the substrate after growth, no film-removal test, no second substrate, no thickness series. The paper's refs [22] and [23] use the same substrate preparation and grow STM samples on Nb-doped substrates [C-013, C-014]. Ref. [22] also reports a thickness dependence for stoichiometric films on undoped SrTiO3 [C-013]; nothing comparable is shown for δ-rich films.

**Claims affected.** B-02, B-06, C-08, D-03, E-03, F-01.

**What would close it.** Remove the film and measure the substrate; grow the same recipe on a non-reducible substrate; vary thickness.

## Topic 2: Resistivity, RRR and extrapolation

**What the paper does.** RRR = ρ(300 K)/ρ(Tc,onset); T² fit to ρ(0) (p. 3, Fig. 2).

**What standard practice requires.** Stated geometry, thickness, fit range and uncertainties. T² resistivity alone does not identify the conductor [C-003].

**Assessment.** Gap: none of these stated; the extrapolated RRR is misstated by about a factor of six.

**Claims affected.** B-01 to B-06.

**What would close it.** A per-sample table of geometry, thickness, ρ(300 K), ρ(Tc), fit range and errors.

## Topic 3: Magnetoresistance and field geometry

**What the paper does.** Symmetrizes in ±H (Eq. 1); PPMS to 9 T and pulsed fields to 56 T; rotates from c to b and measures H∥a (Fig. 3).

**What standard practice requires.** Same sample across geometries; contact layout stated; disorder mechanisms tested [C-001, C-005].

**Assessment.** Sound in part: symmetrization is stated, the angle series is systematic, and a second film (#3) reproduces the ordering of the two orientations. Gap: contact layout, raw traces and current-flow checks are not given, and the parent-film control has no H∥I trace.

**Claims affected.** C-02 to C-06, E-02.

**What would close it.** Van der Pauw or Hall-bar geometry description, H∥a control on the parent film.

## Topic 4: Two-band analysis

**What the paper does.** Four parameters from low-field ρxy, ρ(0) and MR below 1.5 T, genetic algorithm, averaged (pp. 20-21, Fig. S7).

**What standard practice requires.** Fit errors, window dependence, and an identified sample whose ρ(0) is shown [C-010].

**Assessment.** Gap. Eq. (4) is printed with the mobilities exchanged in its first term: it should read (np μp² − ne μe²). With the fitted values the printed form gives about 0.05 μΩ·cm/T at 30 K against the measured 0.22, while the corrected form gives 0.22, so the fit evidently used the correct expression. The fitted parameters imply ρ(0) several times that of any δ ≈ 0.5 film shown.

**Claims affected.** D-02 to D-05.

**What would close it.** Report the fitted film's ρ(T), errors and window test; correct Eq. (4).

## Topic 5: Composition and samples

**What the paper does.** x and δ from flux calibration (p. 19); three named films and several others.

**What standard practice requires.** Measured composition and a sample table.

**Assessment.** Gap. STEM and XRD confirm structural change; δ is nominal; about twenty films in Fig. 2(c) are unidentified.

**Claims affected.** A-04, B-01.

**What would close it.** Composition analysis and a sample table.

## Topic 6: DFT

**What the paper does.** Jellium electron doping for bands; explicit Fe_i supercell for magnetic energies (p. 20).

**What standard practice requires.** State the electron count; use explicit dopants where band positions carry the argument; note correlation effects [C-007].

**Assessment.** Sound for a rigid-band illustration; gap as support for transport.

**Claims affected.** E-04, E-05, E-06.

**What would close it.** Supercell bands and correlation-corrected positions.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results deposited or available with reasons.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit the transport traces and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis repeatable | departs | Topic 4 |
| P-3 | consistent samples, values | departs | D-02, D-05 |
| P-4 | numbers recomputable | departs | B-04, D-05 |
| P-5 | figures match text | departs | C-05; Fig. S6 axis |
| P-6 | separate data distinct | not enough detail to tell | C-03; no duplication seen by eye |
| P-7 | controls | departs | B-06, C-05, C-06 |
| P-8 | alternatives measured | departs | B-06, E-02, E-03 |
| P-9 | evidence matches claim size | departs | E-03, F-01 |
| P-10 | independent evidence | departs | E-03 |
| P-11 | conclusions match results | departs | F-01 to F-03 |
| P-12 | values beyond limits | departs | B-05, B-06 |
| P-13 | processing described | complies | Topic 3; Eq. (1) |
| P-14 | raw data shown | departs | C-03 |
| P-15 | robust to processing | departs | B-03, D-03 |
| P-16 | sample numbers | departs | B-01 |
| P-17 | effect sizes, uncertainties | departs | Topic 2 |
| P-18 | selection disclosed | departs | Topic 5 |
| P-19 | scatter fits noise | not enough detail to tell | geometry unstated, so voltage levels cannot be computed |
| P-20 | uncertainties stated | departs | Topics 2, 4 |
| P-21 | uncertainties propagated | departs | Topic 4 |
| P-22 | calibration described | not enough detail to tell | Topic 5 |
| P-23 | substrate conduction excluded | departs | Topic 1 |
| P-24 | geometry and thickness justified | departs | Topics 1, 2 |
| P-25 | two-band reproduces identified film | departs | Topic 4 |
| P-26 | disorder MR tested | departs | E-02 |
| P-27 | composition measured | departs | Topic 5 |
| P-28 | explicit dopant in DFT | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed D-05; see 07_verification.md.)
