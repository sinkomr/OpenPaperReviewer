# Phase 5: Methods deep-dive

## Topic 1: Structural identification by STM

**What the paper does.** Topography, a Burgers circuit, line constructions and FFT angles (Fig. 2).

**What standard practice requires.** Calibrated scales and angles with uncertainties, checked against Frank's relation.

**Assessment.** Sound for the identification of edge dislocations: the printed scale bars reproduce a lattice period of 0.374–0.38 nm, close to a = 0.3773 nm [C-004], and the 5° panel obeys d = a/(2 sin θ/2). Gaps: the 3.8° label (about 5.7° by FFT of the two sides), 68.3° not reduced by the 90° symmetry, a 0.4 nm step for a 0.55 nm layer, and no statistics over boundaries.

**Claims affected.** A-03, A-04, A-06.

**What would close it.** Angles with uncertainties, a step profile with z calibration, a boundary-angle histogram.

## Topic 2: dI/dV spectroscopy

**What the paper does.** Lock-in spectra at 4.5 K; Methods give 20 mV rms "otherwise specified"; the point and line spectra (Figs. 3b,c,f, 4b,c) state no other value and no setpoints; the maps of Fig. 4d–i state 2.0 mV rms.

**What standard practice requires.** Modulation and setpoint per spectrum, and a resolution finer than the features discussed.

**Assessment.** Gap. 20 mV rms implies about 49 meV FWHM (semicircular kernel of half-width √2 × 20 mV), which is coarser than the structure visible in Figs. 3c and 4c. Either the spectra were taken with a smaller modulation or the features are broadened; the reader cannot tell. The qualitative change at cores (loss of the −0.2 eV peak, filled gap) is large and survives either reading.

**Claims affected.** C-04, B-02, E-01.

**What would close it.** A table of modulation and setpoint for every spectrum, and the setpoint of each map.

## Topic 3: Conductance maps

**What the paper does.** Maps at 20–80 meV with setpoint 0.1 V, 0.5 nA, 2 mV (Fig. 4d–i).

**What standard practice requires.** A setpoint chosen, or a normalisation applied, so that the energy dependence of contrast is not set by the tip height.

**Assessment.** Gap. With constant current at 0.1 V the integral of dI/dV from 0 to 100 meV is the same at every pixel, so contrast must change sign somewhere in that range. The reported 0–60 meV window is not separated from this.

**Claims affected.** C-03.

**What would close it.** Grid spectroscopy at two setpoints, or normalised conductance.

## Topic 4: Controls and replication

**What the paper does.** Compares cores with the surrounding film, step edges and screw cores.

**What standard practice requires.** A defect or boundary where the topological effect should be absent, and numbers of features measured.

**Assessment.** Gap. No trivial control; step edges and screw cores, offered as further topological cases, give similar spectra. No counts of boundaries, dislocations or films; "every edge dislocation" has no number.

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Spectra of non-dislocation defects and of equally strained regions; counts.

## Topic 5: Model

**What the paper does.** Monolayer DFT-derived tight binding, antiferromagnetic, nearest neighbour, ideal cut-and-glue dislocation.

**What standard practice requires.** The topological invariant and the symmetry that protects the states, for the system measured [C-001, C-003].

**Assessment.** Partly sound: in-gap levels localized at two dislocations are shown for the model. Gaps: no invariant or b·M analysis, no multilayer line-defect calculation, static magnetic order not found in the films as the paper describes them, no core reconstruction, no trivial control.

**Claims affected.** D-02, D-04, D-05, E-01, E-05.

**What would close it.** Weak indices of the multilayer and a 3D slab calculation with a dislocation line.

## Topic 6: Availability

**What the paper does.** A Supporting Information file is announced; no data or code statement.

**What standard practice requires.** Data and code, or a reason.

**Assessment.** Gap.

**Claims affected.** C-05, C-06, D-06 (supplement not obtained).

**What would close it.** Deposit spectra, maps and the tight-binding model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 1; A-04, A-06, C-07 |
| P-3 | Control without effect | departs | Topic 4 |
| P-4 | Alternatives tested | departs | E-01 to E-03 |
| P-5 | Processing described | not enough detail to tell | Topic 3 |
| P-6 | Evidence for tier-3 claims | departs | E-01, E-05 |
| P-7 | Conclusions within results | departs | A-08, F-02, F-03 |
| P-8 | Established limits | departs | A-06 |
| P-9 | Same values everywhere | departs | B-02, C-03, D-03 |
| P-10 | Numbers measured | departs | Topic 4 |
| P-11 | Energy resolution | departs | Topic 2 |
| P-12 | Setpoint effect | departs | Topic 3 |
| P-13 | Frank's relation | departs | Topic 1; A-02, A-04 |
| P-14 | b·M criterion | departs | Topic 5 |
| P-15 | Model matches samples | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
