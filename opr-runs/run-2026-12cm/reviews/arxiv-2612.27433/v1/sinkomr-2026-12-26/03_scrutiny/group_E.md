# Phase 3: Group E: Simulations

### E-01: simulated recovery with sub-THz mode

**Claim (verbatim).** "Our large-scale molecular dynamics simulations reveal that the picosecond recovery of crystalline order occurs in the presence of an acoustic sub-THz mode" (Abstract)

**Internal evidence.** Figs. 4a,e and 5a show a solid fraction oscillating with thickness at 0.18 MJ/kg; 1/16.8 ps = 0.06 THz. SI Fig. 9 removes it by zeroing the acoustic pressure.

**Literature.** Model class from [C-006].

**Alternatives.** Potential and coupling choices; the model has no electronic-temperature dependence (stated).

**Standard practice.** P-14.

**Strongest reading.** Within the simulation, partial recovery of order recurs with the breathing mode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5; SI Fig. 9
- **Summary:** The simulations do show this; it is a statement about the model.

### E-02: simulations reproduce the experiment

**Claim (verbatim).** "These simulations not only reproduce the experimental results but also offer a comprehensive interpretation of the observed phenomena." (Introduction, p. 2)

**Internal evidence.** Fig. 4c against Fig. 2f: simulated period 16.8 ps (measured 7.6 ps), first recovery near 16 ps (5-6 ps), and an intensity swing of at most about 0.16 where 0.23 is measured. The larger simulated mean loss (75-90 % against 41 %) and peak shift (about -7 % against under 0.5 %) can be explained by averaging over cold solid, as p. 8 says for amplitudes; averaging cannot make the measured swing larger than the simulated one. The paper attributes the period to thickness (p. 8), which covers part of it (E-03). The simulated profile is scanned along qz (p. 19, SI 2.5), not the in-plane profile on the detector.

**Literature.** none.

**Alternatives.** Thickness mismatch (see E-03); different observable. The paper calls the agreement qualitative (p. 8).

**Standard practice.** P-14.

**Strongest reading.** Simulation and experiment share the sign of the changes and an oscillation with intensity opposite to width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 2f, Fig. 4c, p. 19
- **Would settle it:** Simulate the probed geometry, thickness and radial fluence average, then overlay on the data.
- **Summary:** Agreement is qualitative; the period and the size of the oscillation are not reproduced.

### E-03: longer simulated period due to thickness

**Check.** Scaling 16.8 ps by 15/20 gives 12.6 ps, and SI Table 7 gives a simulated 9.0 ps for 13.0 nm after excitation (a thinner starting film than 15 nm); thickness reduces but does not remove the gap to 7.6 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; SI Table 7
- **Would settle it:** Simulate the 15 nm foil and compare periods.
- **Summary:** Thickness explains part of the period difference only.

### E-04: suppressing mode removes modulation

**Check.** SI Fig. 9 (15 nm, <111>) shows the modulation ending when the pressure is zeroed at 27 ps; a different orientation from the main <100> runs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for a simulated <111> slab.

### E-05: oscillations exceed 2 GPa and 100 K

**Check.** Fig. 4b: pressure spans about -0.6 to 2.6 GPa and temperature about 150 K per cycle at 0.18 MJ/kg.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read from the simulated trajectories.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
