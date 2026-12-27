# Group D: Symmetry encoding and theory

### D-01: AFM and AM rules

**Check.** With m = ±η, Eq. 18 gives uniform Q and Eq. 19 gives Q alternating between sublattices, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 18-19
- **Summary:** Follows from Eqs. 17-19.

### D-02: AFM boundary degeneracy

**Check.** Recomputed here: γ = 0 on X-M-Y, [τz, H] = 0 there, and (iσx τy K)^2 = -1; Eq. 34 gives degenerate pairs at γ = 0 and a splitting of about 2|γ t⊥|/M elsewhere. This concerns the model, not the circuit (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 34-39
- **Summary:** Algebra checks for the four-band model.

### D-03: AM splitting in the model

**Check.** d changes sign under C4z while ε and γ do not (Eqs. 11-13), and σx τx K maps d σ0 τz to -d σ0 τz, so Eq. 44 holds. With t⊥ ≠ 0, pseudospin is only approximately a band label.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 41-45
- **Summary:** Algebra checks; with finite t⊥ the pseudospin labels are approximate.

### D-04: FM rule symmetry

**Claim (verbatim).** "The state reversal Tm changes the resulting circuit configuration, and no sublattice-exchanging spatial operation restores it, consistent with broken effective time-reversal symmetry." (Sec. IV B, after Eq. 20)

**Internal evidence.** The action defined on p. 15 for the AM rule is (m, η, ρ) → (-m, -η, -ρ). For the FM rule, P = m0 η → (-m0)(-η) = P, and the diagonal conductance depends on ρQ = ρ m0 → (-ρ)(-m0) = ρ m0. Both are unchanged, so C4z·Tm, a sublattice-exchanging spatial operation combined with reversal, restores the FM circuit. On the 6×6 board a 90° rotation about its centre does map A sites to B sites. Indeed Eq. 20 (Q = m, P = mη) is formula for formula Eq. 19; the Fig. 5 table shows the same.

**Literature.** Altermagnets are defined by exactly such a rotation connecting opposite-spin sublattices [C-003]; ferromagnets have no operation connecting opposite spins.

**Alternatives.** One could intend the spatial operation to move only the pseudospin pattern, which is then re-encoded; a reversed uniform pattern stays reversed under any such operation. The sentence is about restoring the circuit configuration, and the paper's test for the AFM and AM rules (Sec. IV B) is that the encoded grounding and diagonal conductances are invariant under the transformed labels. By that test the FM circuit is invariant. A one-line transformation of a 6×6 array, run in this review, confirms that the FM configuration built from -m0 and rotated by 90° equals the one built from m0.

**Standard practice.** P-4: recomputed from the paper's equations.

**Strongest reading.** Reversal alone changes the FM circuit; reversal with C4z does not. The circuit-level FM and AM encodings differ by the input pattern, not by the rule.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 17, 19, 20; p. 15
- **Would settle it:** Recheck Eq. 20 against C4z·Tm; if FM is meant to break it, give a selector rule that differs from the AM rule.
- **Summary:** The paper's own C4z operation exchanges sublattices and restores the FM circuit; the FM and AM selector formulae are identical.

### D-05: Three transport analogs

**Claim (verbatim).** "A symmetry encoder combines measured conductance patterns with sublattice labels and a selected symmetry rule to configure a fixed transport layer, implementing circuit analogs of ferromagnetic, antiferromagnetic, and altermagnetic transport symmetries." (Abstract)

**Internal evidence.** The selector values are explicit and the voltage maps follow them. For a checkerboard input the AFM rule gives Q = mη and P = mη both constant over the lattice: every site has the same grounding and diagonals, an ordinary uniform anisotropic lattice whose two-site cell is a choice. The FM rule gives uniform diagonals and staggered grounding, which C4z·Tm leaves unchanged (D-04). The AM rule gives rotated diagonals on the two sublattices.

**Literature.** The distinction between the three phases rests on spin-group symmetry between two spin sectors [C-003].

**Alternatives.** The AFM and FM responses can be had from a plain anisotropic resistor lattice with or without staggered grounding.

**Standard practice.** P-10: the built lattice has one orbital per site and no second spin sector.

**Strongest reading.** A stored binary map plus a chosen rule reconfigures a resistor lattice into three distinct networks, one of which has rotation-related sublattices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 18-20; Fig. 5
- **Would settle it:** Give the circuit-level symmetry each configuration has and lacks, for the one-sector lattice actually built.
- **Summary:** The encoder and the AM configuration are shown; the AFM circuit has all sites equivalent, and the FM circuit keeps a rotation-plus-reversal symmetry.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
