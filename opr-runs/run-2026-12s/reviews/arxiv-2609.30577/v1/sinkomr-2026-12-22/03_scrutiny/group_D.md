# Phase 3: Group D, Stiffness dimerization and derivations

### D-01: Axial dimerization sets w

**Check.** With θu = θl both couplings share the factor δ1δ2, so their ratio is k1b/k2b (Eq. 31); Figs. 4 and S9-S11 agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 31
- **Summary:** With equal angles the two couplings differ only by k1b and k2b.

### D-02: n unaffected by stiffness dimerization

**Check.** C^a has no stiffness in it, so dimerization cannot change n.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; Fig. 4E
- **Summary:** n is computed from the compatibility matrix, which contains no stiffness.

### D-03: Hinge stiffness lifts the floppy mode

**Check.** Fig. 5G,I show the former zero modes at finite frequency and still edge localized. Ma et al. observed this lifting experimentally [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5G,I; C-004
- **Summary:** Lifted edge-localized modes are shown, consistent with earlier experiments.

### D-04: σz shift is static with hinge stiffness

**Claim (verbatim).** "The matrix includes a static 𝜎𝑧 term" (Supplement S5, p. 33)

**Internal evidence.** Eqs. 34a,b give k1 − k2 = (k1r − k2r)[α1α2 cos(qa) − 2α1α2], which depends on q whenever k1r ≠ k2r. Expanding Eq. 11a also gives 2α1α2 cos(qa), so a factor of 2 is missing in Eqs. 34a,b (with it, k1 − k2 = 2α1α2(k1r − k2r)(cos qa − 1)).

**Literature.** Not a literature question.

**Alternatives.** None: this follows from the printed equations.

**Standard practice.** Equations consistent with each other (P-13).

**Strongest reading.** The projection removes σz whether or not it depends on q, so the w of Eq. 36 is unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 11, 34a, 34b
- **Would settle it:** Correct Eqs. 34a,b and the word 'static'.
- **Summary:** k1 − k2 depends on cos(qa) when the hinge stiffnesses differ.

### D-05: Hinge dimerization switches a second invariant

**Check.** k4 − k3 ∝ (k1r − k2r)(α1² − α2²), so the sign of δk^r switches w at fixed θ (which phase is which depends on θ, Fig. 5C,D). Fig. 5G,H show the interface state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 36; Fig. 5
- **Summary:** Reversing δk^r exchanges the k1r and k2r weights in k4 and k3 and shows an interface state.

### D-06: Bloch compatibility matrix

**Claim (verbatim).** "the compatibility matrix is:" (Supplement S1, p. 27, Eq. 9)

**Internal evidence.** Eq. 7b implies a row (α1 e^{iq} + α2, α3+α4); Eq. 9 prints (α1 + α2 e^{iq}, α3+α4). Eq. 11a uses the form implied by Eq. 7. y^(0) in Eq. 8 is not defined, and the S7 heading and Fig. S6 caption say θu = θl = −θ where the matrices are for θu = −θl.

**Literature.** Not a literature question.

**Alternatives.** Typesetting errors.

**Standard practice.** P-13.

**Strongest reading.** The stiffness matrix of Eq. 11 is consistent with Eq. 7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. 7a, 7b, 9, 11
- **Would settle it:** Correct Eq. 9, define y^(0), fix the S7 heading.
- **Summary:** Rows 3 and 4 of Eq. 9 do not match Eqs. 7a,b; Eq. 11 follows Eq. 7.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
