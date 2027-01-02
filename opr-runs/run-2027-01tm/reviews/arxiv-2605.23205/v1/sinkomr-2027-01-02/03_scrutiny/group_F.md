# Group F: Thermal model

### F-01: Thin-film estimate

**Check.** (1e11 A/m²)² × 1.5e-6 Ω m × 1e-9 s / (7500 kg/m³ × 400 J/kg K) = 15/3e6 × 1e6 = 5.0 K. Dimensions are consistent. Single crystals in [C-006] have about 250 µΩ cm, which would give 8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** The adiabatic formula with the stated inputs gives 5.0 K.

### F-02: Conditions to reach TN

**Claim (verbatim).** "To reach TN ≈ 425 K one needs J ≳ 10^8 A/cm2 or τ longer than 100 ns." (p. 4)

**Internal evidence.** ΔT needed is 125 K from 300 K (175 K from 250 K). At 1e7 A/cm², ΔT = 5 K/ns, giving 25 (35) ns. At 1 ns, J = 1e7 × sqrt(25) = 5e7 A/cm² (5.9e7).

**Literature.** Not needed.

**Alternatives.** Heat loss at tens of ns lengthens the time, but the formula as stated is adiabatic.

**Standard practice.** State the base temperature (P-8).

**Strongest reading.** Reaching TN takes of order tens of ns at 1e7 A/cm² in the adiabatic limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Correct the numbers.
- **Summary:** The paper's formula needs only about 25-35 ns at 1e7 A/cm², or 5e7 A/cm² at 1 ns.

### F-03: Nanopillar estimate

**Claim (verbatim).** "For a typical nanopillar with Rc = 1 kΩ, A = (50 nm)2, J = 10^7 A/cm2, τ = 1 ns, and δ = 5 nm, we obtain ∆T ≈ 1000 K" (p. 4)

**Internal evidence.** I = 1e11 × 2.5e-15 = 2.5e-4 A; I²Rτ = 6.25e-14 J; rho C V = 3e6 × 1.25e-23 = 3.75e-17 J/K; ΔT = 1.67e3 K.

**Literature.** kappa ≈ 7-10 W/m K [C-006] gives a diffusion length sqrt(Dτ) ≈ 50 nm in 1 ns, ten times δ.

**Alternatives.** Heat escaping to electrodes lowers ΔT by a large factor.

**Standard practice.** P-12.

**Strongest reading.** The input energy is large compared with the heat capacity of the chosen volume.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Correct the arithmetic and solve the heat equation with electrodes.
- **Summary:** The stated inputs give about 1700 K, and the adiabatic assumption fails for a 5 nm volume over 1 ns.

### F-04: Model as design guidance

**Claim (verbatim).** "We also provide a simple model to estimate the temperature rise in nanoscale devices under current pulses, giving practical guidance for device design." (Abstract)

**Internal evidence.** Two energy-balance formulas, both stated as adiabatic; two of the quoted numbers do not follow (F-02, F-03). The second puts all contact-resistance heat into a 5 nm magnetic volume. Nothing is compared with a measured temperature.

**Literature.** A Mn3Sn device model with substrate heat flow, checked against measurement, exists [C-007]. The diffusion length at 1 ns is about 50 nm [C-006].

**Alternatives.** Tunnel and contact dissipation is largely deposited in the electrodes.

**Standard practice.** P-12.

**Strongest reading.** The formulas bound the temperature rise from above for pulses much shorter than the diffusion time.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-006; C-007
- **Would settle it:** Present as an upper bound with its validity condition τ ≪ δ²/D, or validate a thermal model.
- **Summary:** An adiabatic upper bound with no validation; for the nanopillar case its assumption fails by a wide margin.

### F-05: Lower power with SOT

**Claim (verbatim).** "Because the barrier is thereby removed, even a modest SOT effective field can supply the necessary directional bias, reducing power consumption." (p. 4)

**Internal evidence.** No power estimate for either route.

**Literature.** Non-thermal switching regimes exist [C-002].

**Alternatives.** Heating to TN may cost more energy than a short non-thermal pulse.

**Standard practice.** P-7.

**Strongest reading.** A small bias may suffice to orient cooling domains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Compare write energy of heat-assisted and non-thermal switching in one device.
- **Summary:** No energy or torque comparison is made; heating past TN itself costs energy.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
