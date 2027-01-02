# Group A: Concept and selection rules

### A-01: No direct two-terminal flux-charge element

**Check.** Standard circuit theory: a capacitive branch energy depends on charge, an inductive one on flux. The review [C-002] treats only these branch types and the junction; it does not state the negative explicitly, so it supports this in part.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; C-002
- **Summary:** Capacitors and inductors are single-variable elements; no linear two-terminal element mixes the two.

### A-02: Gate modulation gives a flux-charge term

**Check.** Recomputed: U = -EJ(VG) cos phi; with VG = VG0 + dV cos(2 pi f t), dU = -(dEJ/dVG) dV cos phi cos(2 pi f t). Writing dQ = CG dV and gFC = -(2e/(hbar CG)) dEJ/dVG gives hbar gFC (dQ/2e) cos phi, which is Eq. (1). Ref. [24] proposes the same coupling [C-001]. The expression assumes a low-transmission junction, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-001
- **Summary:** First-order expansion of -EJ(V) cos phi gives the stated term.

### A-03: Coupling constant set by gate sensitivity of EJ

**Check.** Follows from A-02. The paper never quotes a value of gFC or a measured coupling rate; see D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Algebraic consequence of Eq. (1).

### A-04: Unavailable in conventional circuits

**Check.** Consistent with [C-001], which states that usual capacitive or inductive interactions couple the same quadrature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-002; C-001
- **Summary:** Linear capacitive and inductive couplings connect like quadratures; the proposal in [24] needs a gated junction.

### A-05: Parity forbids capacitive 0-2 drive at half flux

**Check.** Checked by diagonalizing the Eq. (2) Hamiltonian (EC/h 0.883, EL/h 0.999 GHz, EJ/h 3.22 GHz): |<2|n|0>| = 0.000 and |<2|cos phi|0>| = 0.65 at half flux, matching Fig. 1e. The same rule is established for fluxonium [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e-g
- **Summary:** At half flux n is odd and cos phi is even about the symmetry point.

### A-06: Demonstration of a flux-charge coupling

**Claim (verbatim).** "we demonstrate a flux-charge coupling by harnessing a voltage-tunable Josephson junction with parametrically modulated critical current" (Abstract)

**Internal evidence.** Gate-line excitation drives 0-2 at half flux (Fig. 2c, 3c, 4b); drive-line excitation does not (Fig. 2b, 3f, 4a).

**Literature.** The mechanism was proposed in [24] [C-001]. Ac gate modulation of EJ in hybrid qubits had also been analysed numerically for two-qubit gates [C-005]. Gate-line spectroscopy drive of a gate-tunable fluxonium is reported in [C-003], without a selection-rule test.

**Alternatives.** Stray capacitive coupling and ac flux from the gate line are both odd-parity drives and cannot produce the half-flux line. "Flux-charge coupling" here means a classical gate voltage multiplying cos phi (a parametric drive of EJ); the paper says the charge variable is classical.

**Standard practice.** The null control (drive line) is present (P-6).

**Strongest reading.** A classical gate voltage drives the fluxonium through the cos phi operator. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c,d, 3c, 4b; C-001
- **Summary:** A gate-line drive produces a transition that only an even-parity operator can drive.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05, A-06
- Registry changes made in this phase: none
