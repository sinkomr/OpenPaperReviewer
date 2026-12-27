# Group A: Symmetry analysis and spin-wave model

### A-01: Novelty of odd-parity magnon splitting

**Check.** The paper states this as the state of the field, and its cited examples are even-parity magnon work and electronic odd-parity work. Theory proposals for odd-parity magnons exist (the paper cites one, ref. 28, arXiv:2605.22294 [C-008]); this review found no experimental report in a limited search, which is not an exhaustive one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No experimental counterexample was found; the search was limited.

### A-02: Protected degeneracy on the nodal plane

**Claim (verbatim).** "The glide mirror protects a degeneracy of the opposite-angular-momentum modes on 𝛿𝐤 ∙ 𝐪 = 𝟎" (p4)

**Internal evidence.** ED Table 1 gives the parities under t½Mq: δk∥q is odd and σ∥D is odd. ED Fig. 1 shows the operation on the spin texture.

**Literature.** No source is cited for the degeneracy.

**Alternatives.** At a momentum with δk·q = 0 the glide maps the mode to the same momentum and reverses σ_D. That forces the expectation value of σ_D to vanish for a non-degenerate mode; it does not force the two modes to have equal energy, since symmetric and antisymmetric combinations of +σ_D and −σ_D can split. A unitary operation of this kind has only one-dimensional representations, and magnons have no Kramers degeneracy. The degeneracy seen in ED Fig. 2 comes from the continuous spin-rotation symmetry about D of the minimal model, which the Methods say omits the single-ion anisotropy and the canting DM term (pp20, 24). The paper says these terms "do not remove this symmetry-allowed odd-in-momentum invariant", which answers the question of the odd term but not that of the degeneracy.

**Source.** The full text of ref. 61 [C-006] reports that the second DM term makes no noticeable low-energy difference, while a small single-ion anisotropy, omitted in the paper's model, mixes modes and opens a gap in the folded spectrum.

**Defence pass.** ED Table 1 does establish that σ_D is odd in δk·q, so a node of the polarization is protected, and the odd-in-momentum splitting of the abstract does not rest on the degeneracy. The finding calls for a correction of wording (polarization node, not protected degeneracy) after which the conclusions stand.

**Standard practice.** A protected degeneracy is shown by the little-group representations or by a calculation that includes the terms allowed by symmetry (P-14). Neither is given.

**Strongest reading.** The glide makes σ_D odd in δk·q, so σ_D vanishes on that plane; the modes are degenerate there in the minimal model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Table 1; Methods pp20, 24; C-006
- **Would settle it:** A spin-wave calculation with the anisotropy and the second DM term, showing the gap (or its absence) at δk·q = 0.
- **Summary:** A glide that flips σ_D zeroes the polarization on the plane but does not enforce degeneracy.

### A-03: Assignment as a p-wave magnon state

**Claim (verbatim).** "BFO therefore satisfies both defining requirements of a p-wave magnon state: a symmetry-protected nodal plane and a leading odd, linear-in-momentum splitting" (pp4-5)

**Internal evidence.** ED Table 1 allows a σ_D δk_q term, and the minimal model gives Δω = 2χc δk·q (Eq. 9).

**Literature.** None needed beyond the cited framework.

**Alternatives.** The linear branches of ED Fig. 2 are the two copies of the antiferromagnetic cone displaced by ±Q: the crossing energy 1.56 meV equals half the quoted slope of Δω (347.3/2 meV per r.l.u.) times Q = 0.0090 r.l.u. This is the expected form for a spiral in the rotating frame.

**Standard practice.** As for A-02 (P-14).

**Strongest reading.** The magnetic symmetry allows a polarization odd in δk·q with a nodal plane for σ_D, and the minimal model shows linear odd splitting. A protected band degeneracy is not established (A-02).

**Defence pass.** The p-wave assignment survives as a statement about the polarization texture (ED Table 1), so the severity is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: ED Table 1; Eq. 9
- **Would settle it:** The calculation named under A-02.
- **Summary:** Odd polarization texture is allowed; a symmetry-protected band node is not shown.

### A-04: Chirality-set odd splitting in the calculation

**Claim (verbatim).** "cycloidal chirality splits opposite-spin magnon branches with an odd-in-momentum dependence and sets the sign." (Abstract)

**Internal evidence.** Eqs. 8-14 and ED Fig. 2: Δω(−t) = −Δω(t), and reversing Dc exchanges the circular channels. The crossing energy is consistent with the stated slope and wavevector (A-03).

**Literature.** Parameters are attributed to "Model 2" of ref. 61 [C-006]; the full text of that work (preprint) gives Model 2 as J = 4.1, J' = 0.14, Du = 0.1 meV, as the paper states. The values are close to those of the earlier neutron study [C-007] (J = 4.38, J' = 0.15, D = 0.107 meV).

**Alternatives.** Not applicable to a model statement.

**Standard practice.** Adequate as a minimal model; its omissions are stated (p24).

**Strongest reading.** As written, for the J1-J2-DM model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 8-14, ED Fig. 2; C-006
- **Summary:** The minimal model gives an odd splitting whose sign follows the handedness.

### A-05: Reversal of D with P at fixed q

**Check.** With D defined as P×q/|P×q| (Eq. 1), reversing P at fixed q reverses D. The phase-field paper cited (ref. 31, read as its preprint [C-011]) finds that in 180° switching the wave-vector axis is kept. The statement is conditional on q being unchanged, which C-06 addresses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the definition of D for unchanged q.

### A-06: Scalar spectrum unchanged by handedness

**Check.** Eq. 8 shows that reversing χ exchanges the τ_D labels and leaves the set of energies unchanged; Eq. 14 states the numerical check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct property of the model.

### A-07: "Independent" reproduction of the angular node

**Claim (verbatim).** "Thus the domain-resolved low-energy spin-wave calculation independently reproduces the angular node and relative channel cancellation" (p27)

**Internal evidence.** Eqs. 25-28: the kernel is built from dyadics C C^T/|C| of the chiral vector C. The model keeps continuous rotation symmetry about D (p23), so C is parallel to D for every mode. The kernel is then proportional to D D^T by construction, which is why it agrees with the geometric projector to 6×10⁻⁸.

**Alternatives.** The agreement would occur for any spectrum of this model.

**Strongest reading.** The numerical code is consistent with the geometric projector.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 24-28; p23
- **Would settle it:** A calculation without the imposed U(1) symmetry, or a transport calculation that includes velocity and lifetime.
- **Summary:** The match follows from C ∥ D imposed by the model, so it is not independent.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (A-02, A-03 severity lowered to Minor in Phase 7)
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
