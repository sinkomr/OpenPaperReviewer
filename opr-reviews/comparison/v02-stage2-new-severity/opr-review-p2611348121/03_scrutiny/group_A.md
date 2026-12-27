# Group A: Simulation framework

### A-01: Simulation of the exact device

**Claim (verbatim).** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using selfconsistent Schrodinger-Poisson simulations." (p. 2)

**Internal evidence.** Fig. 1(a) and Fig. 2(d) show a gate layout and layer stack. The Si cap (2 nm) and ALD oxide (15 nm) agree with the device description in [15]'s supplement [C-001]. The quantum-well thickness (8 nm), spacer (50 nm) and oxide permittivity (10) are stated. Not stated: simulated gate voltages, gate metal and thickness, whether the overlapping gate layers of [15]'s device (3 nm Al buffer plus Al, with a thermally formed oxide between layers) are modelled, boundary conditions, Si and SiGe permittivities, fixed charge. The paper shows no comparison of any simulated device quantity (for example alpha_P or a charging energy) with the measured one.

**Literature.** [15] describes the device as overlapping Al gates on 15 nm ALD Al2O3 [C-001]. [14] validates its triangulation model against measured quantities [C-004].

**Alternatives.** Gate-edge and gate-overlap geometry strongly shapes the field at a TLF 3 nm from a gate edge (Fig. 2d). Nothing in the paper tests this.

**Standard practice.** A simulation used for inversion is normally checked against at least one independent measured quantity and its geometry is specified (P-2, P-23). Neither is shown here.

**Strongest reading.** The paper simulates a model of the device whose stack matches the published description, and uses it as given. That the model reproduces the real device's electrostatics is assumed, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1, no model validation or geometry listing; C-001
- **Would settle it:** a comparison of simulated and measured alpha_P (and the simulated gate-to-sensor lever arms), plus the full gate geometry used.
- **Summary:** Stack matches [15] but the model is not validated and gate geometry is not specified, and every localization result depends on it.

### A-02: Tuning of the simulated device

**Claim (verbatim).** "The device was tuned so that there is 1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot, P. These were the settings chosen for consistency with experiment." (p. 2)

**Internal evidence.** The electron counts are asserted. The sensor count is said to be an estimate; 16 and 20 electrons are tried in App. B (Fig. 6) along one linecut and the maximum deviation is used as an uncertainty. The simulated gate voltages are not given. It is not said what "consistency with experiment" was compared.

**Literature.** [15] gives no electron count for the sensor dot in the pages read [C-001].

**Alternatives.** Other tunings that fit the same transport features would give different potentials.

**Standard practice.** A count estimated with a stated range, propagated (P-4). Partly done.

**Strongest reading.** The nominal tuning is a stated assumption, with a sensitivity test on the sensor count.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; App. B, Fig. 6
- **Would settle it:** the simulated gate voltages and what was matched.
- **Summary:** Tuning is asserted and partly tested by varying the sensor electron count; voltages and the matching criterion are not given.

### A-03: TLF modelled as a point charge hopping between two sites

**Check.** Standard modelling assumption, stated openly, with a statement that the real change in charge configuration "may not physically correspond to a single charge moving". [16] uses displaced trapped charges (abstract level, [C-005]); [17] is a measurement paper that extracts dipole moments [C-008]. The claim is about what the model is, and the paper states it plainly. Its consequences for the interpretation are judged in group C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clearly stated modelling assumption, in line with prior work at abstract level.

### A-04: Searched dipole range and its comparison with [18]

**Claim (verbatim).** "Finally, the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]." (p. 2)

**Internal evidence.** The range is asserted. In the figures the displacement is read as a dipole in eÅ (1 to 10 eÅ for one elementary charge). The search steps are 1 eÅ (Figs. 2, 8).

**Literature.** [18] (full text read, [C-002]) measured dipole components along the film normal in alumina: gamma-Al2O3 mean 0.54 eÅ, standard deviation 0.33 eÅ, maximum 8.6 D = 1.8 eÅ; a-AlOx mean 0.96 eÅ, standard deviation 0.52 eÅ, 10% above 1.8 eÅ. The measured distributions lie mostly below the lowest searched value, 1 eÅ, and only their upper tail reaches 1.8 eÅ. Values of 3 to 10 eÅ (14 to 48 D) are not reported there. Different system (superconducting-qubit alumina films).

**Alternatives.** The effective dipole of a TLF can include contributions beyond a bare point charge hop (for example partial charges, polarisation), so a larger effective value is conceivable. The paper does not discuss this.

**Standard practice.** A range for the search chosen from measured distributions and the result then compared with them (P-14, P-25). The comparison is stated as agreement; the cited source shows overlap only at the low end.

**Strongest reading.** The searched range contains the upper tail of the dipole values measured in [18] and extends well beyond them. It does not include the bulk of the measured values (below 1 eÅ).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 2
- **Would settle it:** a statement of where the measured TLS distributions in comparable dielectrics fall relative to 3 to 4 eÅ, and a search that includes dipoles below 1 eÅ.
- **Summary:** The searched range overlaps [18]'s measured dipoles only at its low end; the headline 3 to 4 eÅ is about twice the largest values reported there.

### A-05: Meshing and interpolation accuracy

**Claim (verbatim).** "locally adaptive meshing and interpolation of the smoothly varying simulated observables enabled an efficient search over TLF configurations while maintaining the numerical accuracy required (Appendix C)" (p. 2)

**Internal evidence.** App. C describes local mesh refinement and higher-order spline interpolation on a 3D grid. App. B gives one convergence test: mesh refinement changes the sensing-dot chemical potential by 3% and the excluded potential by 0.1% "in the plane 1 nm above the quantum well". No test near the TLF candidates (6 to 10 nm below a gate edge, at 3 to 4 Å displacement) and no interpolation error are given. The localized region is one grid step wide in x. "Smoothly varying" is stated, but Fig. 6(b) shows the P detuning lever arm changing from about -23 to -14.5 ueV/mV (read from the plot, +/- 1) between depths of about 12 and 18 nm, across the oxide/Si-cap boundary at 15 nm, so interpolation has to be done within layers; the paper does not say whether it was. The sensitivity linecut in Fig. 6 runs through the centre of the sensing dot, not through the reported TLF position.

**Literature.** None needed.

**Alternatives.** Interpolation error or mesh error near the oxide could shift the accepted region by more than the 1 nm width reported.

**Standard practice.** Convergence at the location where the quantity is used, and interpolation error against direct calculation at sample points (P-10, P-4). Neither shown.

**Strongest reading.** Numerical accuracy is plausible and the 3% value is small compared with the interval widths, but accuracy near the TLF region is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B and C; Fig. 6
- **Would settle it:** convergence and interpolation-versus-direct comparison at positions in the oxide near a gate edge, with Angstrom-scale displacement.
- **Summary:** Accuracy is asserted; the only convergence test is at a plane 1 nm above the well, not where the result lies.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-05
- Registry changes made in this phase: none
