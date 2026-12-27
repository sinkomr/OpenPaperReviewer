# Phase 5: Methods

## Topic 1: Near-field spectroscopy and FDM inversion

**What the paper does.** Pseudo-heterodyne detection at the 4th or 5th harmonic, substrate normalisation, a Lorentz oscillator fitted through snompy with a layered model (§4.4, §4.5, SI 4). Fitted permittivities, radiative and non-radiative widths are inputs of a "recursive" fit.

**What standard practice requires.** Show data and fits, state which parameters are free, give uncertainties and a measured resolution [C-007].

**Assessment.** Sound: high-harmonic demodulation, approach curves (Fig. S1), energy sweeps in which the dispersive feature is visible without any fit. Gap: no fit is ever overlaid on a near-field spectrum from a strained position; no parameters, uncertainties or rejection rule; plotted energies in Figs. 2C and 5E run off scale at indents and pillars.

**Claims affected.** A-04, B-04, D-04, D-05.

**What would close it.** Spectra with fits at rim, apex and reference positions; a parameter table; the exclusion rule.

## Topic 2: Topographic background and controls

**What the paper does.** Bare-PMMA indent (Fig. S3), unstrained region (Fig. S5).

**What standard practice requires.** Background suppression shown where slopes are steep; the benchmark for pseudo-heterodyne suppression (Ocelic et al.) was not opened, so this rests on unverified judgement [C-008].

**Assessment.** Sound: a bare-substrate control exists and shows no dispersion. Gap: it shows large energy-independent contrast within 1 µm, is not passed through the fit, and there is no control on the pillar sample, where the apex data run opposite to the model.

**Claims affected.** A-05, B-06, D-05, D-08.

**What would close it.** Fit the control; compare harmonics; repeat on an hBN-covered pillar without WSe₂.

## Topic 3: From exciton energy to strain

**What the paper does.** A plate model with prescribed topography (SI 7) and −63 meV/% applied to ε_xx+ε_yy.

**What standard practice requires.** A coefficient matched to the strain measure and regime [C-001] [C-002], and attention to other causes of energy shifts.

**Assessment.** Sound: the elastic equations are the standard ones and the paper itself rejects full adhesion. Gap: the cited room-temperature coefficient is per biaxial percent but is applied to the strain trace (a factor of two against that source, largely offset by the 10 K value of −120 meV/%); no inversion of measured energies to strain; hBN cap not discussed.

**Claims affected.** C-03, C-04, C-08, D-03, E-05.

**What would close it.** A stated, matched conversion, a measured-strain map with uncertainty, Raman cross-check.

## Topic 4: Samples and comparison design

**What the paper does.** CVD WSe₂ indented on PMMA (two samples) against exfoliated, hBN-capped WSe₂ on SiO₂ pillars (one device).

**What standard practice requires.** A comparison that changes one thing at a time.

**Assessment.** Gap: material, cap, substrate and geometry all differ. Pillar height is given as about 80 nm (p. 7), 60–80 nm (p. 5), 60 nm (captions), while Fig. 5G shows about 69 nm.

**Claims affected.** D-10, D-09.

**What would close it.** Matched stacks; one measured pillar height.

## Topic 5: Replication and selection

**What the paper does.** One line of seven indents, one 2D map, two pillar rows, one modelled indent and pillar, one emitter per platform.

**What standard practice requires.** Counts of sites measured and agreeing, and how examples were chosen.

**Assessment.** Sound: the indent blueshift recurs across sites and samples. Gap: no counts or selection rule elsewhere.

**Claims affected.** E-01, E-02, E-03, D-05, B-07.

**What would close it.** A site table with outcomes.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data and analysis code [C-009].

**Assessment.** Gap.

**Claims affected.** C-03 (the code would decide it).

**What would close it.** A repository with line-scan data, fit code and strain solver.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and solver described | departs | Topic 3, C-02 |
| P-3 | uncertainties on energies | departs | B-04, Topic 1 |
| P-4 | assumptions propagated | departs | Topic 3 |
| P-5 | laser and height calibration | not enough detail to tell | Topic 1 |
| P-6 | null controls | departs | A-05, Topic 2 |
| P-7 | protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | alternative causes tested | departs | C-04, C-06 |
| P-9 | processing described | departs | Topic 1 |
| P-10 | raw spectra and fits | departs | Topic 1 |
| P-11 | robustness to fit choices | departs | Topic 1 |
| P-12 | evidence for SPE origin | departs | E-03 |
| P-13 | second method | departs | B-03, B-07, D-09 |
| P-14 | conclusions matched to results | departs | E-05, C-08 |
| P-15 | values beyond limits | complies | C-02: flagged as unphysical |
| P-16 | consistent values | departs | Topic 4, B-04 |
| P-17 | recomputable numbers | departs | B-04, D-04 |
| P-18 | figures show what text says | departs | D-04, C-07; Fig. S6 caption's shaded box absent |
| P-19 | separate data distinct | complies | D-07 |
| P-20 | number of independent units | departs | Topic 5 |
| P-21 | effects against scatter | departs | D-06 |
| P-22 | choice of examples | departs | Topic 5 |
| P-23 | scatter against precision | not enough detail to tell | Topic 1 |
| P-24 | artefact rejection on slopes | departs | Topic 2 |
| P-25 | measured resolution | departs | A-03 |
| P-26 | gauge factor convention | departs | C-03 |
| P-27 | lost versus out-of-window resonance | departs | C-06 |
| P-28 | g(2) fit and uncertainty | departs | E-01 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later revised C-03 (see `07_verification.md`).
