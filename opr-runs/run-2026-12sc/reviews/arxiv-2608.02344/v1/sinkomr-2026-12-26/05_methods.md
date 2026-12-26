# Phase 5: Methods

## Topic 1: Cryogenic FIB processing and its structural checks
**What the paper does.** Xe+ milling at -190 C (Table I) or Ga+ at -60 C (p.8); STEM lamellae at -60 C (p.9); susceptibility lamellae at 135 K (Fig. 1c).
**What standard practice requires.** Structural checks on material made as the devices were (reviewer judgement, unverified).
**Assessment.** The STEM lamellae match the Ga+ -60 C device route (p.8-9); no Xe+ -190 C material is imaged, and which FIB made which device is not stated.
**Claims affected.** B-05, B-04, B-02, A-03.
**What would close it.** A per-sample table of FIB species and stage temperature; STEM of a measured device channel.

## Topic 2: Annealing and doping assignment
**What the paper does.** Non-equilibrium 250 C anneals of devices; Tc used as the doping variable (p.9, Table III).
**What standard practice requires.** Tc with a stated criterion, for example Putzke et al. use 1 % of the resistance above the transition [C-002].
**Assessment.** Gap: no Tc criterion for devices; Methods give vacuum anneals for Tc > 55 K while Table III uses vacuum from the 40 K step; a 300 C step exceeds the temperature where devices are said to deform (250 C is the stated device protocol).
**Claims affected.** D-02, D-05, A-05.
**What would close it.** Per-step R(T) with a criterion; note any change of device after the 300 C step (86 K value).

## Topic 3: Four-probe resistivity and geometry
**What the paper does.** rho = V w t/(I l) with SEM dimensions (eq. 1, Table II); 1-10 uA, lock-in.
**What standard practice requires.** Uncertainty on dimensions propagated to rho (JCGM guide, checklist card).
**Assessment.** Strengths: four-terminal geometry inside one lamella, nine c-axis devices of different size giving values of the same order. Gap: no uncertainty on l, w, t or rho; no cross-section of a channel to exclude cracks or delamination.
**Claims affected.** D-04, D-05, C-01.
**What would close it.** Dimension uncertainties and post-measurement imaging of the current channels.

## Topic 4: Hall effect
**What the paper does.** Antisymmetrised +/-10 T sweeps; nH = B/(e rho_H) (eqs. 2-3).
**Assessment.** Sound; the slope in Fig. 3c reproduces nH of about 0.22 per Cu (reviewer recomputation). Which Table II device has Tc = 85 K is not stated, and one point lies at 80 K, below that Tc.
**Claims affected.** C-02, C-03.
**What would close it.** Device id and a note on the 80 K point.

## Topic 5: Anisotropy construction and extrapolation
**What the paper does.** rho_c from devices divided by rho_ab from separate bulk crystals; dashed hand-drawn extrapolation to the dHvA points (Fig. 5).
**What standard practice requires.** A stated model and uncertainty for any extrapolation; comparison with the source of the estimate [C-001].
**Assessment.** Gap: curves used for rho_ab are not identified; the calculated values carry about 6-8 % uncertainty that is not shown; the 30 K extrapolation is not modelled.
**Claims affected.** E-02, E-05, E-06.
**What would close it.** Identify the rho_ab curves; low-temperature in-field resistivity of both c and ab devices.

## Topic 6: Replication, counting and availability
**What the paper does.** 26 measurements on nine devices (p.5); Table III; no data or code statement.
**Assessment.** Gap: Table III sums to 24 and its 35 K row is three anneals of one device; no data availability statement.
**Claims affected.** D-05, D-06.
**What would close it.** Deposit R(T) traces and the literature values used.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Consistent samples and counts | departs | D-05; Topic 4, 6 |
| P-3 | Recomputable ratios | departs | D-02, D-06, E-01 |
| P-4 | Identifiable curves in figures | departs | C-01; Fig. A1(b) holds a curve with transition near 50 K under a 30-40 K label |
| P-5 | Controls where effect absent | complies | A-03 (bulk and 300 K comparisons) |
| P-6 | Alternatives tested | departs | D-04, E-05, F-01 |
| P-7 | Evidence proportionate for 3x | not enough detail to tell | D-04 |
| P-8 | Conclusions match results | departs | E-06 |
| P-9 | Processing and extrapolation described | departs | Topic 5 |
| P-10 | Independent devices stated | departs | D-05 |
| P-11 | Scatter and reproducibility | complies | D-05 (order of magnitude) |
| P-12 | Uncertainties on quantities | departs | Topic 3 |
| P-13 | Tc-matched bulk benchmark | departs (bulk curves unlabelled; calculation not at matched Tc) | C-01, E-02 |
| P-14 | Calculated anisotropy compared fully | departs | E-06 |
| P-15 | Structure checked on like material | departs (in part: one of two device routes imaged) | B-04, B-05 |
| P-16 | Hall nH at matched doping | complies | C-03 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changed B-04, C-01 and E-04 (see 07_verification.md).
