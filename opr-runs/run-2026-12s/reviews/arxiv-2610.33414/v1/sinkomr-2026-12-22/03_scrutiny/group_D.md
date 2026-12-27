# Group D: Model and interpretation

### D-01: Ideal threshold 1.28 meV

**Check.** With α = 1 (Ce/Te ≈ 1.6×10⁻²¹ J K⁻² inferred) 1.28 meV heats to about 0.5 K; cooling at Σ = 0.021 over 2 ns removes about 10⁻²³ J, about 5% of 2×10⁻²² J. A T⁴ law would cool less still. The simulation itself is in SI S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e), p. 13
- **Summary:** At Ep of order 1 meV cooling during the pulse is small, so the value is set by Ce and barely depends on the cooling law used.

### D-02: Model predicts 21.2 meV and reproduces the response

**Claim (verbatim).** "A thermal model using these measured parameters predicts 21.2 meV, quantitatively reproducing the observed switching response." (Abstract; p. 13)

**Internal evidence.** (21.2−18.1)/18.1 = 17%. The prediction carries no uncertainty; α alone is ±15%, which covers the 18.1 but Fig. 2(d) shows a systematic slope mismatch (B-05). Fig. 3(c) agrees well but with α = 8.9, a value fitted to those data.

**Literature.** Not applicable.

**Alternatives.** Agreement at one point could come from compensation between α and Ic(T) mapping.

**Standard practice.** P-11, P-9.

**Strongest reading.** A model with measured parameters predicts the threshold to about 20%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 4(e), p. 13
- **Would settle it:** Uncertainty on the prediction from α, Σ and Ic(T), and one stated parameter set for all figures.
- **Summary:** 21.2 meV is 17% above the quoted 18.1 and 22% above the plotted 17.4 meV, and the simulation departs by up to about 33% at other biases.

### D-03: Microscopic origin of the sensitivity gap

**Claim (verbatim).** "These results identify the microscopic origin of the sensitivity gap in graphene calorimeters" (Abstract; conclusion)

**Internal evidence.** Fig. 4(e) shows the simulated threshold rising mainly with α. The text itself says the origin 'may be associated with disorder-related effects'.

**Literature.** Cooling by defects or edges is reported elsewhere [C-015] [C-003].

**Alternatives.** Contact doping, proximitised regions, additional absorbing channels, or calibration error are not excluded.

**Standard practice.** P-5, P-8: naming a microscopic origin needs a test that separates candidates.

**Strongest reading.** The device's sensitivity is consistent with an enhanced effective heat capacity and strong cooling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e), p. 13
- **Would settle it:** Devices differing in edge length to area, disorder or contact geometry, or gate dependence of Ce and Σ.
- **Summary:** The gap is accounted for at the level of effective thermal parameters, mainly Ce; no microscopic mechanism is identified.

### D-04: Disorder suggested as the cause

**Claim (verbatim).** "The origin of the enhanced Ce and Σ may be associated with disorder-related effects, such as edge disorder or impurities, as suggested by previous studies in graphene30-32 and metallic nanostructures33." (p. 13)

**Internal evidence.** Stated with 'may', and no measurement is offered.

**Literature.** [31] reports phonon emission from atomic defects [C-015]. [30] reports guided edge supercurrents [C-016] and [32] edge-dependent nonlocal transport [C-017]; neither abstract treats heat capacity or cooling. [33] reports excess heat capacity in copper films of unknown origin [C-018].

**Alternatives.** Contact doping and proximity effects.

**Standard practice.** P-5.

**Strongest reading.** Disorder is a plausible cause of enhanced cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-015; C-016; C-017; C-018
- **Would settle it:** A source or measurement linking edge states to Ce.
- **Summary:** Halbertal supports defect cooling; the edge-current and edge-transport papers concern transport, not heat capacity or cooling.

### D-05: Extracted values are upper bounds

**Claim (verbatim).** "We also note that the experimentally extracted Ce, Σ, and Ethres likely represent upper bounds of the intrinsic parameters because our analysis assumes that the absorbed pulse energy is fully deposited into the graphene electron system." (p. 13)

**Internal evidence.** Losses outside graphene would make Σ and Ethres smaller. The line-attenuation calibration could be wrong either way, and a nonlinear fit window lowers τth and so Ce (C-01).

**Literature.** [C-003] notes contact dissipation as a possible loss.

**Alternatives.** As above.

**Standard practice.** P-2.

**Strongest reading.** Unaccounted losses would make the intrinsic Σ and energy smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** An error budget listing the sign of each systematic.
- **Summary:** The absorbed-fraction argument is one-sided for Σ, but attenuation error and fit-window bias in τth can act in either direction.

### D-06: Contacts block heat at 500 mK

**Check.** Te² = T0² + 2Ep/(Ce/Te): with 18.1 meV and the inferred Ce/Te for α = 12.4, Te ≈ 0.55 K, neglecting cooling. kBTe ≈ 0.05 meV is far below a gap for Tc ≈ 10 K. Reference [28] is a niobium conductivity parametrisation, not MoRe (metadata only [C-019]).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Summary:** Energy balance gives about 0.55 K, far below the MoRe gap scale.

### D-07: Anomalous dissipation reported elsewhere

**Check.** [14] reports Σ well above theory [C-003], [38] a large Σ in encapsulated graphene [C-004], [16] resonant interface cooling [C-006], [31] defect-mediated emission [C-015]. [37] is a theory of resonant defect-assisted cooling (abstract) [C-022].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-006; C-015; C-022
- **Summary:** The opened sources report enhanced or unexpected cooling in graphene devices.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
