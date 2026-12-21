# Group A: Framing and general framework

### A-01: Established mechanisms give integer or rational values

**Check.** The sentence summarises standard results: integer Hall conductance from edge channels and the Chern number, fractional values from many-body states, and it is worded cautiously ("no obvious route"). The records of the references cited for it match (Phase 1); none was opened, because nothing in the review turns on them. No finding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A cautious summary of textbook quantum Hall physics; cited records exist, their content was not re-read.

### A-02: A fundamentally different mechanism is required

**Claim (verbatim).** "A fundamentally different mechanism is therefore required to extend quantization beyond the rational numbers." (Introduction, p. 2)

**Internal evidence.** Asserted as a consequence of A-01. The paper does not say what a "quantized response" with an irrational value would be, or how one would tell it from a rational value nearby. Its conclusion leaves exactly that point open: "Whether such asymptotic responses constitute a distinct form of quantization remains an open question" (p. 9). The mechanism the paper then uses is the classical combination of rational-valued elements by Kirchhoff's laws, which at any finite size gives a rational value (p. 9: "A sequence of finite systems may possess rational or otherwise conventional responses at every finite size").

**Literature.** Networks of quantum Hall elements with total resistance (p/q)·R_H are established [C-001]; that source treats a target ratio that is "a generic real number" as something to be approximated by a rational, not as a quantised value.

**Alternatives.** Not applicable: this is a premise, not an observation.

**Standard practice.** A statement that sets up a paper's question should be testable (P-13). This one is not, as written.

**Strongest reading.** If an irrational plateau value is wanted, the mechanisms of A-01 do not supply one. That conditional is fair; "required" presupposes that such quantisation is a defined thing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: p. 9 (open question stated); C-001
- **Would settle it:** a definition of "quantized response with an irrational value" that a measurement could confirm or refute, for example a stated precision and robustness criterion that separates the limit from nearby rational values.
- **Summary:** Too vague to test: the paper never defines an irrationally quantised response, and its own conclusion leaves the question open.

### A-03: The open question

**Claim (verbatim).** "Whether the geometric organization of quantized elements can produce a quantized response with an irrational value remains an open question." (Introduction, p. 2)

**Internal evidence.** Asserted. The paper cites no earlier work on networks of quantum Hall elements.

**Literature.** Two parts of the question are settled in work the paper does not discuss. (i) Arrays of quantum Hall elements realise resistances R = (p/q)·R_H fixed by the network topology, and are designed to approximate any real target ratio by continued-fraction or Stern–Brocot rationals [C-001]: "The total resistance R of a QHARS is a fraction of the element resistance, R = (p/q)RH". (ii) Infinite networks of equal resistors have irrational two-point resistances, such as 2R/π on the square lattice [C-003], by the method of the paper's own reference 20 [C-002]. This review did not find, and did not search exhaustively for, an earlier experiment that builds a quantum Hall network to approximate an irrational target and calls the limit quantised.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement is normally set against the nearest prior work (P-13); the array-standard literature is the nearest and is absent (P-24).

**Strongest reading.** No cited work, and none found here, presents the infinite-network limit of quantum Hall elements as an irrational quantised value. That framing may be new; the ingredients are not open questions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001; C-003
- **Would settle it:** a discussion of quantum Hall array resistance standards and of known irrational lattice resistances, stating what the present device adds to them.
- **Summary:** The framing as an irrational quantised limit may be new, but rational-valued quantum Hall arrays and irrational infinite-lattice resistances are established and uncited.

### A-04: Eq. 1 for the response of an infinite periodic network

**Check.** Eq. 1 is the Brillouin-zone integral of the inverse admittance (lattice Laplacian) matrix, the same object as the "central result" Eq. 2.11 of the paper's reference 20 [C-002], extended from resistors to a frequency-dependent admittance. Recomputed here for the worked example: the integral of Eq. S6 evaluates numerically to 0.63662 = 2/π (400 × 400 midpoint grid), matching the paper and [C-003] (P-21 complies). The paper cites [20] for the Fourier decomposition one sentence earlier but does not say that Eq. 1 is that paper's formula; this is a point of attribution, not of correctness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 1 is the known lattice Green's function formula of reference 20; its worked example reproduces 2/π.

### A-05: A method in which finite networks converge rapidly to an infinite limit

**Claim (verbatim).** "We develop a method based on infinite geometric structures, in which a sequence of finite networks rapidly converges toward an infinite limit." (Abstract; p. 2)

**Internal evidence.** The method has three steps, each shown: the infinite-network response as a Brillouin-zone integral (Eq. 1); its finite-size version as a sum with the pseudoinverse at k = 0 (Eq. S7); and the choice of a configuration whose finite-size error is exponential rather than power-law (Eqs. S11–S14, Fig. 2c, Table S1). This review rebuilt each finite network as an explicit graph and solved it: the closed forms S11, S12, S13 and S14 are reproduced to machine precision for every size tried (L = 3–12 for the rings, L = 0–5 for the ladder), and the ladder's error falls by a factor (2+√3)² ≈ 13.9 per unit L, which is "rapidly" (P-15 complies).

**Literature.** Step one is the method of reference 20 [C-002], which also starts from a finite lattice with periodic boundary conditions and takes the sum to an integral. The finite-size error analysis and the selection of an exponentially convergent measurement configuration are not in [C-002]. The ladder actually built is the continued-fraction expansion of √3 (Fig. 3a). Array-standard design approaches a real target with rationals of the same kind: [C-001] takes them from Stern–Brocot sequences, which include the continued-fraction convergents; that source does not discuss infinite limits or convergence laws.

**Alternatives.** Not applicable to a method statement.

**Standard practice.** A methods claim needs the derivation to be reproducible (P-2, P-15): it is. Saying which step is taken from reference 20 would be good practice; its absence does not change what the claim asserts.

**Strongest reading.** The claim as written: a procedure is laid out, and the sequences it produces do converge rapidly. The claim does not assert that every step is new.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eqs. S7–S14, Fig. 2c, Table S1; C-002
- **Summary:** The procedure is shown and its closed forms were reproduced numerically; its first step is the known formula of reference 20.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (B-01, B-02), A-05 (group B)
- Registry changes made in this phase: none
