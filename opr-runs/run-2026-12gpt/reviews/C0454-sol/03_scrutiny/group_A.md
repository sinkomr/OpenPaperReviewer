# Circuit and context

### A-01: leverage microwave drives for control and measurement of quantum

**Check.** The preparation and reflected channel in Fig. 4 implement both microwave operations. This supplies a direct example even though [1] remains a background record. The coil supplies a separate static bias. References 1 are background here. Their contents are unverified. The judgement uses the internal test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The preparation and reflected channel in Fig. 4 implement both microwave operations.

### A-02: increasing the drive power is desirable for improving the

**Claim (verbatim).** "increasing the drive power is desirable for improving the efficiency of these operations, it eventually triggers unwanted transitions to uncontrolled states" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** High drive can cause leakage, as the nonmonotonic populations in Fig. 19 show.

**Literature.** [C-016] Energy exchange and inelastic scattering are both possible in the drive scans.

**Alternatives.** The word eventually depends on sweep and loss thresholds.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-16, P-17, P-25, P-15).

**Strongest reading.** High drive can cause leakage, as the nonmonotonic populations in Fig. 19 show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3; C-016
- **Would settle it:** Specify a pulse family and detectable loss.
- **Summary:** High drive can cause leakage, as the nonmonotonic populations in Fig. 19 show.

### A-03: careful choice of circuit symmetries and parameters can mitigate

**Claim (verbatim).** "careful choice of circuit symmetries and parameters can mitigate these effects" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** Removing the odd Fourier sector at zero bias suppresses a class of pathways in Fig. 11.

**Literature.** [C-024] Independent parity holds for the ideal symmetric interaction. [C-026] Repeatability and assignment have distinct error contributions. [C-028] The high-frequency experiment supports reduced absorption in a different architecture.

**Alternatives.** Residual allowed crossings are compatible with mitigation.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-16, P-17, P-25, P-15).

**Strongest reading.** careful choice of circuit symmetries and parameters can mitigate these effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3; C-024; C-026; C-028
- **Summary:** Removing the odd Fourier sector at zero bias suppresses a class of pathways in Fig. 11.

### A-04: the presence of spurious circuit modes spoils the resilience

**Claim (verbatim).** "the presence of spurious circuit modes spoils the resilience to high power" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** Added modes can introduce resonances within the sweep.

**Literature.** [C-016] Energy exchange and inelastic scattering are both possible in the drive scans. [C-029] Additional modes can reopen leakage channels in nonlinear designs.

**Alternatives.** An uncoupled or far detuned mode leaves the drive range intact.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-16, P-17, P-25, P-15).

**Strongest reading.** Added modes can introduce resonances within the sweep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3; C-016; C-029
- **Would settle it:** Specify coupling and detuning limits.
- **Summary:** Added modes can introduce resonances within the sweep.

### A-05: replacing the conventional linear dipole coupling between qubit and

**Claim (verbatim).** "replacing the conventional linear dipole coupling between qubit and resonator by a native nonlinear coupling could eliminate all odd-parity transitions" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** A symmetric product eliminates odd resonator harmonics at the sweet spot.

**Literature.** [C-024] Independent parity holds for the ideal symmetric interaction. [C-026] Repeatability and assignment have distinct error contributions.

**Alternatives.** Offset charge and junction mismatch limit which parity is protected.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-16, P-17, P-25, P-15).

**Strongest reading.** A symmetric product eliminates odd resonator harmonics at the sweet spot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3; C-024; C-026
- **Would settle it:** Specify photon parity and symmetry conditions.
- **Summary:** A symmetric product eliminates odd resonator harmonics at the sweet spot.

### A-06: asymptotic suppression by placing the resonator much higher in

**Check.** Moving the photon energy beyond low ladder spacings forces access to weakly coupled levels in the high-frequency limit. A finite ratio still admits resonances. [C-028] The high-frequency experiment supports reduced absorption in a different architecture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Moving the photon energy beyond low ladder spacings forces access to weakly coupled levels in the high-frequency limit.

### A-07: a grounded transmon embedding a symmetric SQUID is read

**Check.** Figure 9 connects the island to ground through two arms and places the hook in the return path. Figure 2 shows the actual island and readout channel. A direct electric dipole alone misses the shared phase. Table I bounds junction asymmetry below .03, so symmetric denotes the nominal layout. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure 9 connects the island to ground through two arms and places the hook in the return path

### A-08: pI = 0.49 of the resonator current

**Claim (verbatim).** "pI = 0.49 of the resonator current" (p. 3, Fig. 10 on p. 14)

**Internal evidence.** The simulated 34/70 = .486 in Table II rounds to the stated participation.

**Literature.** [C-024] Independent parity holds for the ideal symmetric interaction. [C-026] Repeatability and assignment have distinct error contributions. [C-029] Additional modes can reopen leakage channels in nonlinear designs.

**Alternatives.** This is a design estimate. A current probe would test fabrication separately.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-1, P-3).

**Strongest reading.** pI = 0.49 of the resonator current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 10 on p. 14; paper: Table I and C1–3; C-024; C-026; C-029
- **Summary:** The simulated 34/70 = .486 in Table II rounds to the stated participation.

### A-09: pL = 0.49 of the resonator inductance

**Claim (verbatim).** "pL = 0.49 of the resonator inductance" (p. 3, Fig. 9 on p. 13)

**Internal evidence.** C8–10 give L≈ℏω/(2I²)=.545 nH at 70 nA, so .270/.545=.495.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Rounding accounts for the small difference.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-1, P-3).

**Strongest reading.** pL = 0.49 of the resonator inductance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 9 on p. 13; paper: Table I and C1–3
- **Summary:** C8–10 give L≈ℏω/(2I²)=.545 nH at 70 nA, so .270/.545=.495.

### A-10: cross-Kerr interaction with amplitude χz /2π = −122 kHz

**Claim (verbatim).** "cross-Kerr interaction with amplitude χz /2π = −122 kHz in the small n limit" (p. 3, Table I)

**Internal evidence.** C19 gives −(.0216²/8)√(8×103×5220) MHz ≈ −121 kHz, consistent with Table I at design precision.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A parasitic dipole could contribute but the native term suffices in scale.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-1, P-3).

**Strongest reading.** cross-Kerr interaction with amplitude χz /2π = −122 kHz in the small n limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Table I; paper: Table I and C1–3
- **Summary:** C19 gives −(.0216²/8)√(8×103×5220) MHz ≈ −121 kHz, consistent with Table I at design precision.

### A-11: the regime ωa /ω01 ≫ 1

**Claim (verbatim).** "the regime ωa /ω01 ≫ 1" (p. 3, Table I)

**Internal evidence.** The measured frequency ratio is 8.0536/1.9716=4.08, a useful separation.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** An asymptotic hierarchy for higher states does not follow.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-15).

**Strongest reading.** The measured frequency ratio is 8.0536/1.9716=4.08, a useful separation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Table I; paper: Table I and C1–3
- **Would settle it:** Use the actual ratio and replica detunings.
- **Summary:** The measured frequency ratio is 8.0536/1.9716=4.08, a useful separation.

### A-12: The next one is the first excited mode of

**Claim (verbatim).** "The next one is the first excited mode of the quarter-wavelength resonator, with a frequency greater than 20 GHz, way above the lowest package mode" (p. 12, Fig. 9)

**Internal evidence.** HFSS places the next line mode above the package fundamental in the simulated design.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The model outputs and boundary sensitivity are absent from Fig. 9.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-1, P-3).

**Strongest reading.** HFSS places the next line mode above the package fundamental in the simulated design.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12, Fig. 9; paper: Table I and C1–3
- **Would settle it:** Release the eigenmode spectrum with package loading.
- **Summary:** HFSS places the next line mode above the package fundamental in the simulated design.

### A-13: demonstrating a 40% increase as compared to the Square

**Check.** .49/.35−1=.40 for the two simulated layouts. Comparing against Bell changes the denominator. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** .49/.35−1=.40 for the two simulated layouts.

### A-14: the current running through the SQUID only increases by

**Claim (verbatim).** "the current running through the SQUID only increases by 14%" (p. 15, Table II)

**Internal evidence.** Table II implies a modest increase, 34/31−1=9.7% from the displayed entries. The difference is small for the design conclusion.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Rounding by half a nA allows at most 34.5/30.5−1=13.1%.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-16, P-17, P-25, P-15).

**Strongest reading.** Table II implies a modest increase, 34/31−1=9.7% from the displayed entries.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15, Table II; paper: Table I and C1–3
- **Would settle it:** Give unrounded currents and baseline.
- **Summary:** Table II implies a modest increase, 34/31−1=9.7% from the displayed entries

### A-15: decreases the zero-point current fluctuations of the resonator by

**Check.** 70/87=.805, a 19.5% fall compatible with 20%. Higher participation compensates partly. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 70/87=.805, a 19.5% fall compatible with 20%.

### A-16: reduces the dipolar coupling by a factor greater than

**Check.** 7.9/3.4=2.32 for Square to Bell. Half-Bell instead gives 1.93, distinguished in the text. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 7.9/3.4=2.32 for Square to Bell.

### A-17: In the steady state, we find ϕ∆ = −

**Claim (verbatim).** "In the steady state, we find ϕ∆ = − 12 pϕa ," (p. 13, Eq. C3)

**Internal evidence.** The stationary value solves 4x/p+2(2x+a)/(1−p)=0 after multiplying by inductance. Differentiating C2b gives positive restoring terms on the left with positive inertia.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** C3 prints destabilizing stiffness signs for dynamics. The static solution is insensitive to that overall force sign.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-17, P-32, P-15).

**Strongest reading.** In the steady state, we find ϕ∆ = − 12 pϕa .

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 13, Eq. C3; paper: Table I and C1–3
- **Summary:** The stationary value solves 4x/p+2(2x+a)/(1−p)=0 after multiplying by inductance

### A-18: φzpf = 0.09 are the zero-point phase fluctuations of

**Claim (verbatim).** "φzpf = 0.09 are the zero-point phase fluctuations of the resonator" (p. 3, Eq. C7)

**Internal evidence.** C10 and Table II imply about 70 nA. At 8.054 GHz this implies .545 nH and C7 gives √(π×27.6/6453)=.116, compared with .09.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Distributed and lumped definitions can differ. The cross-Kerr independently pins the product better than this split.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-17, P-32, P-1, P-3).

**Strongest reading.** C10 and Table II imply about 70 nA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Eq. C7; paper: Table I and C1–3
- **Would settle it:** Give the impedance mapping for the quoted phase.
- **Summary:** C10 and Table II imply about 70 nA

### A-19: where p = pI pL is the coupling dilution

**Check.** Multiplying LS/La by IS/Izpf gives C8 identically. Treating the geometry factor as unity would miss dilution. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Multiplying LS/La by IS/Izpf gives C8 identically.

### A-20: effectively flux-drives the transmon with θac = pφzpf n,

**Claim (verbatim).** "effectively flux-drives the transmon with θac = pφzpf n," (p. 3, Eq. C11)

**Internal evidence.** In C6 the coherent quadrature contributes twice the amplitude, canceling the half-angle. Thus .49²×.09×√12300=2.397, within rounded inputs of 2.405.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The square root is visible in the PDF. Line extraction detaches it. Phase-bias calculation uses the physical square root.

**Standard practice.** Compare the mode calculation with the measured low-power parameters and distinguish predictions from measured quantities. (P-17, P-32, P-15).

**Strongest reading.** effectively flux-drives the transmon with θac = pφzpf n.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Eq. C11; paper: Table I and C1–3
- **Summary:** In C6 the coherent quadrature contributes twice the amplitude, canceling the half-angle

### A-21: At their heart, Josephson junctions provide the nonlinearity necessary

**Check.** Expansion of the junction cosine contains a quartic term, and Fig. 16 demonstrates driven preparation. A harmonic LC alone has equal spacings. References 1 are background here. Their contents are unverified. The judgement uses the internal test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Expansion of the junction cosine contains a quartic term, and Fig. 16 demonstrates driven preparation.

### A-22: The strength of these nonlinear interactions grows with the

**Claim (verbatim).** "The strength of these nonlinear interactions grows with the drive amplitude" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** At weak field the linearized force initially grows with drive.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The J1 channel eventually falls, so monotonic growth cannot be general.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-17, P-32, P-15).

**Strongest reading.** At weak field the linearized force initially grows with drive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3
- **Would settle it:** Restrict the range to perturbative operation.
- **Summary:** At weak field the linearized force initially grows with drive.

### A-23: stronger drives could accelerate qubit control [2, 3] and

**Claim (verbatim).** "stronger drives could accelerate qubit control [2, 3] and readout" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** The shorter separation time in Fig. 16 supports possible readout acceleration.

**Literature.** References 2 3 4 5 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** Gate speed was not tested here.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-17, P-32, P-15).

**Strongest reading.** The shorter separation time in Fig. 16 supports possible readout acceleration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3
- **Would settle it:** Compare equal-error gate times across amplitudes.
- **Summary:** The shorter separation time in Fig. 16 supports possible readout acceleration.

### A-24: and improve coupler operation [6, 7], the stabilization of

**Claim (verbatim).** "and improve coupler operation [6, 7], the stabilization of noise-resilient quantum states [8, 9], or the Floquet engineering of Hamiltonians" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** The introductory applications point to several distinct platforms outside the supplied data.

**Literature.** References 6 7 8 9 10 11 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** The device has no coupler or code performance series.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-17, P-32, P-15).

**Strongest reading.** The introductory applications point to several distinct platforms outside the supplied data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3
- **Would settle it:** Verify operating benchmarks in [6–11].
- **Summary:** The introductory applications point to several distinct platforms outside the supplied data.

### A-25: strong drives will be needed to prepare nonclassical mechanical

**Claim (verbatim).** "strong drives will be needed to prepare nonclassical mechanical states to test gravitational collapse models" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** The mechanical proposal is external to the measured device.

**Literature.** References 12 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** A power requirement depends on the target mass and coherence.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-17, P-32, P-15).

**Strongest reading.** The mechanical proposal is external to the measured device.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3
- **Would settle it:** Inspect the protocol and drive budget in [12].
- **Summary:** The mechanical proposal is external to the measured device.

### A-26: One of the most prominent mechanisms responsible is the

**Claim (verbatim).** "One of the most prominent mechanisms responsible is the activation of multi-excitation resonances" (p. 1, Fig. 1 on p. 2)

**Internal evidence.** Fig. 11 supplies the folding mechanism and the resolved small gaps. The opened ionization treatment supplies an independent example.

**Literature.** [C-018] Branch following links replicas to excitation in a driven transmon.

**Alternatives.** Bath-assisted channels also matter.

**Standard practice.** Check the cited mechanism in the stated regime before generalizing to higher drive. (P-17, P-32, P-15).

**Strongest reading.** One of the most prominent mechanisms responsible is the activation of multi-excitation resonances.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1, Fig. 1 on p. 2; paper: Table I and C1–3; C-018
- **Summary:** Fig. 11 supplies the folding mechanism and the resolved small gaps.

## Group A summary

- Verdicts: 15 Supported, 8 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
