# Phase 3: Group C, Geometric model and simulations

### C-01: Weak-confinement probabilities

**Check.** Re-derived; a noise-free Monte Carlo (4 million starts) gives 0.681.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 10-12
- **Summary:** Derivation and an independent Monte Carlo give P_R = 1 − 1/π = 0.682.

### C-02: Linear fall and critical confinement

**Check.** Monte Carlo gives 0.554 at C = 1.4 and 0.491 at C = 1.6, matching 1 − C/π. Eq. 13 has misplaced brackets but Eq. 14 is correct. Related geometry appears in [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2-3, 13-14; C-002
- **Summary:** P_R = 1 − C/π and C = π/2 reproduce exactly.

### C-03: Strong confinement

**Check.** Eq. 15 and the Monte Carlo agree to 3e-4; P_R = 0.355 at C = 2.5, 0.396 at C = 10, 0.461 at C = 100.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 15
- **Summary:** Eq. 15 agrees with Monte Carlo from C = 2 to 100.

### C-04: Simulations reproduce the transition

**Check.** Re-implemented (N = 10^5, v0 = 25, R0 = 45, Dr = 0.02, ε = 5): P_R = 0.81, 0.69, 0.43, 0.39 at C = 0.4, 0.8, 1.6, 3.6, in line with Fig. 4b (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Eq. 9
- **Summary:** A re-implementation from Eq. 9 reproduces the curve.

### C-05: Noise does not remove reversal

**Check.** Fig. 4b and the re-implementation show the reversal with noise. Only one Dr is shown; the statement is about the experimental value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Holds at the one noise level simulated, Dr = 0.02 s⁻¹.

### C-06: Analytical angle distribution

**Check.** Eq. 4 is normalised and gives a positive share 0.682. Fig. 6a shows close overlap at C = 0.8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** Visual agreement holds, after a stated 0.94 rescaling.

### C-07: Simulation inputs from experiment

**Check.** v0 = 25 µm/s is 11% below the stated 28 ± 1 µm/s; speed enters mainly through R0, which is set separately, so results are little affected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: pp.3, 5
- **Would settle it:** State why 25 was used.
- **Summary:** The measured mean speed is 28 ± 1 µm/s, not 25.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
