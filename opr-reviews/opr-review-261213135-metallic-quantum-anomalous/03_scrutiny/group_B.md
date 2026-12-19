# Group B: Surface Chern response

Passages re-read: Sec. III pp. 3–4, Eq. (7), Fig. 2(a) (viewed at 250 dpi), Table I, App. A.

Reviewer's calculation (05_methods.md, topic 1): the (001) slab of Eqs. (1)–(4) with Nz = 21, m = 0.5 on the top bilayer, Vtop = −1, Vbottom = +1, EF = 0, Kubo sum over occupied/unoccupied pairs with a layer projector as in Eq. (7), on offset N × N grids that avoid M̄. Results, identical for N = 31 and N = 61 to four decimals:

| (mtop, mbottom) | Σl C(l) | C(0), C(1), C(2) from top | last three layers (bottom) |
|---|---|---|---|
| (+0.5, 0) | 1.0000 | 0.832, 0.104, 0.037 | 0.000, 0.000, 0.000 |
| (−0.5, 0) | −1.0000 | −0.832, −0.104, −0.037 | 0.000 |
| (+0.5, +0.5) | 2.0000 | as above | 0.037, 0.104, 0.832 |
| (+0.5, −0.5) | 0.0000 | as above | −0.037, −0.104, −0.832 |

### B-01: C(l) concentrated at the top; cumulative sum approaches 1

**Claim (verbatim).** "As shown in Fig. 2(a), C(l) is concentrated near the top surface, where time-reversal symmetry is broken, and rapidly decays toward zero deeper into the slab. The cumulative marker approaches Σl C(l) = 1, corresponding to an intrinsic Hall response close to e²/h." (Sec. III, p. 4)

**Internal evidence.** Fig. 2(a) shows C(0) ≈ 0.83, a rapid decay, and a cumulative sum (right axis, 0.85–1.00) reaching 1. No numerical value or grid-convergence test is given (P-3, P-24). The slab thickness in Fig. 2(a) is not stated; its axis runs to about layer 30, whereas Fig. 1(b) uses Nz = 21 (P-11, Q-2). The reviewer's independent implementation reproduces the figure: C(0) = 0.832, total 1.0000, converged between 31 × 31 and 61 × 61 grids.

**Literature.** The marker method is the one in [36] (abstract confirms a layer-resolved Chern analysis [C-006]); it is a layer-projected form of the local Chern marker of Bianco and Resta [C-009], which the paper does not cite.

**Alternatives.** (i) Grid artefact from the gapless point at EF: excluded by the reviewer's convergence check on grids that avoid M̄. (ii) A contribution hidden in the bottom layers: the reviewer finds them zero to four decimals.

**Standard practice.** A convergence test and the numerical total would normally be stated (P-24); here the result is robust, so the omission is a note.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Eq. (7); reviewer's re-implementation (05_methods.md); C-006

### B-02: Ctop = 1 from top-only T breaking

**Claim (verbatim).** "Breaking time-reversal symmetry only on the top facet gaps its QBT and generates an integer surface Chern response, Ctop = 1" (Abstract)

**Internal evidence.** Gap: Fig. 1(d) and reviewer's calculation (top doublet split to −0.48/+0.51). Integer response: B-01, with the marker confined to the top layers (sum of first three layers 0.973; the remainder decays within a few more layers). The sign follows sgn(m) (reviewer: −1 for m = −0.5), as Eq. (6) predicts.

**Literature.** A T-broken QBCP gives σxy = e²/h [C-002]; the paper's lattice result agrees with this continuum expectation.

**Alternatives.** A half-integer surface response plus a compensating contribution elsewhere would also sum to 1; the layer resolution excludes this, since the bottom layers carry zero.

**Standard practice.** Two independent determinations (continuum Qcont and lattice marker) agree; the four-terminal ΔT gives a third (D-02).

**Strongest reading.** As written, for this model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), Fig. 2(a), Eq. (6); C-002; reviewer's re-implementation

### B-03: bottom facet gapless, T symmetric, Hall neutral

**Claim (verbatim).** "whereas the opposite (001) facet remains gapless, time-reversal symmetric, and Hall neutral." (Abstract)

**Internal evidence.** Gapless: Fig. 1(d) red band at E = 0 (reviewer: bottom doublet degenerate at −0.015). T symmetric: the bottom bilayer has no T-breaking term; T is broken only globally through the top. Hall neutral: Fig. 2(a) marker near zero away from the top; reviewer's layer values 0.000. The control (+m, +m) → 2 and (+m, −m) → 0 (reviewer's calculation; also ΔT in Fig. 3(b)) shows the bottom contributes only when it is gapped.

**Literature.** T symmetry makes the integrated Berry curvature vanish [60]; standard (not opened in this run; not needed for the verdict).

**Alternatives.** Residual Hall response of the bottom induced through the slab by the top mass: exponentially small at Nz = 21 (decay factor 0.15 per cell); the reviewer finds it zero to four decimals.

**Standard practice.** Adequate.

**Strongest reading.** As written, within the clean model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), Fig. 2(a); reviewer's re-implementation

### B-04: full-slab Chern number undefined

**Check.** The slab spectrum is gapless at EF (bottom QBT, Fig. 1(d)), so no global Chern number exists; the paper correctly treats Ctop as a layer-resolved response.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Cside = 0, ∆side ≈ 0.2

**Check.** The side facets carry no T-breaking term, so their isolated surface theory is T symmetric and its Chern number vanishes. ∆side ≈ 0.2 matches Fig. 1(c) and the reviewer's (010)-slab gap of 0.21 (A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: integer versus half-quantized semimagnetic TI

**Check.** Semimagnetic TIs give a half-quantized surface response [C-003; C-004]; the gapped W = 2 QBT gives 1 (B-01). The comparison is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-05
- Registry changes made in this phase: none
- Notes: slab thickness for Fig. 2(a) not stated; no numerical totals or convergence tests reported (P-3, P-24), though the reviewer's re-implementation confirms the values.
