# Performance and implications

### F-01: We find an optimal fidelity of 98.9% in 332

**Claim (verbatim).** "We find an optimal fidelity of 98.9% in 332 ns" (p. 23, Fig. 16)

**Internal evidence.** The star at about .011±.001 error near 330±10 ns matches the caption. Adding .10+.72+.26 gives 1.08%, leaving 98.92%. The 50000-shot binomial scale is .047 percentage points.

**Literature.** [C-026] Repeatability and assignment have distinct error contributions.

**Alternatives.** Choosing a minimum over pulse settings biases future performance. The claim reports the sampled optimum.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** We find an optimal fidelity of 98.9% in 332 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 23, Fig. 16; paper: C4, E1 and G; C-026
- **Summary:** The star at about .011±.001 error near 330±10 ns matches the caption

### F-02: a good approximation of the QND measurement fidelity FQND

**Claim (verbatim).** "a good approximation of the QND measurement fidelity FQND in that region" (p. 22, Fig. 16)

**Internal evidence.** E1 reports agreement with repeatability in a small region.

**Literature.** [C-026] Repeatability and assignment have distinct error contributions.

**Alternatives.** A repeatable misassignment and a common preparation error can mimic agreement. The second statistic is not plotted. This distinction remains relevant even when assignment is close to unity.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** E1 reports agreement with repeatability in a small region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22, Fig. 16; paper: C4, E1 and G; C-026
- **Would settle it:** Measure the joint assignment and final-state confusion tensor.
- **Summary:** E1 reports agreement with repeatability in a small region.

### F-03: the remaining error contribution ϵℓ = [P (ℓm 0s

**Claim (verbatim).** "the remaining error contribution ϵℓ = [P (ℓm |0s ) + P (ℓm |1s )]/2 = 0.26% stems from leakage to higher excited states" (p. 23, Fig. 16)

**Internal evidence.** The classified tail accounts for about .26 points, completing the reported total.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A high-angle bin also collects overlap and prep faults.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** The classified tail accounts for about .26 points, completing the reported total.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Check the leakage threshold with calibrated higher states.
- **Summary:** The classified tail accounts for about .26 points, completing the reported total.

### F-04: This points towards a significant measurement-induced relaxation

**Claim (verbatim).** "This points towards a significant measurement-induced relaxation" (p. 23, Fig. 16)

**Internal evidence.** The assumed speedup accounts for the observed discrepancy numerically.

**Literature.** References 68 69 70 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** Driven decay is inferred by matching the budget. Excitation or assignment errors also absorb that remainder.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** The assumed speedup accounts for the observed discrepancy numerically.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Measure driven relaxation versus dwell at 5000 photons.
- **Summary:** The assumed speedup accounts for the observed discrepancy numerically.

### F-05: allowing a fair comparison of the measured drive-induced excitations

**Claim (verbatim).** "allowing a fair comparison of the measured drive-induced excitations" (p. 25, Appendix G, Fig. 19 on p. 26)

**Internal evidence.** The stimulation duration is shared, so the gross trends can be compared.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Preparation and depletion differ. The 270 kHz drive change is .087 cavity linewidth and narrow defects can resolve it.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** The stimulation duration is shared, so the gross trends can be compared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 25, Appendix G, Fig. 19 on p. 26; paper: C4, E1 and G
- **Would settle it:** Use matched pulses and detunings under both conditions.
- **Summary:** The stimulation duration is shared, so the gross trends can be compared.

### F-06: charge sensitivity is restored, exposing the system to chargeinduced

**Claim (verbatim).** "charge sensitivity is restored, exposing the system to chargeinduced decoherence" (p. 6, Fig. 18)

**Internal evidence.** At zero leading coefficient the 01 slope has magnitude 8EC/h=.824 GHz per unit charge away from corners. This exposes the frequency to slow offsets.

**Literature.** [C-033] The charge Hamiltonian connects dispersion to the Josephson to charging energy ratio.

**Alternatives.** Static dispersion alone cannot set a decoherence time, which this exposure claim does not specify.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** charge sensitivity is restored, exposing the system to chargeinduced decoherence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 18; paper: C4, E1 and G; C-033
- **Summary:** At zero leading coefficient the 01 slope has magnitude 8EC/h=.824 GHz per unit charge away from corners

### F-07: triggers unwanted transitions through Landau-Zener processes

**Claim (verbatim).** "triggers unwanted transitions through Landau-Zener processes" (p. 6, outlook, Fig. 19 on p. 26)

**Internal evidence.** Gap narrowing makes finite-speed passage a plausible hazard.

**Literature.** [C-045] Passage probability depends on local speed and gap.

**Alternatives.** At a true crossing with no mixing matrix element, fixed charge states can pass unchanged. Charge and local speed are uncontrolled here. An exact crossing is especially sensitive to which basis is tracked.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** Gap narrowing makes finite-speed passage a plausible hazard.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, outlook, Fig. 19 on p. 26; paper: C4, E1 and G; C-045
- **Would settle it:** Demonstrate gap-dependent slope scaling.
- **Summary:** Gap narrowing makes finite-speed passage a plausible hazard.

### F-08: the transmon is expected to suffer from measurement-induced dephasing

**Claim (verbatim).** "the transmon is expected to suffer from measurement-induced dephasing due to the resonant nature of the resonator drive" (p. 6, Eq. D5)

**Internal evidence.** Conditional output distributions in Fig. 14 carry state information. Tracing out distinguishable coherent output fields reduces off-diagonal magnitude by their overlap. The conditional-field explanation uses only the measured separation.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** At the ideal contrast null this contribution diminishes. This is a regime expectation.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** the transmon is expected to suffer from measurement-induced dephasing due to the resonant nature of the resonator drive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. D5; paper: C4, E1 and G
- **Summary:** The conditional output distributions in Fig. 14 carry state information, so an unobserved output field can reduce coherence.

### F-09: Detuning the drive is expected to significantly reduce the

**Claim (verbatim).** "Detuning the drive is expected to significantly reduce the measurement-induced dephasing rate" (p. 6, Eq. D5)

**Internal evidence.** For fixed input a detuned Lorentzian lowers occupation and often distinguishability.

**Literature.** References 13 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** At fixed desired modulation the drive is retuned in strength. The response and bath contribution can then differ.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** For fixed input a detuned Lorentzian lowers occupation and often distinguishability.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. D5; paper: C4, E1 and G
- **Would settle it:** Measure Ramsey decay at equal occupation versus detuning.
- **Summary:** For fixed input a detuned Lorentzian lowers occupation and often distinguishability.

### F-10: Control of the offset charge in combination with pulse

**Claim (verbatim).** "Control of the offset charge in combination with pulse shaping will mitigate the charge sensitivity and Landau-Zener transitions near the collapse point" (p. 6, outlook, Fig. 19 on p. 26)

**Internal evidence.** Fixing charge away from degeneracies opens a useful gap and ramp shaping changes passage rates.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** At the ideal zero the slope within the interval is independent of offset. A fixed bias does not restore exponential immunity.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** Fixing charge away from degeneracies opens a useful gap and ramp shaping changes passage rates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, outlook, Fig. 19 on p. 26; paper: C4, E1 and G
- **Would settle it:** Calculate noise-filtered transfer for a specified bias trajectory.
- **Summary:** Fixing charge away from degeneracies opens a useful gap and ramp shaping changes passage rates.

### F-11: This will enable the quantum control of the transmon

**Claim (verbatim).** "This will enable the quantum control of the transmon near the collapse and in the inverted regime" (p. 6, outlook, Fig. 19 on p. 26)

**Internal evidence.** The proposal outlines a control target. No coherent gate or fringe through the blind interval is reported.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Recovered populations alone are compatible with a fully dephased state.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The proposal outlines a control target.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, outlook, Fig. 19 on p. 26; paper: C4, E1 and G
- **Would settle it:** Demonstrate a phase-controlled Ramsey operation in the second lobe.
- **Summary:** The proposal outlines a control target

### F-12: sets a new limitation for strongly driven Josephson circuits.

**Claim (verbatim).** "sets a new limitation for strongly driven Josephson circuits." (p. 5, Fig. 4)

**Internal evidence.** The compact island gives a limitation beyond isolated resonances. At the root 4EC/h≈.412 GHz sets the integer-charge spacing while higher bins rise and readout separation approaches zero. Charge and symmetry permit such a sensitivity window even if odd absorption is suppressed. The headline includes the abstract’s limitation beyond isolated transitions. A parity filter does not prevent Bessel suppression because the period average itself is even.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The pulse crosses a region where the model predicts changing charge character. Heating and irreversible transitions also contribute. Prior freezing [C-034] and the limitations discussed in [C-032] narrow novelty to this operating constraint and demonstration. A universal new bound across shunted, biased and detuned devices does not follow. The practical operating constraint survives these qualifications.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The compact island gives a limitation beyond isolated resonances.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4; paper: C4, E1 and G; C-032; C-034
- **Would settle it:** Map the speed and error limit against a matched configuration avoiding the first zero.
- **Summary:** The compact island gives a limitation beyond isolated resonances

### F-13: gives the first evidence of this phenomenon

**Claim (verbatim).** "gives the first evidence of this phenomenon" (p. 2, Fig. 4)

**Internal evidence.** The cited theory already discusses suppression. The device provides a specific paired measurement.

**Literature.** [C-034] Floquet freezing suppresses the Josephson nonlinearity in a shunted device.

**Alternatives.** First experimental priority requires a scope-defined search spanning phase-sensitive measurements beyond this bibliography.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The cited theory already discusses suppression.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2, Fig. 4; paper: C4, E1 and G; C-034
- **Would settle it:** Verify chronology for earlier signed driven Josephson responses.
- **Summary:** The cited theory already discusses suppression

### F-14: our circuit uniquely produces an effective cos 2φ̂ contribution

**Claim (verbatim).** "our circuit uniquely produces an effective cos 2φ̂ contribution at higher order of the potential averaging" (p. 6, outlook, Eq. C12 on p. 17)

**Internal evidence.** The finite-frequency correction can produce a second harmonic. Translation symmetry permits coherent two-pair hopping.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis. [C-032] The flux-driven calculation predicts pair breaking near the Bessel zero.

**Alternatives.** The construction in [31] also gives a double-period potential. Page 6 contrasts the hardware with mesoscopic junctions and multimode devices, explicitly citing [30–32] for the mechanism. The design distinction survives. Naming that comparison class would remove the ambiguity about priority. Reference [32] Fig. 4 also treats a sinusoidally flux-driven SQUID at the Bessel zero.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The finite-frequency correction can produce a second harmonic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, outlook, Eq. C12 on p. 17; paper: C4, E1 and G; C-030; C-031; C-032
- **Would settle it:** Define the combination of constraints that makes the implementation distinct.
- **Summary:** The finite-frequency correction can produce a second harmonic

### F-15: while simultaneously canceling the cos φ̂ contribution at the

**Claim (verbatim).** "while simultaneously canceling the cos φ̂ contribution at the collapse point" (p. 6, outlook, Eq. C12 on p. 17)

**Internal evidence.** At the first J0 root the leading single harmonic vanishes and J2 is nonzero. C12 and Fig. 13 give the paired mechanism. The first Bessel factor controls the cancellation to lowest order.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Finite-frequency residuals limit the cancellation to the expansion order.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** while simultaneously canceling the cos φ̂ contribution at the collapse point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, outlook, Eq. C12 on p. 17; paper: C4, E1 and G
- **Summary:** At the first J0 root the leading single harmonic vanishes and J2 is nonzero

### F-16: This paves the way for a fully dynamical implementation

**Claim (verbatim).** "This paves the way for a fully dynamical implementation of an intrinsically protected qubit." (p. 6, outlook, Eq. C12 on p. 17)

**Internal evidence.** The circuit supplies a way to suppress the first harmonic while retaining a pair channel. Even the larger reported 17 MHz is only .165 of EC/h. By the printed formula the ratio is .079. Pair hopping is allowed by symmetry but the barrier is shallow. The headline concerns feasibility of a route, not present logical performance. In the ideal SQUID the two-pair matrix element is about 4 MHz at the zero.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis. [C-032] The flux-driven calculation predicts pair breaking near the Bessel zero.

**Alternatives.** The outlook acknowledges the small coefficient in C4. Protection would need a deep double well, suppressed odd terms, leakage control and coherence against the relevant baths. Raising EJ or lowering drive frequency to gain a larger pair term can also reopen resonances. The evidence supports the pair mechanism. The extrapolation to an operating regime with intrinsic protection needs a feasible parameter range because the desired barrier and the driven error rates both change with drive and junction energy. Figure 19 shows why leakage removal would require an explicit design.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The circuit supplies a way to suppress the first harmonic while retaining a pair channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, outlook, Eq. C12 on p. 17; paper: C4, E1 and G; C-030; C-031; C-032
- **Would settle it:** Show an accessible parameter set with protected splitting, gap and driven error rates versus a matched ordinary qubit.
- **Summary:** The circuit supplies a way to suppress the first harmonic while retaining a pair channel

### F-17: All data, analysis code, and measurement software are publicly

**Claim (verbatim).** "All data, analysis code, and measurement software are publicly available [54]." (p. 6, availability)

**Internal evidence.** The public ZIP directory and sampled notebooks include analysis and acquisition scripts for the principal figures. Figure 3 and Figure 4 both contain acquisition-related folders in the central directory. Spectroscopy acquisition 1317 was separately extracted and its ZIP CRC checked. Its measured complex responses yielded the revived branch.

**Literature.** [C-054] The repository lists analysis notebooks and measurements. [C-054] supplies analysis details, with archive coverage limited to the inspected files.

**Alternatives.** A directory cannot certify every instrument program, dependency and dataset. The statement on p6 is broader than the archive sample.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The public ZIP directory and sampled notebooks include analysis and acquisition scripts for the principal figures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, availability; paper: C4, E1 and G; C-054
- **Would settle it:** Provide a versioned execution manifest covering every panel and control script.
- **Summary:** The public ZIP directory and sampled notebooks include analysis and acquisition scripts for the principal figures

### F-18: collapse and inversion of the Josephson potential is a

**Claim (verbatim).** "collapse and inversion of the Josephson potential is a far more general feature of Josephson circuits under strong drives" (p. 3, Eq. B)

**Internal evidence.** B11 and the harmonic expansion extend the result to several sinusoidally phase-driven circuits.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A static shunt can force the total minimum to stay at zero even when the Josephson term changes sign.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** B11 and the harmonic expansion extend the result to several sinusoidally phase-driven circuits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Eq. B; paper: C4, E1 and G
- **Would settle it:** Give the averaging and stability inequalities for each proposed circuit.
- **Summary:** B11 and the harmonic expansion extend the result to several sinusoidally phase-driven circuits.

### F-19: opens up novel avenues for the control of superconducting

**Claim (verbatim).** "opens up novel avenues for the control of superconducting circuits, and the autonomous stabilization of noise-resilient quantum states." (p. 1, Eq. C12 on p. 17)

**Internal evidence.** The conditional drive and variable curvature offer a control resource.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis. [C-032] The flux-driven calculation predicts pair breaking near the Bessel zero.

**Alternatives.** Noise protection and autonomous repumping require a separate demonstrated mechanism. C4 explicitly puts this device outside protection. This remains a direction for development.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** The conditional drive and variable curvature offer a control resource.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Eq. C12 on p. 17; paper: C4, E1 and G; C-030; C-031; C-032
- **Would settle it:** Calculate logical lifetime with the drive and dissipator included.
- **Summary:** The conditional drive and variable curvature offer a control resource.

### F-20: This resilience enables us to access drive powers

**Claim (verbatim).** "This resilience enables us to access drive powers" (p. 1, Fig. 3 on p. 4)

**Internal evidence.** Figure 19 shows that many ground-prepared shots return through the first lobe, while Fig. 3 spans well beyond its minimum.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** This operational access is compatible with losses near selected resonances and depends on pulse choice.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** This resilience enables us to access drive powers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1, Fig. 3 on p. 4; paper: C4, E1 and G
- **Summary:** Figure 19 shows that many ground-prepared shots return through the first lobe, while Fig. 3 spans well beyond its minimum.

### F-21: Since the strength of drive-activated processes depends on the

**Claim (verbatim).** "Since the strength of drive-activated processes depends on the Josephson energy" (p. 5, conclusion, Fig. 3 on p. 4)

**Internal evidence.** The nonlinear terms in C6 scale with junction energy, and Eq. 2 makes the readout dependence explicit.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Other couplings can add independent forces, compatible with a dependence.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-12, P-14, P-33, P-15).

**Strongest reading.** Since the strength of drive-activated processes depends on the Josephson energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, conclusion, Fig. 3 on p. 4; paper: C4, E1 and G
- **Summary:** The nonlinear terms in C6 scale with junction energy, and Eq. 2 makes the readout dependence explicit.

### F-22: speeding up the decay of M by ∼25%

**Claim (verbatim).** "speeding up the decay of M by ∼25%" (p. 22, Fig. 16)

**Internal evidence.** The shaped trace falls earlier in 16c.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Its peak height also differs, making a 25% time change dependent on the reference point and fit.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-21, P-22).

**Strongest reading.** The shaped trace falls earlier in 16c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Fit normalized ring-down with the same window and specify time or rate.
- **Summary:** The shaped trace falls earlier in 16c.

### F-23: which reduces the excited state thermal population to a

**Claim (verbatim).** "which reduces the excited state thermal population to a value below 0.1%" (p. 22, Fig. 16)

**Internal evidence.** Postselection removes the visible thermal tail in the input model.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** A Gaussian overlap describes classification. Re-excitation during depletion can repopulate level one.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-21, P-22).

**Strongest reading.** Postselection removes the visible thermal tail in the input model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Probe residual excitation with independent thermometry after the idle.
- **Summary:** Postselection removes the visible thermal tail in the input model.

### F-24: Transitions between the ground and excited states contribute ϵt

**Claim (verbatim).** "Transitions between the ground and excited states contribute ϵt = 0.72%" (p. 23, Fig. 16)

**Internal evidence.** The error budget leaves about .74 points after .10 and .26 using rounded figures, compatible with .72.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Overlap, selection and actual switching can trade within the threshold model.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-21, P-22).

**Strongest reading.** The error budget leaves about .74 points after .10 and .26 using rounded figures, compatible with .72.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Fit time-resolved transitions with an independently determined confusion matrix.
- **Summary:** The error budget leaves about .74 points after .10 and .26 using rounded figures, compatible with .72.

### F-25: the driven relaxation time is 40% of the undriven

**Check.** This is an explicit assumption. With 4/κ=.205 µs and .332 µs interrogation, .205/142+.332/(2×.4×71)=.00729, close to .72%. The calculation checks conditional consistency only. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** This is an explicit assumption

### F-26: the overlap of the ground and excited state distributions

**Claim (verbatim).** "the overlap of the ground and excited state distributions results in an error of ϵo = 0.1%" (p. 23, Fig. 16)

**Internal evidence.** The narrow distributions in the inset support small overlap at the selected threshold.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The tails and covariance of the fit are unresolved on the main graph.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-21, P-22).

**Strongest reading.** The narrow distributions in the inset support small overlap at the selected threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23, Fig. 16; paper: C4, E1 and G
- **Would settle it:** Give integrated Gaussian tails against held-out preparation data.
- **Summary:** The narrow distributions in the inset support small overlap at the selected threshold.

### F-27: the measurement rate increases significantly faster for the three-segment

**Check.** The darker curve reaches larger squared field difference by t2 in 16c with shaped filling. The stronger transient supplies extra incident energy. The comparison fixes duration. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The darker curve reaches larger squared field difference by t2 in 16c with shaped filling.

### F-28: the assignment infidelity decreases with increasing A1

**Check.** The short-duration curves in 16e order with increasing first amplitude, then approach a common floor. Noise at long durations limits strict pointwise ordering. The text specifies the short-time benefit. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The short-duration curves in 16e order with increasing first amplitude, then approach a common floor.

### F-29: we typically measure a sizable thermal population in 1⟩

**Check.** Thermal detailed balance at 1.972 GHz gives hf/kB≈94.6 mK and excited fractions .041–.086 at 30–40 mK, consistent to the stated approximate temperature scale. Residual preparation error could affect the edges. Table I gives 35 mK. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Thermal detailed balance at 1.972 GHz gives hf/kB≈94.6 mK and excited fractions .041–.086 at 30–40 mK, consistent to the stated approximate temperature scale.

### F-30: They typically feature mesoscopic junctions [47–50], or multiple circuit-modes

**Claim (verbatim).** "They typically feature mesoscopic junctions [47–50], or multiple circuit-modes" (p. 6, Fig. 6)

**Internal evidence.** The device discussion describes two example classes.

**Literature.** References 47 48 49 50 51 52 53 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** Their prevalence requires checking the junction and mode counts in the cited designs.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** The device discussion describes two example classes.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6, Fig. 6; paper: C4, E1 and G
- **Would settle it:** Verify [47–53] against a common classification.
- **Summary:** The device discussion describes two example classes.

### F-31: fully protected cos 2φ̂ qubit

**Claim (verbatim).** "fully protected cos 2φ̂ qubit" (p. 1, Eq. C12 on p. 17)

**Internal evidence.** The cited proposal demonstrates a theoretical route to suppress logical flips with a driven double well.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis. [C-032] The flux-driven calculation predicts pair breaking near the Bessel zero.

**Alternatives.** A small harmonic does not ensure a full protection budget, and the comparison protocol adds leakage removal. The conclusion presents this as a future possibility.

**Standard practice.** Match the inferred performance to the preparation, duration and regime actually tested. (P-14, P-21, P-28, P-15).

**Strongest reading.** The cited proposal demonstrates a theoretical route to suppress logical flips with a driven double well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Eq. C12 on p. 17; paper: C4, E1 and G; C-030; C-031; C-032
- **Would settle it:** Specify the required protection metric and rates for a single driven device.
- **Summary:** The cited proposal demonstrates a theoretical route to suppress logical flips with a driven double well.

## Group F summary

- Verdicts: 10 Supported, 18 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
