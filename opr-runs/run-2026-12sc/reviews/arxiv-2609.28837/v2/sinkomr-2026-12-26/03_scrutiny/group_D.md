# Group D: quantum fluctuations

### D-01: quantum fluctuations suppress superconductivity everywhere

**Claim (verbatim).** "instead pointing to quantum fluctuations that suppress superconductivity throughout the superconducting phase" (Abstract)

**Internal evidence.** The argument is by exclusion of one classical model (C-04). No calculation with charging or dissipation, no variation of EC, and no quantity that distinguishes quantum fluctuations is reported. The body calls it a hypothesis; the abstract states it as what the results point to.

**Estimate with the paper's numbers (this review).** Self-charging array, E0 = 8EC = 1.60 K, harmonic approximation at T = 0: ωk² = E0 EJ γk/ħ², γk = 4 − 2cos kx − 2cos ky. The bond phase variance is ⟨δ²⟩ = √(E0/EJ)·⟨√γk⟩/4 = 0.48 √(E0/EJ), and the stiffness is reduced by exp(−⟨δ²⟩/2). This gives 7% at EJ/kB = 18.6 K, 9% at 10 K, 16% at 3 K and 26% at 1 K. Screening by the 2DEG and dissipation would reduce these further. The data at peak density require roughly a factor of two at 1.2 K (C-02; EJ(1.2 K) ≈ 9 K from Eqs. 1–3, data 4.1 K for b = 200 nm). The small size holds at high stiffness only: the same formula gives about 50% at EJ/kB = 0.2 K, where EJ ≈ EC and the harmonic approximation itself fails, so quantum fluctuations are expected by standard theory near depletion.

**Literature.** Array models put the zero-temperature superconductor–insulator transition near EJ/EC ~ 1 [C-002]; here EJ/EC is up to about 90. A similar InAs/Al array was reported to have a charging energy of about 150 µeV (1.7 K), comparable to EJ near the transition [C-008]; even if that were the e²/2C energy, eight times the value here, the harmonic reduction at EJ/kB = 18.6 K would be about 19%, not a factor of two. Quantum phase fluctuations have been invoked for proximity arrays with a metallic weak link [C-006, C-011], with a different mechanism that the paper neither computes nor tests.

**Alternatives.** Single-junction EJ(T) (C-02); gate-dependent γB (B-08); disorder.

**Authors' best reply.** The body words this as a hypothesis ("We hypothesize", p. 9) and says the results "suggest" that fluctuations "may suppress" (p. 13), and such fluctuations are expected near the transition. The abstract drops "may", and the claim is "throughout the superconducting phase", including the high-density end where the estimate is small. No narrower statement about quantum fluctuations rests on the paper's own measurements.

**Standard practice.** P-10, P-16: a tier-3 attribution needs a prediction that is then tested.

**Strongest reading.** Something beyond the classical XY model with short-junction EJ(T) lowers the stiffness; quantum fluctuations are one untested candidate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 9, Methods (charging energy), Table 1; C-002; C-008
- **Would settle it:** Arrays differing only in EC or shunt dissipation, or a model with the measured parameters that reproduces ρs(T).
- **Summary:** Inferred by excluding one junction model; with the paper's EC the standard-array effect is far too small at high density, and nothing isolates quantum fluctuations.

### D-02: depletion reduces dissipation and destroys order

**Claim (verbatim).** "Depleting the carrier density below Vg,peak decreases σN , which reduces both EJ0 and the strength of dissipation, ultimately destroying phase order." (p. 10)

**Internal evidence.** Gate voltage changes EJ, dissipation, density uniformity and interface coupling together; dissipation is never varied alone.

**Literature.** Dissipative-transition theory [9–12] motivates the idea; not opened in this review.

**Alternatives.** EJ collapse with density depletion alone ends phase order.

**Standard practice.** P-7.

**Strongest reading.** Depletion lowers σN and ρs0 and ends phase order; the role of dissipation is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** An independently tunable shunt or screening plane.
- **Summary:** No measurement isolates dissipation.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
