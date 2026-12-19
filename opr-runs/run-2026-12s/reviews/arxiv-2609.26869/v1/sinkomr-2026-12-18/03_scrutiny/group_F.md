# Group F: Implications for superconducting pairing

### F-01: AFM exchange is no longer pair forming in the triplet channel

**Claim (verbatim).** "AFM exchange, e.g., between the uranium ladders, is no longer pair forming in the triplet channel" (Abstract)

**Internal evidence.** In Eq. 12 and Table 1 the pairing interaction between the itinerant f1 moments is built from fluctuations along a and c with weights (1 ± δ) and none along b. The B1u sin k_y b triplet energy is J_b δ/4, equal to the A1g singlet at δ = 1 and zero at δ = 0. This follows from spin algebra and I checked it: for an exchange S^aS^a + S^cS^c = S₁·S₂ − S^bS^b the singlet has −1/2, the S_b = 0 triplet +1/2 and the S_b = ±1 triplets 0 in units of the coupling, so an AFM in-plane exchange does not bind triplets with d ⊥ b. A small b weight w adds +w/4 for those triplets, still repulsive, so the conclusion holds for a small non-zero M_b. The data give δ = (1 − M_c/M_a)/(1 + M_c/M_a) = 0.0 ± 0.1 (from 1.00 ± 0.20, B-02), so the triplet energy is below about 10–20 % of its Ising value. What the claim relies on is the model's pairing mechanism: pairing of f1 moments through (D^γ)²χ^γ with diagonal spin components, nearest neighbours, weak coupling, and O(2) symmetry taken across the whole zone (Eq. 26) although the INS data are near Y.

**Literature.** Tei et al. [C-005] find that "Ising-like antiferromagnetic fluctuations stabilize spin-triplet pairings in the B1u state", the case the paper revises. The paper's statement is limited to O(2) AFM exchange.

**Alternatives.** Spin-orbit coupling of the conduction electrons could make the pairing vertex non-diagonal in spin components; not considered.

**Standard practice.** Cite the parameter range of each approximation; done in part (p. 12).

**Strongest reading.** Within the stated pairing model, an easy-plane AFM interaction with M_c/M_a within 1.0 ± 0.2 and no b weight does not bind triplets, and the result is stable against a small b weight.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 12, Table 1, Fig. 1f; C-005
- **Summary:** I checked the spin algebra; the result holds for easy-plane AFM exchange within the stated model and for small M_b.

### F-02: The d vector along b is strongly favoured

**Claim (verbatim).** "the d vector along b is strongly favoured" (Abstract)

**Internal evidence.** In the model every triplet that survives easy-plane exchange has pair spins in the ac-plane and so d ∥ b (Eq. 31); that follows from F-01 and is shown in the model. As a statement about UTe2, the paper's own estimate (Sec. 6.5.2, p. 19) is that for a d ∥ b state and H ∥ b "all condensation energy is lost when we reach the Pauli limiting field h*_b" ≈ 14.6 T and "the only way for superconductivity to survive above h*_b is to transition to another state". The introduction (p. 2) cites "the large upper critical field (Hc2) exceeding the Pauli-limit" as a main reason for the triplet picture; Butch et al. [C-007] state that "Superconductivity is limited by a magnetic phase transition at 35 T" and give a re-entrant phase above 40 T (the sentence does not name the field direction; the paper itself places the metamagnetic transition at a field "applied along b", p. 12), so the field scale along b is far above 14.6 T. The paper's own answer is Sec. 6.5.3 (p. 20): above h*_b another state takes over ("It is believed that these fluctuations drive a transition to the high-field SC phase above h*_b"), proposed to be Au + iB2u after a hard-to-easy switch of the b axis ("tempting to extrapolate"), with no calculation. The "protection" argument on p. 12 ("protected from its effects until the fluctuations are altered"; "we are essentially neglecting the direct Zeeman energy") is offered there to reconcile a singlet state with the Pauli-exceeding Hc2 along b; the paper does not apply it to d ∥ b. The d ∥ b estimate is made for "the zero-field" state and small fields (Sec. 6.5.2). The Pauli-limit estimate and its conjectural continuation appear only in Secs. 6.5.2–6.5.3 (Methods); the abstract and the Conclusion (p. 13) state d ∥ b without it. The values H_c and Δχ_γ entering Eqs. 36–38 are not given. The nearest-neighbour model has no calculated strength J_γ for the competing states (p. 19).

**Literature.** Ref. 42 and Refs. 21, 49, 50 are the sources of the susceptibilities; not re-derived.

**Alternatives.** A singlet state (kept open by the paper), or a triplet with a different pair-spin structure.

**Strongest reading.** In the paper's nearest-neighbour model, easy-plane fluctuations leave only d ∥ b triplets. The d ∥ b state is, in the paper's own estimate, a zero- and low-field state that is Pauli-limited near 14.6 T for H ∥ b; that the superconductivity observed above that field is a different state is the paper's conjecture (Sec. 6.5.3), not a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 12, p. 19 (Eq. 38 and text), Sec. 6.5.3; C-007
- **Would settle it:** a calculation of the d ∥ b state's critical field for H ∥ b including the dimer coupling, against the observed Hc2(b); or a Knight-shift measurement along b in the superconducting state compared with the d ∥ b prediction.
- **Summary:** d ∥ b follows in the model for the low-field state; "strongly favoured" for UTe2 omits the 14.6 T Pauli limit for H ∥ b that the paper states only in its Methods.

### F-03: The gap equation favours the B1u triplet; a singlet is not excluded

**Claim (verbatim).** "Analysis of the linearized gap equation for a nearest-neighbour pairing interaction favours the B1u triplet with a dominant d-vector component along b, although the possibility of spin singlet pairing cannot be ruled out."

**Internal evidence.** Fig. 4j: Tcρ rises to ≈ 10⁻³ at J^γρ ≈ 0.02–0.035 for B1u (red) and A1g (blue), and B1u is above A1g at equal J^γ. The caption says the B3u triplet needs Jcρ ≳ 11 for Tcρ ≳ 10⁻⁴, against J^γρ ≈ 0.02 for B1u (a factor ≈ 500; the text says "at least a 100 times stronger"); B3u is not drawn. J_a, J_b and J_c are independent inputs, not calculated, so a Tc comparison "at equal J^γ" is not a comparison of the real states (the paper says so, p. 19: the strengths "necessary to precisely characterize"). The claim as written is hedged: it says "favours" and that the singlet is not excluded.

**Literature.** The Au and B3u states are favoured for Ising FM in Tei et al. [C-005]; the paper reports that these vanish or are suppressed here.

**Alternatives.** The singlet, which the paper keeps open.

**Strongest reading.** Among the triplet candidates compared, B1u sin k_x a is the most favoured in this model because the intra-dimer B3u state has small matrix elements; B1u against the singlet is undetermined.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4j, Eqs. 32–34, p. 12
- **Summary:** B1u is preferred over B3u in the model; the abstract states that the singlet is not excluded.

### F-04: Our results revise the current microscopic picture of superconductivity

**Check.** The earlier pairing models based on Ising a-axis fluctuations (Tei et al. [C-005]; Ref. 52) need revision if the Y-point fluctuations are easy-plane (C-06 supported). That the "microscopic picture of UTe2 ’s superconductivity" is revised depends on the model of F-01 to F-03 and the unresolved Pauli-limit tension (F-02); Ref. 54 had already found FM-driven B1u and B3u triplets at weak f–p hybridisation (described on p. 19), so the FM-driven triplet is not new. The claim holds for the spin-fluctuation inputs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The Ising input to earlier pairing models is revised; the broader picture rests on a model with an open Pauli-limit problem.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
