# Group A: Experimental inputs and device model

All experimental inputs come from [15] (C-001, arXiv:2401.14541v2, full text and supplement read in this run).

### A-01: The simulated device is "the exact device"

**Claim (verbatim).** "We simulated the exact device used in recent experimental characterization of a single TLF [15]" (Simulation Framework, p. 2)

**Internal evidence.** The layer stack (oxide 15 nm, Si cap 2 nm, SiGe spacer 50 nm, well 8 nm) is given and sums consistently with Fig. 1(a) (15 + 2 + 50 = 67 nm to the top of the well; 67 + 8 = 75 nm). The gate layout is shown in Fig. 1 and Fig. 2(d). Nothing else is shown: no simulated quantity is compared with a measured quantity of the same device. The easy check (the simulated sensor-plunger lever arm against the measured 0.053 eV/V of p. 3, or the Coulomb-peak spacing) is not reported. Fig. 1(a) draws a single gate level at the oxide surface (z = 0).

**Literature.** [15] describes the device as a quadruple dot on an undoped Si/SiGe heterostructure with a 2 nm Si cap and a 15 nm ALD Al2O3 dielectric, with "four (three) layers of overlapping aluminum gates" and "a thin oxide layer ... thermally formed to prevent gate-to-gate leakage" (C-001). The cap and oxide thicknesses match the paper. [15] also says the 8 nm well lies "approximately 50 nm beneath the surface", whereas the paper has it at 67 nm depth; the likeliest reading is that [15] means the spacer thickness, but this is not stated. The paper does not say whether the overlapping gate levels and the thermally grown inter-gate oxide are modelled. [15] gives no dielectric constants.

**Alternatives.** The model could differ from the device in gate heights, inter-gate oxide, strain or charge in the dielectric. Nothing in the paper rules these out; Appendix B varies only the oxide permittivity (8 versus 10) and electron number.

**Standard practice.** A forward model used for inversion is normally checked against at least one measured quantity of the same device and its convergence is shown for the quantity used (P-22, benchmark C-010, unverified). Neither is shown. This matters because the localization is only as exact as the forward model.

**Strongest reading.** The layer thicknesses and gate footprint follow [15]; whether the simulated geometry is "exact" in the sense that matters for sub-nanometre electrostatics (gate stack heights, inter-gate dielectrics, material parameters) is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 (stack parameters, no validation); paper: Fig. 1(a); C-001
- **Would settle it:** publish the simulated gate stack (including gate-layer heights and the inter-gate oxide) and compare the simulated α_P and one more measured device quantity with the measured values
- **Summary:** Stack thicknesses follow [15], but "exact" geometry and any validation against the device are not shown.

### A-02: Electron occupations

**Claim (verbatim).** "The device was tuned so that there is 1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot, P." (p. 2)

**Internal evidence.** Asserted ("settings chosen for consistency with experiment"). Appendix B (p. 7) then calls the sensor-dot occupancy an estimate and repeats the calculation with 16 and 20 electrons. [15] states of the main-side dots that "dots 3 and 4 are tuned to the (0, 1) charge configuration, with 0 (1) electron in dot 3 (4)" (C-001), which is 0 in dot 3 and 1 in dot 4, the reverse of the paper. This may be a labelling difference between the two papers; it is unresolved (Q-6).

**Literature.** C-001 gives the (0,1) tuning but no sensor-dot electron number.

**Alternatives.** Occupation affects screening and the sensor's response; Fig. 6 shows only small differences between 16, 18 and 20 electrons at plot scale.

**Standard practice.** An occupation estimate used as a model input should state how it was obtained (P-16).

**Strongest reading.** The main-side tuning agrees with [15] up to a possible label swap; the sensor occupation is an estimate with a tested range of plus or minus 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: Appendix B; C-001
- **Would settle it:** state the labelling of P3 and P4 relative to [15] and how the sensor-dot electron number was estimated
- **Summary:** Matches [15] only if dots 3 and 4 are labelled the other way; sensor occupancy is an admitted estimate.

### A-03: Plunger-gate lever arm

**Claim (verbatim).** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V." (p. 3)

**Check.** No uncertainty, figure or citation is attached in the paper. [15] describes the method (a fit of the Coulomb-blockade peak lineshape at a mixing-chamber temperature of 500 mK assuming Te = TMC, in the same tuning as the TLF measurement, without minimising lifetime broadening) and states that low-temperature electron temperatures "are likely to be significant overestimates", but the value 0.053 eV/V does not appear in the text of [15] that was read (C-001), so it cannot be traced here. The value is in the usual range for a sensor plunger. The lever arm sets the conversion of the measured 200 µV gate-referred shift into a chemical-potential shift (about 10.6 µeV, see 07_verification).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the measured lever-arm fit and its uncertainty from the data of [15]
- **Summary:** Value and uncertainty are not traceable in the paper or in the text of [15] that was read.

### A-04: Experimental detuning lever arms

**Claim (verbatim).** "The detuning lever arms for P, T2, T1, S and SS2 are" ... "µeV/mV respectively (95% confidence interval bounds)[15]."

**Check.** Table I of [15] (C-001) lists λ_P = -5.6 [-6.0, -5.0], λ_S = -0.03 [-0.46, 0.72], λ_SS = 0.005 [-0.047, 0.053], λ_T1 = 0.24 [-0.36, 1.09], λ_T2 = 1.33 [1.15, 1.60] µeV/mV. Converting the paper's asymmetric offsets: P -5.6 (+0.6, -0.4) gives [-6.0, -5.0]; T2 1.33 (+0.27, -0.18) gives [1.15, 1.60]; T1 0.24 (+0.85, -0.60) gives [-0.36, 1.09]; S -0.03 (+0.75, -0.43) gives [-0.46, 0.72]; SS2 0.005 (+0.048, -0.052) gives [-0.047, 0.053]. All agree. Three of the five intervals (T1, S, SS2) contain zero, so those gates constrain the TLF through an upper bound on coupling, not a measured value. The intervals come from raising χ² (df = 12) to its 95% point in a 12-parameter fit; whether they are profile or conditional intervals, and the correlations between the five lever arms, are not given in [15] or here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All five values and bounds match Table I of [15].

### A-05: Matching the sensor-dot chemical-potential shift

**Claim (verbatim).** "In our simulations, we determine the change in chemical potential at the sensing dot due to the fluctuating TLF and match this to an experimentally determined ∆µ." (p. 3)

**Internal evidence.** The value of Δμ is never stated in the main text, and no uncertainty or acceptance interval is given for it. "200 µV [15]" appears only in Appendix A, as the measured gate-referred shift. Fig. 8 shows the sensor constraint removing the 6 eÅ solution that survives the five lever arms (rows "P, T2, T1, S and SS2" versus "Sensor, P, T2, T1, S and SS2"), so the final dipole range (3 and 4 eÅ) depends directly on this interval.

**Literature.** [15] gives "an effective P gate-referred voltage dipole for the TLF of approximately 200 µV" with no uncertainty, obtained by a proportionality to the sensor-peak slope, and reports that the apparent TLF amplitude varies with the position on the Coulomb-blockade peak, with temperature and with aliasing when switching rates approach the 60 Hz sampling (Figs. S14 to S16) (C-001).

**Alternatives.** A different sensor tolerance would change the surviving dipole sizes and region. Nothing shows that it would not.

**Standard practice.** A constraint used in an acceptance test needs a stated value and uncertainty (P-3, P-4).

**Strongest reading.** A nominal gate-referred shift of about 200 µV (about 11 µeV at the sensor, using α_P) was matched, with an unstated tolerance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Appendix A; paper: Fig. 8; C-001
- **Would settle it:** state the measured Δμ with its uncertainty and the tolerance used, and show how the surviving region changes with that tolerance
- **Summary:** Only "about 200 µV" is given, with no uncertainty or tolerance, yet it fixes the final dipole range.

### A-06: Extraction of the detuning lever arms

**Claim (verbatim).** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset" (p. 3)

**Check.** [15] (C-001, Supplement "Model for TLF transition rates" and the fitting section) fits ln(Γ10/Γ01) = -ΔE/(kB T) for all datasets jointly with a bias model ε = λ·(V - V0) and a local temperature that depends on sensor conductance, TTLF = (TMC^(1+β) + κ VDAQ)^(1/(1+β)), with the thermal-conductivity exponent β = 3 assumed "in all fits" and heating lever arms κ fitted per dataset: 12 parameters, 167 data points, cost 153. The paper's sentence, as written, suggests ε is obtained point by point and then fitted with a line; the real procedure is a joint model fit, so the lever-arm scale depends on the assumed temperature model (a fixed β, κ as fit parameters), and an offset in the assumed temperature scales every λ and with it the inferred dipole. The paper's remark that ΔE = sqrt(t² + ε²) holds "for small values of detuning" is not needed in [15], where it is the general two-level splitting; this is a wording point. The fit quality is acceptable (cost 153 for 167 points and 12 parameters).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** state that the λ values come from the joint thermal-model fit of [15] and propagate the sensitivity to the assumed temperature model
- **Summary:** Description simplifies a joint fit with a fixed heating exponent; lever-arm scale depends on that model.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-05
- Registry changes made in this phase: none
