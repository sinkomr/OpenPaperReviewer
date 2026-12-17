# Group C: Triangulation of the measured fluctuator

Sources opened for this group: C-001 (ref. [15]), C-002 (Rojas-Arias et al. 2026, ref. [3]), C-003 (ref. [18]), C-006 (Asaad et al. 2020, ref. [14]).

### C-01: the localization region

**Claim (verbatim).** "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide" (Abstract)

**Internal evidence.** The numbers are consistent throughout: abstract (31 x 1 x 4 nm), introduction (1 nm x, 31 nm y, 4 nm z), results (x = -157 to -156, y = 230 to 261, z = 6 to 10 nm), conclusion and the Fig. 2 caption (6 to 10 nm; 31 nm in y; 1 nm in x). Fig. 2c shows one small cluster near the top and Fig. 2d marks the arrow at x about -157 nm and y between 230 and 261 nm. Fig. 8 shows how the constraints accumulate. What is shown is the set of grid configurations that pass an interval-overlap test. Points that matter for how far that set can be read as a location:

1. The search grid is 1 nm in x, y and z, so an extent of "1 nm" in x is two adjacent grid values and "4 nm" in z is five; the sizes are at the discretization of the search.
2. The final region lies within about 3 to 4 nm (in x) of the SS2/P gate edge at x = -160 nm and, at its upper end (y = 261 nm), within about 4 nm of the P/T2 edge at y = 265 nm (Fig. 2d). Close to gate edges the simulated lever arms change quickly with position, so a shift of a gate edge in the model by a few nm moves the cluster by comparable amounts. The paper does not say where the gate-edge positions come from (A-01).
3. The uncertainty budget includes only the oxide permittivity (8 against the nominal 10), the sensor-dot electron number (16, 18, 20) and mesh refinement (App. B; E-02, E-03). Gate geometry, oxide thickness, interface or fixed charge, and the permittivities of Si and SiGe are not varied.
4. The experimental interval for the sensor shift is not stated (B-04), and the lever-arm intervals are marginal 95 % bounds treated as independent (B-03).
5. Consistency means that the simulation interval (from the estimated numerical uncertainty) overlaps the experimental 95 % interval for each of six observables. The result is a set of configurations compatible with all six, not a confidence region; its joint coverage is not 95 %.
6. The paper shows no table or plot of simulated against measured values for the six observables at the surviving configurations.
7. The check on the method is synthetic data from the same simulator (D-02); the circled synthetic fluctuator is shown in Fig. 3a only as an arrow (no coordinates, not overlaid on the results in Fig. 3b and 3c), and the localization volumes in Fig. 7 are tens of nm.

**Recomputation.** A plane-capacitor estimate for the P lever arm: a vertical dipole p in an oxide of eps = 10, 15 nm thick, over a SiGe spacer of about 52 nm (eps taken as about 12.5; not stated in the paper) with the 2DEG below, feels a field E = V / (15 + 10 x 52/12.5) nm = V / 56.6 nm in the oxide. For lambda_P = 5.6 µeV/mV this requires p = 5.6e-3 eV/V / (1/56.6 nm per V) = 0.32 e nm, which is 3.2 eÅ. That agrees with 3 to 4 eÅ and, by being independent of depth in the oxide, shows the P lever arm fixes the vertical-dipole size but not the depth: depth discrimination comes from the other gates and the sensor shift. The estimate does not test position.

**Literature.** C-002 (ref. [3]), discussion section: "extracted positions are sensitive to modeling assumptions. They depend on whether the TLF is an elementary charge or dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation. Without detailed knowledge or well-justified assumptions, absolute localization thus remains elusive." That caution applies here. C-006 (ref. [14]) triangulates a donor from capacitive couplings with a least-squares probability density and reports 68 % and 95 % regions, and notes its "low resolving power" in depth; this paper's overlap rule gives no probability. C-001 reports no location for the TLF other than "in close proximity to the P gate electrode".

**Alternatives.** (a) The same observables from a different geometry (gate-edge positions, overlapping layers, inter-gate oxide). (b) A tilted dipole, a fractional charge or a different permittivity, which trade against position and magnitude. (c) A larger experimental interval for the sensor shift. None is excluded by a calculation in the paper. The synthetic test (Fig. 3, 7) does not address (a) to (c) because the data come from the same model.

**Standard practice.** An inversion of this kind should (i) show the fit at the best configuration, (ii) propagate the main systematic inputs (geometry, permittivity), (iii) test on data generated with a perturbed model, and (iv) give a region with a stated coverage (P-4, P-24, P-29). The paper does (ii) only for two inputs and none of (i), (iii), (iv). The paper itself says that "additional measurements ... could provide further validation of the inferred locations".

**Strongest reading.** Within the paper's model, only one cluster of configurations, near x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm, with vertical orientation and 3 to 4 eÅ, is compatible with all six experimental constraints (assuming the stated intervals). That is a precision under stated assumptions; the paper has not shown that nanometre accuracy survives the unmodelled inputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2c, 2d; App. B; Fig. 3; Fig. 8; C-002; C-006
- **Would settle it:** the simulated and measured values of all six observables at the surviving configurations, plus a localization repeated with the gate edges shifted by several nm and with the permittivities varied; ideally a validation on a fluctuator of known position
- **Summary:** One compatible cluster is found under the stated model; its nanometre size is a precision under limited uncertainties and untested geometry.

### C-02: "identifying the material hosting this individual charge-noise source"

**Claim (verbatim).** "identifying the material hosting this individual charge-noise source" (Abstract)

**Internal evidence.** The surviving cluster is at z = 6 to 10 nm; the oxide occupies 0 to 15 nm (Fig. 1a), so the cluster is in the middle of the oxide, at least 5 nm from the nearest interface. The search excluded the quantum well and "the interfaces between layers" and z < 0 (gate metal), so TLFs in those places could not be found by construction. Fig. 2b (detuning data alone) leaves "the oxide and top of the SiGe spacer", and adding the sensor shift is what leaves only the oxide cluster (Fig. 2b against Fig. 2c; in Fig. 8 the sensor shift also removes 6 eÅ). The discrimination against the SiGe spacer therefore leans on the sensor shift, whose interval is not stated (B-04).

**Literature.** C-001 reports that this TLF switches by "electron-assisted tunneling", not by pure phonon-assisted tunnelling, and that it is heated by current through the sensor dot, and offers "a bistable charge dipole in close proximity to the P gate electrode" as a plausible picture. A TLF 5 to 7 nm from the nearest electron reservoir (gate or Si cap) in the bulk of an oxide is compatible with that picture but it is not discussed in the paper. C-001 lists candidate locations as "the disordered dielectric layer near the semiconductor surface, the SiGe buffer layer, the buffer/quantum well interface, and the buried Si quantum well"; it does not decide among them.

**Alternatives.** (a) A TLF in the SiGe spacer (the detuning-only result still allows it). (b) A TLF at the oxide/Si-cap interface, excluded from the search grid. (c) A TLF in a different gate layer or its native oxide, outside the oxide model. (d) An oxide TLF whose position is shifted by unmodelled geometry. The paper excludes (a) only through the sensor shift (B-04); (b) and (c) are excluded by construction.

**Standard practice.** A material assignment from a location should show that the neighbouring materials and interfaces are excluded by the data and not by the search design (P-8, P-12).

**Strongest reading.** Within the model, the configurations compatible with all six constraints lie in the interior of the ALD oxide, not in the SiGe spacer and not within the searched part of the volume at an interface. That the oxide is the host in the real device is conditional on the geometry and the sensor-shift interval.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 1a, Fig. 2b, 2c, Fig. 8, p. 2; C-001
- **Would settle it:** the same search with interfaces and gate-metal positions included, and the sensor-shift interval stated; independent evidence such as a device with a different oxide thickness
- **Summary:** In the model the cluster lies in the oxide interior; interfaces were excluded from the search and the discrimination from the SiGe rests on one poorly specified input.

### C-03: "consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ"

**Claim (verbatim).** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ." (Abstract)

**Internal evidence.** Fig. 8 shows the final constraint set allowing only z orientation and |p| = 3 and 4 eÅ; Fig. 2b caption lists 3, 4 and 6 eÅ for the five lever arms alone, and the sensor shift removes 6 eÅ. The independent plane-capacitor estimate in C-01 gives about 3.2 eÅ from lambda_P for a vertical dipole under a wide gate. The statement is worded as consistency, within the searched set (three axes, 1 Å steps, elementary charge displaced).

**Literature.** C-003 measured dipole projections in alumina up to about 3.3 eÅ (A-04); 3 to 4 eÅ is at the upper end.

**Alternatives.** A tilted dipole, or a charge smaller than e displaced by more than 3 to 4 Å, could give similar signals; the search does not include them (see C-04).

**Standard practice.** The statement is hedged ("consistent with"), which matches what an axis-aligned discrete search can give.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 2b, p. 4
- **Summary:** Within the stated model the only surviving configurations are vertical at 3 and 4 eÅ, and a simple capacitor estimate agrees.

### C-04: "determined to be vertically oriented"

**Claim (verbatim).** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å." (p. 4)

**Internal evidence.** Only three orientations (x, y, z) and ten magnitudes in 1 Å steps were searched (p. 2). Fig. 8 shows the other orientations are excluded in this set. A tilted dipole is a combination of the three axes and was not tried; the experimental constraints (six numbers) are fewer than the continuous parameters of an arbitrarily oriented dipole (three position, two orientation, one magnitude, and a possible effective charge). "Determined" is stronger than "consistent with" in the abstract.

**Literature.** C-002 lists orientation, size and elementary-charge-versus-dipole among the assumptions that location estimates depend on.

**Alternatives.** Tilted dipoles; fractional charge; permittivity. Not tested.

**Standard practice.** A claim of orientation needs an orientation parameter that is continuous or at least finer than three axes (P-8, P-14).

**Strongest reading.** Among axis-aligned dipoles of 1 to 10 eÅ, only the vertical one at 3 and 4 eÅ fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 4, Fig. 8; C-002
- **Would settle it:** the search repeated with a continuous orientation angle and an effective-charge parameter
- **Summary:** Vertical is the only axis-aligned solution; "determined" is stronger than a three-axis search allows.

### C-05: the bounds of the region

**Check.** x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm agree with the abstract, introduction, conclusion and Fig. 2c caption ("depth of 6 to 10 nm", "31 nm in the y-direction and 1 nm in the x-direction"), and with the position of the arrow in Fig. 2d (checked at 500 dpi). They are bounding values of grid points at 1 nm spacing (C-01 point 1). The numbers cannot be reproduced without the code or intermediate data (P-1, P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported identically in every place and consistent with Fig. 2c and 2d; not reproducible from the paper.

### C-06: sensor shift alone is insufficient

**Check.** Fig. 2a shows the configurations consistent with the sensor shift alone filling a large shell-like volume that spans the oxide, spacer and well region; Fig. 8, row "Sensor", shows every orientation and every |p| from 1 to 10 eÅ. A single scalar (one shift) cannot fix three coordinates, an orientation and a magnitude, so the statement is as expected on general grounds and as shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 8
- **Summary:** One scalar cannot localize a fluctuator, and Fig. 2a and Fig. 8 show a large admitted volume.

### C-07: detuning lever arms were critical

**Check.** Fig. 2b (lever arms alone) reduces the volume to small clusters in the oxide and the top of the spacer; Fig. 8 shows the row "P" alone allows all orientations and sizes, "Sensor and P" removes the x and y orientations below 7 eÅ, and adding T2, T1, S and SS2 narrows to z-oriented 3 to 4 eÅ. The progression supports the statement. Note from C-01 that the P lever arm alone gives the size of a vertical dipole, and that gates T1, S and SS2 enter largely as near-zero constraints.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 8
- **Summary:** The stepwise narrowing in Fig. 8 shows the lever arms add the constraining power.

### C-08: charge-trap model ruled out

**Claim (verbatim).** "The measurements also rule out the charge-trap model considered in Appendix A." (p. 1 to 2)

**Internal evidence.** App. A and Fig. 5 give the gate-referred shift for a trapped charge at 0.1 nm and 1 nm below the gate/oxide interface (about 2.42 to 3.1 mV across the maps) and 1 nm above the well (10 to 50 mV). Against 200 µV this is a factor of at least 12 (2.4 / 0.2). The comparison uses the full elementary charge. The maps cover x about -150 to -50 nm and y about 160 to 280 nm; the TLF region is at x = -157 nm, just outside the plotted window, but the shift near a gate edge is expected to be of similar size. The claim is limited by its own wording to "the charge-trap model considered in Appendix A".

**Literature.** C-001 uses 200 µV as an approximate value (B-04). C-001 finds that the TLF is heated by the sensor current and switches by electron-assisted tunnelling, a picture partly like a trap coupled to a reservoir; the paper's trap exclusion is by amplitude, not by switching mechanism.

**Alternatives.** A trap sited further from the sensor, or one that exchanges a fraction of a charge, would give a smaller shift; these are outside the model considered.

**Standard practice.** An exclusion by a factor of 12 in amplitude is robust to the uncertainties in B-04 and E-02 (3 % and similar), so it does not need a finer budget.

**Strongest reading.** As written: single-electron charge traps at the three depths considered are excluded by the amplitude.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. A, Fig. 5; C-001
- **Summary:** A factor of 12 between the simulated trap shift and the measured one rules out the trap model as defined.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-02, C-05, F-06)
- Registry changes made in this phase: none
