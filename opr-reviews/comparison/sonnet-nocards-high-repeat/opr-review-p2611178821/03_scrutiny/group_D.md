# Group D: Microscopic model (Fig. 4)

Fig. 4 (p. 18) re-read at 100 dpi. The model parameters, the definition of G_A, the fitting procedure and the coefficient C* are in the SM, which was not supplied.

### D-01: An emergent moire network of paired puddles in a conducting background

**Claim (verbatim).** "the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background." (Sec. II.D, p. 8)

**Internal evidence.** A picture, not a measurement: no spatial probe (scanning SQUID, STM, local transport), no estimate of puddle size or density, and no parameter in the model tied to the device. The statement that the system should not be viewed as a structurally granular film is not argued from data. It sits uneasily with the abstract's and conclusion's description of ATTG as clean or pristine (E-02), since puddles in a conducting background require an inhomogeneity.

**Literature.** For a related twisted-trilayer device the authors identify a super-moire potential from twist-angle mismatch as "likely the dominant source of disorder" and spatially inhomogeneous superconducting regions in series [C-001]. That is a structural origin for puddles, the alternative that the sentence rules out without a test.

**Alternatives.** Structural twist-angle (or strain) inhomogeneity; an electronically homogeneous but strongly fluctuating system.

**Standard practice.** P-8, P-13: if puddles are invoked a spatial or statistical probe (for example local Tc map, noise, current-voltage steps) is expected.

**Strongest reading.** The transport data can be described with a network picture; no data show that the network is emergent and not structural.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D p. 8 (no spatial evidence); C-001
- **Would settle it:** a local probe of the superconducting gap or Tc across the device.

### D-02: Andreev dissipation renormalises the charging energy (Larkin-Feigel'man picture)

**Claim (verbatim).** "In the Larkin-Feigel’man picture [71], this dissipative protection renormalizes the bare charging energy into an effective value" (Sec. II.D, p. 8; Fig. 4a: E_C* = E_C exp(-pi G_A/4))

**Check.** I read [72] (C-007). It considers superconducting islands connected by tunnel contacts to a dirty normal metal film, with Andreev subgap conductance G_A; the effective charging energy is exponentially suppressed at large G_A, E_C* proportional to G_A exp(-G_A/2) in the source's normalisation (their Eq. 14), and the zero-temperature transition it describes is from superconductor to normal metal, with a localisation length exponentially larger than the transition scale ([72] abstract). The idea (Andreev conductance suppresses charging energy exponentially) is as the paper says. Two differences matter. (1) The cited transition is superconductor-to-metal, the paper applies it to superconductor-to-insulator (the insulating state in the paper arises from a separate Coulomb-blockade channel). (2) The exponent in the paper, pi G_A/4, differs from the source's G_A/2 and G_A is not defined in the main text, so I could not check whether this is a change of normalisation. [71] (Keldysh action) was checked only at record level (Phase 1) and not read in detail.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D p. 8, Fig. 4a; C-007
- **Would settle it:** the definition of G_A in the SM and the derivation of the numerical factor.

### D-03: Field drives the SIT by weakening J_coh and suppressing G_A

**Claim (verbatim).** "Magnetic field therefore drives the SIT through two cooperative effects: it weakens the coherent inter-puddle coupling" (Sec. II.D, p. 8; Conclusions)

**Check.** The main text asserts how field enters (J_ij decreases, G_A is suppressed) but shows no calculation of either dependence on B, nor an estimate of G_A, E_C or J_ij for the device; the detailed fitting is deferred to the Supplemental Material, not supplied. Fig. 4c is a simulation of dV/dI versus energy; the field enters as a label. The judgement of the mechanism therefore depends on material not available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Would settle it:** SM model section: parameters, their B dependence and the fitting procedure.

### D-04: Simulation qualitatively agrees with experiment

**Check.** Fig. 4b (experiment, 0.2-1 T, offset by 1 kOhm per trace) and Fig. 4c (theory vs energy, the same offsets) show the same sequence: a zero-bias dip at low field, a near-flat curve around 0.3-0.4 T, and a growing zero-bias peak above 0.4 T; the theory peak is visibly narrower and taller at 1 T. Axes differ (Idc in nA against energy in meV) and the mapping is not stated. The paper claims only "qualitative agreement", which the figure bears out. Fig. 4b is the data of Fig. 3a replotted with offsets (the caption says so), so it is not an independent measurement (P-19). The number of adjustable parameters per curve is not stated, which limits what agreement means (P-23).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: "powerful evidence for phase fluctuation-driven SIT in ATTG"

**Claim (verbatim).** "The nonlinear response, together with the two-process analysis, provides powerful evidence for phase fluctuation-driven SIT in ATTG system." (Sec. II.D, p. 9)

**Internal evidence.** The evidence is the qualitative match of a two-channel conductance (coherent Andreev channel plus a Coulomb-blockade ln-type channel) to the dV/dI traces. A sum of a zero-bias dip and a zero-bias peak with field-dependent weights reproduces the shape of the data whatever the underlying carriers. The model is of linear-response conductance versus energy and does not compute R(T), the Hall resistance, the critical resistance, or the large-bias behaviour that the conclusions say it explains (E-06). The mapping from the bias current to energy and the parameters are in the SM. The reason the data are said to need bosons rather than ordinary electrons is not given.

**Literature.** The model's ingredients are from C-007 (SC islands in a normal metal, SC-metal transition) and C-002 (normal granular metals with Coulomb interaction); neither treats the paper's combination. See D-02, B-07.

**Alternatives.** Electron heating (C-02); the same two-channel form for fermionic granular conductors with proximity-induced superconductivity.

**Standard practice.** P-8, P-12, P-13: a model should predict something that distinguishes it from the alternatives, with fit parameters tabulated.

**Strongest reading.** A phenomenological two-channel conductance reproduces the qualitative evolution of the zero-bias feature with field.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, Sec. II.D pp. 8-9; C-002; C-007
- **Would settle it:** fit parameters and their uncertainties for all traces, and a prediction (for example the temperature dependence) tested without refitting.

### D-06: High-field spectra well fitted by the insulating channel alone; C* grows with B

**Check.** The statement refers to fit quality and a coefficient C* defined in the Supplemental Material; neither the definition nor the fit is in the supplied material, and Fig. 4c shows a simulation, not a fit with residuals.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** SM definition of C*, the fitted values with uncertainties and residuals.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
