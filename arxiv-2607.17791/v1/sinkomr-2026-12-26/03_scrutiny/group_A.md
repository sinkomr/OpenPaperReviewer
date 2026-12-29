# Group A: Model

### A-01: A QPH model linking Q to power

**Claim (verbatim).** "By modifying the Rothwarf-Taylor equations, we establish a macroscopic quasiparticle heating (QPH) model that directly links the quality factor to the microwave readout power." (Abstract; Eqs.3-8)

**Internal evidence.** Re-derived: steady state of Eqs.3-4 gives R(n^2 - n_th^2) = 2 tau_l Gamma_r/tau_pb (Eq.5). With Qc/Qr = u + a and P_qp = 2 u Pr/((u+a)^2 + 4w^2), Eq.5 becomes (u^2 - uth^2)((u+a)^2 + 4w^2) = u gamma, which expands to Eqs.7 and 8.

**Literature.** Eq.7 is the quartic of Eqs.68 and 73 of Thomas et al. [C-001], which derives it from the same equations. The Abstract's 'we establish' should be read with that earlier work in view (see D-04); the paper cites it for the analytical treatment.

**Alternatives.** Not a question of alternative mechanisms: the claim is that such a model is written down.

**Standard practice.** A constant generation efficiency eta and recombination coefficient are standard effective-model assumptions [C-002].

**Strongest reading.** The model is correctly derived under its assumptions. Whether it describes this device is judged in groups C and D.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs.3-8; C-001
- **Summary:** The algebra checks: Eqs.5-8 follow from the stated assumptions, and Eq.7 equals Eq.73 of the cited 2020 work.

### A-02: Unique physical root

**Check.** For u above uth the left side of (u^2-uth^2)((u+a)^2+4w^2)/u rises monotonically, so there is one root.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** For u above uth the left side of (u^2-uth^2)((u+a)^2+4w^2)/u rises monotonically, so there is one root.

### A-03: Cube-root scaling of u

**Check.** Eq.7 gives u^4 = gamma u for u much larger than a and uth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq.7 gives u^4 = gamma u for u much larger than a and uth.

### A-04: Sign of the Qi exponent

**Claim (verbatim).** "all curves collapse onto a universal scaling u ∝ γ 1/3 (equivalently Qi ∝ Pr^1/3)" (Sec.2, p.5)

**Internal evidence.** Qi/Qc = 1/u at large Qother, and u ∝ Pr^(1/3), so Qi ∝ Pr^(-1/3). Fig.1b shows Qi/Qc falling with gamma. The text has the opposite sign.

**Literature.** Thomas et al. Eq.80 [C-001] has log Qi with slope -1/30 per dBm, that is Qi ∝ Pr^(-1/3).

**Alternatives.** None needed: algebra.

**Standard practice.** Text should match the figure (P-8).

**Strongest reading.** The scaling holds with exponent -1/3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq.7, Fig.1b
- **Would settle it:** Correct the exponent.
- **Summary:** Qi/Qc falls as power rises: Qi scales as Pr to the power -1/3, not +1/3.

### A-05: Crossover moves with temperature

**Check.** Fig.1 shows the higher-uth curves leaving their plateaus at larger gamma.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig.1 shows the higher-uth curves leaving their plateaus at larger gamma.

### A-06: Model predicts an oval locus

**Check.** Re-solving Eq.8 gives loci taller than wide at high power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Re-solving Eq.8 gives loci taller than wide at high power.

### A-07: "Elastic" scattering

**Claim (verbatim).** "pair-breaking phonons are generated from the microwave readout signal with power Pr via quasiparticle-phonon elastic scattering [15]" (Sec.2, p.3)

**Internal evidence.** Asserted in one sentence. Eq.6 does not depend on the wording.

**Literature.** Guruswamy et al. [C-002] describe the down-conversion by inelastic scattering; Goldie and Withington [C-005] describe quasiparticle scattering with emission or absorption of phonons.

**Alternatives.** None.

**Standard practice.** Wording should name the physical process.

**Strongest reading.** Readout power reaches phonons through inelastic scattering and recombination.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-005
- **Would settle it:** Replace 'elastic' with 'inelastic'.
- **Summary:** An elastic collision cannot emit a phonon; the cited literature describes inelastic scattering.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06
- Registry changes made in this phase: none
