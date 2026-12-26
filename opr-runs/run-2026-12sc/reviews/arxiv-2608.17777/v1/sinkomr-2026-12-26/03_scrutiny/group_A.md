# Scrutiny, group A: Thermal framework

### A-01: Framework for absolute entropy and specific heat

**Claim (verbatim).** "We develop a quantitative analysis framework for a.c. elastocaloric effect measurements that enable the reconstruction of the absolute entropy and hence specific heat across complex phase diagrams." (Abstract)

**Internal evidence.** The chain is shown: k(T) (Fig. 5b), Fermi-liquid fit (Fig. 5c), frequency mapping (Fig. 7), integration (Fig. 9), derivative (Fig. 10). What the elastocaloric data supply is s(ε,T) - s(0,T). The absolute s(0,T) comes from Eq. 13: γ, β and a separate dilution-fridge c(T) on another piece of the batch, neither shown nor tabulated (p. 5). The scale comes from the Fermi-liquid fit, which needs ∂s11^-1/∂T; Eq. 11 is said to have two unknowns (n, γ1) and the value of the third constant is not given.

**Literature.** Ref. [12] gives the constant (s11,2 = 1.526e-7 GPa^-1 K^-2) and used the same calibration route [C-001].

**Alternatives.** Agreement of Fig. 9 with Ref. [12] at 4 to 4.5 K (entropy rise to the maximum about 19 % in both) is what a shared calibration gives, so it does not test the absolute scale independently. A partial test is available. The jump at -0.19 % is built from the strain integral, and its ce/cn peak (1.66) stays close to the zero-strain input (1.70); a scale wrong by a factor near 2 would move it far from that. This assumes the jump barely changes from 0 to -0.19 %, as Ref. [21] reports [C-002]; it is not a thermodynamic identity.

**Standard practice.** P-3, P-4, P-19: constants and the zero-strain input should be stated. No error budget is given (P-2).

**Strongest reading.** For Sr2RuO4, with γ, β, c(0,T) and the elastic constant taken from independent work, the method yields an entropy surface whose strain dependence is internally consistent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C-D, Eqs. 11-13; C-001
- **Would settle it:** Publish c(0,T), γ, β, ∂s11^-1/∂T and an error budget, and reproduce Fig. 9 from Fig. 4 by Eq. 2.
- **Summary:** Reconstructs strain-induced changes well; the absolute level comes from outside calorimetry, elastic constants and a calibration that cannot be reproduced from the figures.

### A-02: 10 Hz lies in the strong-coupling regime

**Check.** From Eq. 1, A = T10/T613 ≈ 0.054 (Fig. 7a inset) gives (613/f1)^2 ≈ 9.7, f1 ≈ 190 Hz; at 10 Hz the factor sqrt(1+(f/f1)^2) is 1.001. This assumes the single-pole model; no frequency sweep is shown (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III A
- **Summary:** The ratio of 10 Hz to 613 Hz signals implies a corner near 200 Hz, so 10 Hz corrections are below 1 %.

### A-03: Characteristic frequency of order 100 Hz

**Check.** The ratio in Fig. 7a implies about 190 Hz (see A-02). No frequency sweep is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II B
- **Summary:** Consistent with the value implied by the two-frequency ratio.

### A-04: Quasi-adiabatic systematics in the model

**Check.** Straquadine et al. model exactly this [C-003]. The simulation behind the orange curve of Fig. 3 gives no parameters, so its frequencies (ω/ω1 ≈ 10 and 300) cannot be reproduced; that is a disclosure gap, not a fault of the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Summary:** A known finite-thermal-length effect, described in the cited modelling work.

### A-05: Corner frequency shifts by a factor of two

**Check.** No data show ω1 at or away from a transition. A(T) in Fig. 7a varies only from 0.051 to 0.059, and local changes are absorbed in B, which the paper does not convert into ω1. Would be settled by frequency sweeps on both sides of a transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B
- **Would settle it:** Frequency sweeps at strains on both sides of a transition.
- **Summary:** No frequency sweep or table of ω1 is shown.

### A-06: Thermal link set by epoxy, nearly strain independent

**Check.** The curves of Fig. 5b coincide to about 3 to 4 % from 0.5 to 4 K. The statement that epoxy conducts ten times less than the sample rests on an estimate that is not shown, but the data carry the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 5b
- **Summary:** Fig. 5b shows k(T) curves at seven strains agreeing to a few per cent.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
