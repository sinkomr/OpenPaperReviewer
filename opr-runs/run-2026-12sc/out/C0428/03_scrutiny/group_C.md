# Group C scrutiny

### C-01: First-order 1Q-3Q transition

**Claim (verbatim).** "this free energy has a first order transition from a 3QI incommensurate (pink) to a 1QC commensurate (orange) state as a function of either δn or B." (p. 3, Fig. 3e)

**Internal evidence.** Eq. (1) with a cubic term and a lock-in term can give such a transition. With Eqs. (3)-(5) exactly as printed, numerical minimization (reviewer calculation, 05 Topic 4) gives the incommensurate 1Q state everywhere in B = -6 to -2, δ/|G| = 0.65 to 1.05: no transition. With the lock-in and gradient terms reassigned to the commensurate state, transitions appear, though not at all of the plotted boundaries.

**Literature.** McMillan-type theory [32-34] not needed for this check.

**Alternatives.** Typesetting errors in Eqs. (3)-(4).

**Reply from the paper.** Eq. (1) and the definitions on p. 7 (commensurate states ∂φn = 0, incommensurate states i∂φn = δn) fix the trial energies independently of the mislabelled Eqs. (3)-(5): penalty off and lock-in on for the commensurate state, the reverse for the incommensurate one (up to the sign of δn). Evaluated so, Eq. (1) with the printed parameters has first-order 1Q^C/3Q^I boundaries in both B and δ. The claim is about Eq. (1) and stands; the errors in the printed equations and boundary positions are C-07.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1, 3-5, Fig. 3e
- **Summary:** Eq. (1), evaluated with the paper’s stated trial states, has the transition.

### C-02: 2H deeper in 3Q region

**Claim (verbatim).** "This situation is very different for the 2H polytype, which is deeper in the 3QI incommensurate region of the phase diagram" (p. 3)

**Internal evidence.** The axis is δ/|Gn| = 0.65-1.05, with 4Ha marked near 0.84 and 2H near 0.91, while the paper defines δn = δGn/|Gn| and measures δ = 0.021 G for 4Ha. At δ/|G| = 0.021 the penalty Aδδ²φ² is about 2×10⁻⁴ against a lock-in gain of about 0.46, so this model gives the commensurate state, not coexistence. No rule places either material at its marked point. 2H-NbSe2 orders near q = 0.328 (δ ≈ 0.02 from G/3) [C-001, C-008], not near 2/7, so a period-7 free energy does not describe its 3Q state.

**Literature.** As cited above.

**Alternatives.** An unstated rescaling of δ; none is given.

**Reply from the paper.** 2H is observed in the 3Q state, with 1Q only under strain (p. 3), so the qualitative placement is not inconsistent with data; it is not derived either.

**Strongest reading.** The two labels are illustrative placements.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 7, Fig. 3e; C-001, C-008
- **Would settle it:** Give the normalization of δ and derive both material points from measured quantities.
- **Summary:** The marked positions do not follow from the measured δ, and 2H does not order near 2/7.

### C-03: Coupling term allowed

**Claim (verbatim).** "coupling both order parameters is also allowed in the GL theory." (p. 3)

**Internal evidence.** With ηn carrying q = 4G/7 and φn carrying 2G/7, (ηn*)³φn carries -12G/7 + 2G/7 = -10G/7, not a reciprocal lattice vector, so it breaks translation invariance. (ηn*)³φn* carries -2G and is allowed.

**Literature.** Not needed.

**Alternatives.** A missing complex conjugate.

**Strongest reading.** A conjugated term is allowed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fφη
- **Would settle it:** Correct the term.
- **Summary:** The term as written does not conserve crystal momentum.

### C-04: Origin of 4/7 peaks

**Claim (verbatim).** "which explains the emergence of q1 = 47 G1" (p. 3)

**Internal evidence.** Fig. 2e shows peaks near 4/7 and 3/7 for 1Q.

**Literature.** Harmonics of a non-sinusoidal commensurate CDW were described in 2H stripes [C-001].

**Alternatives.** Second harmonics arise for any distorted waveform, from the STM transfer function or from the η*φ² coupling, without the period-7 lock-in term.

**Strongest reading.** The peaks are second harmonics consistent with a coupled 2Q component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 3
- **Would settle it:** Compare harmonic amplitudes with and without the coupling.
- **Summary:** Harmonics do not require the proposed lock-in coupling.

### C-05: Im terms do not matter

**Check.** Asserted on p. 8 without a calculation; odd terms can shift the CDW phase and boundaries.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Show the minimization with the imaginary terms.
- **Summary:** Asserted without a calculation.

### C-06: Model explains observed coexistence

**Claim (verbatim).** "Near this transition, real space phase coexistence between these two phases is expected, as observed in 4Ha-NbSe2" (p. 3)

**Internal evidence.** Depends on C-01 and C-02: the 4Ha point is not derived, and coexistence near a first-order line needs parameters tuned to it.

**Literature.** Stripe and triangular order coexist in strained 2H-NbSe2 [C-001].

**Alternatives.** Defect or disorder pinning (vortices sit near defects; stacking disorder [C-006]).

**Strongest reading.** A period-7 free energy can have both states close in energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3e; C-006
- **Would settle it:** Derive the parameters for 4Ha independently of the observation.
- **Summary:** The material’s place near the transition is chosen, not derived.

### C-07: Diagram obtained from these energies

**Claim (verbatim).** "The phase diagram in Fig. 3(e) is obtained by minimizing the layer free energy in Eq.(1) with trial states" (p. 7)

**Internal evidence.** As printed, Eq. (3) (labelled incommensurate) holds the lock-in term Eφ⁷ and Eq. (4) (labelled commensurate) holds the penalty Aδδ²; Eq. (5), labelled incommensurate 3Q, also holds 3Eφ⁷. Minimizing them gives one phase everywhere, not Fig. 3e. A consistent reassignment (penalty and lock-in on 1Q commensurate, neither elsewhere) reproduces the horizontal line at B = -3.94 but puts the commensurate boundary at δ = 0.945, not the plotted 0.89; E ≈ -4.8 in place of -5.5 comes closer.

**Literature.** Not needed.

**Alternatives.** Typographical errors in equations or parameters.

**Reply from the paper.** Eq. (1) and the trial-state definitions on p. 7 show that the labels of Eqs. (3)-(4) are misprinted. Evaluated correctly, the diagram has the same three phases in the same arrangement, and the transition (C-01) stands; the boundary positions need correction.

**Strongest reading.** The figure was made with energies or parameters that differ from those printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3-5, p. 7, Fig. 3e
- **Would settle it:** Release the code; correct equations and parameters.
- **Summary:** The printed equations and parameters do not reproduce the printed phase diagram.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
