# Group A: Model, theory and circuit mapping

### A-01: Loss-driven transition with real-line-gap closing

**Claim (verbatim).** "Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition accompanied by closure and reopening of the real line gap." (Abstract; p. 2)

**Internal evidence.** The main text gives the boundary: Hermitian lambda_c = sqrt(2), and for lambda > sqrt(2) a transition at gamma_bar_c = 2 sqrt(lambda^2 - 2), with gap closing at Gamma; Fig. 1b plots q_xy over (lambda, gamma_bar). The band spectra, Wilson-loop numerics and spectra are in SM S2-S3, not supplied. The curve in Fig. 1b starts at lambda ~ 1.4 and rises, consistent with the formula.

**Literature.** [61] (opened, C-002) treats the same eight-site square-octagon model, states that on-site loss on the b, c, f, g sublattices "can drive a quantum phase transition from normal insulators to QQIs, even when the system is topologically-trivial in the Hermitian limit", gives the Hermitian boundary at t = sqrt(2) and, for t = 3, a loss-induced quadrupole phase for gamma above about 6, where the formula here gives 2 sqrt(9 - 2) = 5.29 (the difference is within what a coarse plot reading allows). [59] is the stated source; its record matches and its abstract (read in Phase 7, C-001) says that by introducing external losses "the trivial lattices can also give rise to nontrivial quadrupole topology"; its full text was not opened.

**Alternatives.** None apply to a model statement; the risk is a numerical error in the SM, which cannot be checked here.

**Standard practice.** Nested Wilson loops with biorthogonal bases are the accepted index for non-Hermitian quadrupole phases. The paper states the symmetry and gap requirements for quantization.

**Strongest reading.** For the model of Eq. (1) there is a loss-driven change of q_xy from 0 to 1 at gamma_bar_c with real-line-gap closing at Gamma, as in earlier theory. This is theory, not an observation in the circuit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1b; C-002
- **Summary:** The model transition is stated with a closed-form boundary and agrees with an earlier paper on the same model; the SM numerics were not seen.

### A-02: Threshold value at lambda = 10

**Check.** 2 sqrt(10^2 - 2) = 2 sqrt(98) = 19.80, as printed (19.8). It rests on the formula in A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value follows from the paper's own formula.

### A-03: Independent tuning of hopping ratio and loss

**Check.** The loss enters as J_R = P_in/R, a real admittance added only on b, c, f, g; with J(omega_c) mapped as in Eq. (2), i*omega_c*C1*(-i*gamma_bar) = omega_c*C1*gamma_bar = 1/R, so gamma_bar = 1/(omega_c R C1) as printed. C1 and C2 set lambda and are not changed by R. The mapping is stated to hold at omega_c only. The matching conditions (SM S4) were not supplied, and the resistors add board pads and traces that the model does not contain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The algebra for gamma_bar and the independence of R and C hold at the design frequency; the SM matching conditions were not seen.

### A-04: Impedance from the inverse admittance matrix and modal weights

**Check.** [66] (opened, C-004) gives the circuit Green's function, the grounded Laplacian J and the impedance as a sum over admittance eigenmodes weighted by inverse eigenvalue, which is the Hermitian form of Eq. (3). The biorthogonal form used for non-Hermitian J cites [75], which was opened in Phase 7 (C-007): it writes the response function as a sum over modes with right and left eigenvectors, a biorthogonal form, but for a mechanical system, not a circuit. The second half, "connecting the predicted topology to observable corner responses", is the paper's interpretation, judged in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The impedance-from-Green's-function method is the standard one in [66]; [75] gives the biorthogonal response form for a mechanical system.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: none
