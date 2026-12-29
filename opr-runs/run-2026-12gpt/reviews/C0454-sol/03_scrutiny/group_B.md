# Averaging and harmonics

### B-01: zero at θac ≈ 2.405

**Check.** The series Σ(−x²/4)^k/(k!)² crosses at 2.40482556. Figure 6 is consistent. Higher roots lie outside this initial neighborhood. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The series Σ(−x²/4)^k/(k!)² crosses at 2.40482556

### B-02: If the drive frequency ωd is higher than the

**Claim (verbatim).** "If the drive frequency ωd is higher than the transmon transition frequencies, this modulation can be averaged out" (p. 2, Eq. B4)

**Internal evidence.** Cycle averaging works away from active replicas here.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Being above 01 alone leaves multiphoton detunings small, as B4 acknowledges.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** Cycle averaging works away from active replicas here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Eq. B4; paper: B2 and C4
- **Would settle it:** State B4 and the retained level range in the main condition.
- **Summary:** Cycle averaging works away from active replicas here.

### B-03: a high-frequency flux drive can lower the height of

**Claim (verbatim).** "a high-frequency flux drive can lower the height of the average Josephson potential, until it collapses, and revives in an inverted fashion" (p. 2, Fig. 1)

**Internal evidence.** At zero static bias, integrating cos(a sin t) over a cycle yields J0(a). J0(3)≈−.260, giving a reversed first harmonic.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Instantaneous changes alone would not establish this mean. Equation 1 explicitly averages.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** a high-frequency flux drive can lower the height of the average Josephson potential, until it collapses, and revives in an inverted fashion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1; paper: B2 and C4
- **Summary:** At zero static bias, integrating cos(a sin t) over a cycle yields J0(a)

### B-04: the tunneling of Cooper pairs originally mediated by the

**Claim (verbatim).** "the tunneling of Cooper pairs originally mediated by the junctions is destroyed" (p. 2, Fig. 1)

**Internal evidence.** The nearest-neighbor hopping −EJ J0/2 cancels to leading order.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** C12 leaves pair hopping and Fig. 13 retains micromotion corrections.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-26).

**Strongest reading.** The nearest-neighbor hopping −EJ J0/2 cancels to leading order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1; paper: B2 and C4
- **Would settle it:** Distinguish single-pair hopping from total tunneling.
- **Summary:** The nearest-neighbor hopping −EJ J0/2 cancels to leading order.

### B-05: the spectrum becomes gapless

**Claim (verbatim).** "the spectrum becomes gapless" (p. 2, Fig. 1)

**Internal evidence.** The charging ladder has degeneracies at selected charges. For 0≤g≤.5 the lowest gap is 4EC(1−2g), which gives 206 MHz at .25. Here g denotes the fractional offset Ng.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Uncontrolled charge can sample arbitrarily small gaps without making each spectrum gapless. The implementation discussion on p. 3 gives both endpoint spacings explicitly. A gapless envelope over offset charge is consistent with that discussion. The sentence on p. 2 needs this qualifier. The measurement of a zero is assessed separately in D-07.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-26).

**Strongest reading.** The charging ladder has degeneracies at selected charges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1; paper: B2 and C4
- **Would settle it:** Show the resolved gap as a function of charge.
- **Summary:** The charging ladder has degeneracies at selected charges

### B-06: finite transition frequencies and charge insensitivity recover

**Check.** At amplitude 3 the magnitude ratio is about 13.2, restoring a finite gap and reducing dispersion relative to the box. The text already allows incomplete recovery. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** At amplitude 3 the magnitude ratio is about 13.2, restoring a finite gap and reducing dispersion relative to the box.

### B-07: a similar averaging has been analyzed in the context

**Check.** Appendix B maps phase modulation onto an averaged cosine, matching the shunted freezing calculation in mechanism. The linear shunt changes the residual spectrum, consistent with the limited analogy. [C-034] Floquet freezing suppresses the Josephson nonlinearity in a shunted device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Appendix B maps phase modulation onto an averaged cosine, matching the shunted freezing calculation in mechanism.

### B-08: As such, tuning the static flux θdc can select

**Claim (verbatim).** "As such, tuning the static flux θdc can select the photon parity of the allowed processes" (p. 8, Eq. B3)

**Internal evidence.** Bias controls cos and sin prefactors separately. At zero bias the time trace repeats after half a cycle.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** In B3 the odd waveform should begin with −a sin(dc) sin(t) inside the cosine expansion, not a cosine quadrature. The parity statement survives.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** As such, tuning the static flux θdc can select the photon parity of the allowed processes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8, Eq. B3; paper: B2 and C4
- **Summary:** Bias controls cos and sin prefactors separately

### B-09: a high-frequency drive can average it by a factor

**Claim (verbatim).** "a high-frequency drive can average it by a factor J0 (θac ) which will go to zero regardless of the asymmetry" (p. 9, Eq. B6)

**Internal evidence.** Averaging either displaced arm supplies the same J0 multiplier in B6.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Imbalance changes the static phase and opens oscillating channels, both retained in B5–8. For B7 the odd sine-drive Fourier sector requires sine in time, as in the direct expansion of B5.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** a high-frequency drive can average it by a factor J0 (θac ) which will go to zero regardless of the asymmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9, Eq. B6; paper: B2 and C4
- **Summary:** Averaging either displaced arm supplies the same J0 multiplier in B6.

### B-10: no more selection rules hold, and the charge-driven transmon

**Claim (verbatim).** "no more selection rules hold, and the charge-driven transmon is maximally exposed to multiexcitation resonances" (p. 10, Eq. B13)

**Internal evidence.** Both photon sectors become accessible for generic charge bias.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** At integer charge the combined phase reflection and half-period shift preserves B10, giving generalized parity.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** Both photon sectors become accessible for generic charge bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Eq. B13; paper: B2 and C4
- **Would settle it:** Classify B13 at symmetry charges.
- **Summary:** Both photon sectors become accessible for generic charge bias.

### B-11: every harmonic will collapse at a different drive amplitude

**Claim (verbatim).** "every harmonic will collapse at a different drive amplitude set by J0 (nθac ) = 0" (p. 10, Eq. B12)

**Internal evidence.** A native term cos(mφ+mθ sin t) acquires J0(mθ), so first roots scale inversely with m.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Inductively generated harmonics need their own derivation, as acknowledged. The statement describes the first zero of each leading average.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** every harmonic will collapse at a different drive amplitude set by J0 (nθac ) = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 10, Eq. B12; paper: B2 and C4
- **Summary:** A native term cos(mφ+mθ sin t) acquires J0(mθ), so first roots scale inversely with m.

### B-12: they line-up almost perfectly

**Claim (verbatim).** "they line-up almost perfectly" (p. 17, Fig. 13)

**Internal evidence.** Fig. 13 overlays eight folded branches closely over most of the domain, with a visible central mismatch explicitly identified. The comparison is qualitative at the plotted resolution.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Folding could disguise branch swaps, but the charge fan also tracks.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** they line-up almost perfectly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 17, Fig. 13; paper: B2 and C4
- **Summary:** Fig. 13 overlays eight folded branches closely over most of the domain, with a visible central mismatch explicitly identified.

### B-13: this feature is entirely captured by the second-order correction

**Claim (verbatim).** "this feature is entirely captured by the second-order correction to the averaged Hamiltonian" (p. 17, Eq. C12)

**Internal evidence.** An even second harmonic couples +1 and −1 in first-order degenerate perturbation theory.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis.

**Alternatives.** No residual comparison isolates all higher corrections. At the root the one-period calculation still has small finite-frequency shifts. An 8 MHz replica gap supports the order of the mechanism after normalization.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** An even second harmonic couples +1 and −1 in first-order degenerate perturbation theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17, Eq. C12; paper: B2 and C4; C-030; C-031
- **Would settle it:** Overlay corrected eigenvalues and residuals at several frequencies.
- **Summary:** An even second harmonic couples +1 and −1 in first-order degenerate perturbation theory.

### B-14: we estimate at the collapse EJ2 /h = 17

**Claim (verbatim).** "we estimate at the collapse EJ2 /h = 17 MHz" (p. 17, Eq. C12)

**Internal evidence.** C12 gives 8.11 MHz for the cosine coefficient using Fig. 13 inputs, while the text reports 17 MHz. In units of h the sum is 0.18746 and the prefactor is .103(5.22/8.054)² GHz. Independent midpoint evolution with 512 steps and 25 charge states at the root gives 424.232−416.117=8.115 MHz. The printed plus sign also warrants checking. The leading fast kinetic correction scales as sin²φ, whose second harmonic has negative sign.

**Literature.** [C-030] The fast-drive expansion supplies a hierarchy of corrections. [C-031] The driven double well requires a separate leakage analysis.

**Alternatives.** A factor of two could arise from confusing amplitude with peak-to-peak variation. The charge doublet splitting equals the coefficient in magnitude.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** Equation C12 with the Fig. 13 parameters gives 8.11 MHz for the second harmonic. The reported 17 MHz is about twice this coefficient.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17, Eq. C12; paper: B2 and C4; C-030; C-031
- **Would settle it:** State the coefficient convention and reconcile it with the zone gap.
- **Summary:** Equation C12 with the Fig. 13 parameters gives 8.11 MHz for the second harmonic. The reported 17 MHz is about twice this coefficient.

### B-15: The static theory reproduces exactly the evolution of the

**Claim (verbatim).** "The static theory reproduces exactly the evolution of the Floquet matrix elements with the drive amplitude" (p. 17, Fig. 13)

**Internal evidence.** The two methods track the dominant low-state trend in Fig. 13. Figure 13 is a numerical comparison with no identity proof.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The k=1 curve near the crossing visibly separates and C12 changes the eigenproblem.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** The two methods track the dominant low-state trend in Fig. 13.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17, Fig. 13; paper: B2 and C4
- **Would settle it:** Report the maximum C13 versus C14 residual with grid refinement.
- **Summary:** The two methods track the dominant low-state trend in Fig. 13.

### B-16: the parity of the wavefunctions is also well-defined for

**Claim (verbatim).** "the parity of the wavefunctions is also well-defined for a flux-tunable transmon biased at zero flux, regardless of the SQUID asymmetry" (p. 18, Eq. C15)

**Internal evidence.** Static phase reflection holds at symmetric charge for the unbiased real potential.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** At generic offset reflection maps g to −g. Finite asymmetry in C11 also drives a sine term even at zero dc.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** Static phase reflection holds at symmetric charge for the unbiased real potential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 18, Eq. C15; paper: B2 and C4
- **Would settle it:** Show the symmetry operation including charge and time translation.
- **Summary:** Static phase reflection holds at symmetric charge for the unbiased real potential.

### B-17: the circuit transition frequencies are reduced and charge sensitivity

**Claim (verbatim).** "the circuit transition frequencies are reduced and charge sensitivity is restored" (p. 2, Fig. 1)

**Internal evidence.** The averaged 01 envelope falls and the charge endpoints split by 412 MHz at the zero.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Endpoint splitting derives from the model. It does not require a measured charge trajectory.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-26).

**Strongest reading.** the circuit transition frequencies are reduced and charge sensitivity is restored.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1; paper: B2 and C4
- **Summary:** The averaged 01 envelope falls and the charge endpoints split by 412 MHz at the zero.

### B-18: Their sign change at the collapse point is a

**Check.** Equation 1 maps the two signs at fixed magnitude by translation through π, reversing cosine moments exactly for corresponding eigenbranches. At degeneracy choose corresponding bases. The statement concerns model states. A sign reversal on its own is insufficient for the converse. The test follows directly from the reported observables and equations. No outside result is required.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Equation 1 maps the two signs at fixed magnitude by translation through π, reversing cosine moments exactly for corresponding eigenbranches.

### B-19: the averaging theorem applies and one can recast the

**Claim (verbatim).** "the averaging theorem applies and one can recast the effects of the drive into a renormalization of the Josephson energy only" (p. 8, Eq. B4)

**Internal evidence.** The off-resonant inequalities justify a leading secular term.

**Literature.** References 56 are background here. Their contents are unverified. The judgement uses the internal test.

**Alternatives.** Second-order phases accumulate even at small coupling to detuning ratio. Fig. 13 shows the residual.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** The off-resonant inequalities justify a leading secular term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Eq. B4; paper: B2 and C4
- **Would settle it:** Specify approximation order and observation time.
- **Summary:** The off-resonant inequalities justify a leading secular term.

### B-20: a gap in the Floquet spectrum between the first

**Claim (verbatim).** "a gap in the Floquet spectrum between the first and second levels at the collapse when Ng = 0, while the static theory predicts a degeneracy" (p. 17, Fig. 13)

**Internal evidence.** Near the root the Ng=0 excited doublet can mix through two charge steps. Independent evolution gives 424.2327−416.1171≈8.116 MHz at the first zero in Fig. 13 units.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The leading box doublet has exactly equal diagonal energies.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-26).

**Strongest reading.** a gap in the Floquet spectrum between the first and second levels at the collapse when Ng = 0, while the static theory predicts a degeneracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 17, Fig. 13; paper: B2 and C4
- **Summary:** Near the root the Ng=0 excited doublet can mix through two charge steps

### B-21: they change sign at the collapse point, and their

**Claim (verbatim).** "they change sign at the collapse point, and their ordering flips" (p. 17, Fig. 13)

**Internal evidence.** The two lowest cosine traces reverse order.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** Excited states can change sign earlier. In Fig. 13 the purple curve crosses before the red one, as expected for a state with nodes.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** The two lowest cosine traces reverse order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17, Fig. 13; paper: B2 and C4
- **Would settle it:** Tabulate branch-specific roots.
- **Summary:** The two lowest cosine traces reverse order.

### B-22: the dressed levels 0 and 1 are either degenerate

**Claim (verbatim).** "the dressed levels 0 and 1 are either degenerate when Ng = 0.5, or spaced by ∼ 4EC" (p. 3, Fig. 2)

**Internal evidence.** The leading endpoint estimates follow from 4EC(N−g)². Fig. 2 resolves the near-contact and about .4 GHz at integer charge.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** At half charge the computed residual at the nominal root is about 7 kHz, below this panel’s resolution. Exact degeneracy is an averaged-model statement.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-26).

**Strongest reading.** the dressed levels 0 and 1 are either degenerate when Ng = 0.5, or spaced by ∼ 4EC.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2; paper: B2 and C4
- **Summary:** The leading endpoint estimates follow from 4EC(N−g)²

### B-23: placing the circuit away from any protected regime

**Claim (verbatim).** "placing the circuit away from any protected regime" (p. 17, Eq. C12)

**Internal evidence.** The estimated term is smaller than EC even using 17/103=.165. A deep barrier in charging units is absent. Protection here refers to a deep pair-dominated phase well.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** This concerns protection through pair hopping only.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** placing the circuit away from any protected regime.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 17, Eq. C12; paper: B2 and C4
- **Summary:** The estimated term is smaller than EC even using 17/103=.165

### B-24: It is however closed at the collapse

**Claim (verbatim).** "It is however closed at the collapse" (p. 18, Eq. C17)

**Internal evidence.** C17b vanishes with J0 at leading order.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** The displacement term survives because J1 is finite.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** It is however closed at the collapse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 18, Eq. C17; paper: B2 and C4
- **Summary:** C17b vanishes with J0 at leading order.

### B-25: We will neglect it in the rest of the

**Claim (verbatim).** "We will neglect it in the rest of the analysis" (p. 19, Eq. C17)

**Internal evidence.** C17 gives a small coefficient ratio .0216×.432/(4×.519)=.0045 for the displayed channels.

**Literature.** The test follows directly from the reported observables and equations. No outside result is required.

**Alternatives.** This truncation concerns fluctuation operators. D5 separately retains the large coherent response.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** We will neglect it in the rest of the analysis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 19, Eq. C17; paper: B2 and C4
- **Summary:** C17 gives a small coefficient ratio .0216×.432/(4×.519)=.0045 for the displayed channels.

### B-26: the acceleration averaged over a drive period is zero

**Check.** Integration of the acceleration over one period is the change in velocity, zero for a differentiable periodic trajectory. The effective quadratic correction can survive this cancellation. References 35 36 are background here. Their contents are unverified. The judgement uses the internal test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Integration of the acceleration over one period is the change in velocity, zero for a differentiable periodic trajectory.

### B-27: this transmon-parity protection is rather weak as it does

**Claim (verbatim).** "this transmon-parity protection is rather weak as it does not hold for states near and above the top of the well" (p. 8, Fig. 7)

**Internal evidence.** The intermediate bands of Fig. 7 show appreciable couplings in both parity patterns for charge-averaged states.

**Literature.** [C-024] Independent parity holds for the ideal symmetric interaction. [C-029] Additional modes can reopen leakage channels in nonlinear designs.

**Alternatives.** Exact reflection at zero offset remains a special case.

**Standard practice.** Retain the drive and charge conventions when checking the limiting Hamiltonian. (P-17, P-24, P-32, P-15).

**Strongest reading.** this transmon-parity protection is rather weak as it does not hold for states near and above the top of the well.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 7; paper: B2 and C4; C-024; C-029
- **Summary:** The intermediate bands of Fig. 7 show appreciable couplings in both parity patterns for charge-averaged states.

### B-28: it can also be understood as mediating the tunneling

**Check.** Writing cos(2φ) as half the sum of the two charge-translation operators shifts the island by two pairs. This operator identity alone implies no protection. References 49 51 53 62 are background here. Their contents are unverified. The judgement uses the internal test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Writing cos(2φ) as half the sum of the two charge-translation operators shifts the island by two pairs.

## Group B summary

- Verdicts: 18 Supported, 9 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-14, B-15
- Registry changes made in this phase: none
