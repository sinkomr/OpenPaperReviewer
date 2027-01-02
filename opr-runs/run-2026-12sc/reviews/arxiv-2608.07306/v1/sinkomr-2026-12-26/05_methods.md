# Phase 5: Methods deep-dive

## Topic 1: Qubit T1 measurement

**What the paper does.** T1 sampled for about 20 h on four transmons; histograms of Qi = 2πf T1; bootstrap 68 % intervals (Table I, Fig. 2).

**What standard practice requires.** Fit and rejection rules, number of repetitions, and T2 beside T1 where coherence is claimed [C-001].

**Assessment.** Sound for the order of magnitude of T1: the long record shows the spread, and Table I's arithmetic checks. Gap: no fit model, sequence, exclusion rule or repetition count; no T2; bootstrap treatment of time correlation not described.

**Claims affected.** B-01, B-02, E-03.

**What would close it.** State the fits and cuts; add Ramsey and echo T2.

## Topic 2: Resonator loss extraction

**What the paper does.** Qi at 10 to 100 photons for about 75 resonators, shown as box plots (Fig. 3f).

**What standard practice requires.** Fit model, coupling Q, photon-number estimate, and power or temperature dependence to separate two-level-system loss from other loss [C-005, C-003].

**Assessment.** Sound: many resonators and two chips per step, spread shown, not only a best device. Gap: no fit model, no power or temperature dependence, resonator count per box and per chip not given.

**Claims affected.** C-02, C-08, C-09, C-12.

**What would close it.** Power and temperature sweeps of Au-covered and Au-removed resonators, with per-chip values.

## Topic 3: Process-split controls

**What the paper does.** Bare NbTiN, NbTiN/Au, full process with and without bumps, and Au stripped (Fig. 3).

**What standard practice requires.** Splits that change one thing at a time.

**Assessment.** Sound and the strongest part of the work: the Au strip raises Q about 14-fold, and the bump-shorted resonators test series resistance directly. Gap: stripping Au removes surface, film and buried interface together; Step 1 is scattered over a factor of 35; no qubit-level split.

**Claims affected.** C-08 to C-11, D-07, E-02.

**What would close it.** Au thickness series, in-situ Au, and qubits with Au removed from field regions.

## Topic 4: Participation simulation

**What the paper does.** 2D finite-element participation of a 5 nm, permittivity-10 Au metal-air layer (App. D, Table II, Fig. 4).

**What standard practice requires.** Simulate the measured geometry and derive the loss tangent from Q and participation [C-005].

**Assessment.** Gap: the tabulated flip-transmon has a 42 um gap against 300 um built; Fig. 4 uses the 300 um value for the data; the loss-tangent lines are off by about 15; no bump participation; MS and SA neglected, with no bound on them.

**Claims affected.** D-01, D-04, D-05, D-07, E-01, E-02.

**What would close it.** Rerun for the built geometry and publish the script that draws Fig. 4.

## Topic 5: Interconnect characterisation

**What the paper does.** Bump-shorted λ/4 resonators at zero field (Fig. 3f) and against in-plane field (Fig. 7).

**What standard practice requires.** A resistance bound, a DC chain, and a bump-free control in the field sweep [C-001, C-002].

**Assessment.** Sound in design; the paper does not turn it into a number. Gap: no DC measurement, no field control, no bonding yield.

**Claims affected.** C-05, D-09, E-04.

**What would close it.** State the resistance bound; add the control sweep and a DC chain.

## Topic 6: Internal consistency and availability

**What the paper does.** Values are spread over text, Figs. 3, 4, 8, Table II and appendices; data and code are linked.

**What standard practice requires.** One geometry and one data set behind each figure.

**Assessment.** Gap: Fig. 4 points do not match the Fig. 3f ranges (D-03); node and antinode wording (D-08, D-10); bump radius 100 um in App. D against 80 um square; "3 × 10^5" against plotted 1 to 2 × 10^5 (D-02). Data and code links could not be opened here.

**Claims affected.** D-02, D-03, D-08, D-10, E-06.

**What would close it.** Correct the text and note any difference in data selection.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | claim E-06 |
| P-2 | Uncertainties propagated | departs | claims D-05, A-05; Topic 4 |
| P-3 | Controls and alternatives | departs | claims C-08, D-09; Topic 3 |
| P-4 | Fits and exclusions described | departs | claim B-01; Topics 1, 2 |
| P-5 | Conclusions proportionate | departs | claims A-03, E-02, E-03 |
| P-6 | Values agree across paper | departs | claims D-02, D-03, D-08; Topic 6 |
| P-7 | Sample numbers and scatter | not enough detail to tell | claims B-05, C-01; Topic 2 |
| P-8 | T2 and Purcell inputs | departs | claims B-04, E-03; Topic 1 |
| P-9 | Fit and power dependence | departs | claim C-12; Topic 2 |
| P-10 | Geometry and tan delta consistent | departs | claims D-05, E-01; Topic 4 |
| P-11 | Series resistance bounded | complies | claims C-05, E-04; Topic 5 |

## Effect on verdicts

No verdict changed.
