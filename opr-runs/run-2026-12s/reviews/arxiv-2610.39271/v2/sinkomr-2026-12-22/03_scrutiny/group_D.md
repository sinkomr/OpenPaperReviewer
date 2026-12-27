# Scrutiny, group D: Cooperativity, outlook and citations

### D-01: Thousand-fold cooperativity

**Claim (verbatim).** "leading to around a thousand-fold improvement in the SiV ground-state cooperativity" (p. 4; restated p. 5)

**Internal evidence.** The text defines C_GS = 4g²/γ_GS Γ_m. SI J: at equal length the single-phonon strain is enhanced about six-fold and Q about thirty-fold; 6² × 30 ≈ 1.1e3. But Γ_m = Ω_m/Q_m and Ω_m also rises: SI J's 50-fold strain ratio falling to 6 implies a frequency ratio of about (50/6)² ≈ 70, so Γ_m changes by only about 30/70 and C by about 36 × 0.4 ≈ 15 (about 22 with a direct cantilever frequency estimate of 15 kHz). The product 10³ applies to C/n_th (thermal decoherence rate k_B T/ħQ). It also holds γ_GS fixed, although static strain raises Δ_GS and the phonon-limited rate (D-02). The measured clamp g rises only about 3.5-fold with stress (C-03).

**Literature.** Δ_GS growth with strain and the Δ³ dependence of the phonon rate are in Ref. [10] [C-001].

**Alternatives.** The reference could be meant as C_q; the text says cooperativity and writes Γ_m.

**Standard practice.** The baseline device and the figure of merit must be stated.

**Strongest reading.** The calculated figure g²Q improves by about 10³ over an equal-length cantilever; the gain in ground-state cooperativity as defined is much smaller or undetermined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI J, p. 4 definition of C; C-001
- **Would settle it:** State the baseline and figure of merit, and include γ_GS(ε).
- **Summary:** It follows for g²Q versus an equal-length cantilever at fixed γ, not for C = 4g²/γΓm as defined.

### D-02: C_GS about 100

**Claim (verbatim).** "reaching CGS = 4g²GS /γGS Γm ∼ 100" (p. 4)

**Internal evidence.** With g/2π = 3.3 kHz and Γ_m = 2π × 810 kHz / 26e6 = 0.196 s^-1, C = 100 needs γ_GS = 8.8e7 s^-1 (γ/2π ≈ 14 MHz). Estimate from Ref. [10]'s Hamiltonian scaled by 0.356 (uniaxial [110], Poisson 0.1, bulk phonons, 4 K, zero-strain matrix element): at strain 2.3e-4, Δ_GS = 109 or 239 GHz and C ≈ 140 or 20; at 3.8e-4, Δ_GS = 170 or 390 GHz and C ≈ 50 or 5, by orientation. Static-strain mixing lowers the matrix element, raising these by up to about two.

**Literature.** Phonon-limited orbital relaxation rising with splitting is described in Ref. [10] [C-001].

**Alternatives.** A thin beam could modify the phonon density of states; at these frequencies the wavelength is below the thickness, so bulk is a fair estimate.

**Standard practice.** γ_GS and Δ_GS at the operating point are needed (P-14).

**Strongest reading.** C > 1 is plausible for SiVs with small splitting; the value 100 is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Measured orbital T1 of the coupled SiVs at the operating strain.
- **Summary:** γ_GS is never stated, and the paper's model lets C vary from a few to hundreds.

### D-03: Coupling and coherence together

**Claim (verbatim).** "This allows us to enhance SiV-mechanical coupling and the mechanical coherence simultaneously" (Abstract)

**Internal evidence.** Clamp g rises with stress (Fig. 3b) and Q rises from about 3e6 to 26e6 (Fig. F.1). Here coherence means mechanical Q, not SiV coherence.

**Literature.** Consistent with dilution theory [C-004].

**Alternatives.** Fig. F.1 and Fig. 3b need not be the same devices; the paper does not say.

**Standard practice.** A table per device would help.

**Strongest reading.** Tension raises both the clamp coupling and the mechanical Q.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. F.1
- **Summary:** Both clamp coupling and Q rise with stress.

### D-04: Quantum cooperativity 1e-3

**Claim (verbatim).** "the orbital quantum cooperativity CGS,q = CGS /nth is only 10⁻³ at 4 K in this work" (p. 5)

**Internal evidence.** n_th = k_B T/ħΩ = 1.0e5 at 4 K and 810 kHz; 100/1e5 = 1e-3.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Inherits D-02.

**Strongest reading.** Order of magnitude uncertain by the uncertainty of C_GS.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 5
- **Would settle it:** As D-02.
- **Summary:** n_th ≈ 1e5 is right, but C_GS is not established.

### D-05: Clamp design for spin coupling

**Claim (verbatim).** "alternative clamp geometries can spatially separate static and dynamical strain, preserving strong spin–strain sensitivity while enhancing spin–phonon coupling to gspin /2π ∼ 1 kHz" (p. 5; SI I)

**Internal evidence.** Fig. I.1 simulates a 100 nm thick, 1 GPa cross-clamp beam and reports 1.5 kHz. SI I calls it the current device geometry, but the measured strings are 217 nm thick at up to about 0.4 GPa. Susceptibilities, depth and mesh are not stated.

**Literature.** Not checked.

**Alternatives.** Not applicable.

**Standard practice.** A simulation claim needs its inputs.

**Strongest reading.** Simulation suggests kHz-scale spin coupling for a thinner, higher-stress design.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI I, Fig. I.1
- **Would settle it:** Simulation inputs and a convergence test, with the built geometry.
- **Summary:** A simulation of a different geometry; its inputs are not given.

### D-06: Spin cooperativity 1e5

**Claim (verbatim).** "we believe that spinphonon cooperativities of Cspin,q ∼ 10⁵ can be achieved with similar device geometries" (p. 5; SI I)

**Internal evidence.** SI I assumes Q_int = 1e8 at 100 mK with Γ_th = 1.25 s^-1 (implying D_Q ≈ 105) and gets 3e5. The main text instead says "operating the system at 10 mK" (p. 5). Its steps (1e-3 × 1e4 × 1e5) multiply to 1e6, not 1e5.

**Literature.** Fig. 3e of Ref. [9] shows Q_int of about 6e6-1.2e7 at 100 mK and about 5e7 near 12 mK (read, ±50 %) [C-002]. T2 = 1 ms is below the 13 ms of Ref. [27] [C-007].

**Alternatives.** At 100 mK with Q_int = 1e7 and D_Q = 30-105 the formula gives about 8e3-3e4. At 10 mK with Q_int = 5e7 and D_Q = 30 it gives about 4e5 (Γ_th = k_B T/ħQ = 0.87 s^-1).

**Standard practice.** Inputs should match measured values at the stated temperature.

**Strongest reading.** 1e5 is a projection for about 10 mK, for the simulated clamp design (D-05), if implanted strings keep pristine Q_int there; at 100 mK it is not supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI I; C-002
- **Would settle it:** Q_int of implanted strings near 10 mK and one consistent set of inputs.
- **Summary:** Reachable on paper near 10 mK; the SI estimate's Q_int at 100 mK is about ten times what Ref. [9] shows there.

### D-07: Pristine Q_int beyond 1e9

**Claim (verbatim).** "the previously demonstrated material quality factor beyond 10⁹ at 10 mK of pristine diamond remains to be validated" (p. 5)

**Internal evidence.** The sentence says 'previously demonstrated' 1e9.

**Literature.** Ref. [9] states 'intrinsic material quality factors beyond 10^8'; its best device is quoted at about 6e8 and bounded conservatively at >1e8, and 1e9 appears as a projection to 1 mK [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Q_int beyond 1e8 has been reported; total Q beyond 1e10.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Correct the exponent or cite the measurement.
- **Summary:** Ref. [9] reports intrinsic quality factors beyond 1e8, not 1e9.

### D-08: Pathway to seconds-long coherence

**Claim (verbatim).** "our work opens a pathway towards seconds-long coherence hybrid quantum systems utilizing point defects in diamond nanomechanics" (Abstract)

**Internal evidence.** Phrased as a pathway. The paper itself says implanted devices remain to be validated below 4 K.

**Literature.** Ref. [9] reports coherence times of order 10 s at millikelvin [C-002].

**Alternatives.** Implantation damage could limit it (A-04).

**Standard practice.** Not applicable.

**Strongest reading.** A route exists on the mechanical side; it is not demonstrated with SiVs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Ref. [9] shows seconds-scale mechanical coherence in unimplanted devices; this is a forward-looking statement.

### D-09: Citation for color centers in acoustic devices

**Claim (verbatim).** "Monolithic integration of solid-state color centers with quantum acoustic devices [19] offers a promising approach" (p. 3-4)

**Internal evidence.** The sentence concerns solid-state color centers.

**Literature.** Ref. [19]'s abstract describes a qubit encoded in the motion of a single trapped calcium ion [C-006].

**Alternatives.** Probably a numbering slip; the later use of [19] for trapped ions is apt.

**Standard practice.** Not applicable.

**Strongest reading.** The cited work does not concern color centers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite a color-center acoustic-device paper.
- **Summary:** Ref. [19] is a trapped-ion oscillator experiment.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
