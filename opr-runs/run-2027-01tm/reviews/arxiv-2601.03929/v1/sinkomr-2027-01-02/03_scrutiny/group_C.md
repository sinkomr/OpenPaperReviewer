# Phase 3: Group C, Low-energy theory

### C-01: Effective time reversal and nodes

**Claim (verbatim).** "In this case, the model preserves the effective time-reversal symmetry of the original system represented as Teff = σz K, where K denotes complex conjugation." (Sec. 2.2)

**Internal evidence.** At ζ = π/2, dx carries cos ζ and vanishes, leaving d0 I + dy σy + dz σz; nodes are intersections of the dy = 0 and dz = 0 lines, which d0 shifts in energy but cannot gap. dy is odd and dz even in q, as stated.

**Literature.** Glodzik and Ojanen earlier obtained nodal superconductivity from in-plane magnetization on a superconductor, in a different material class, and note that Rashba coupling generally gaps their nodes [C-001]. The present argument relies on the twofold axis, which their NbSe2 geometry lacks (reviewer's judgement).

**Alternatives.** None within the model.

**Standard practice.** Symmetry analysis plus explicit winding (Fig. 3f) is adequate. (P-2)

**Strongest reading.** As claimed, for an ideal C2-symmetric lattice with exactly in-plane moments.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (3); C-001
- **Summary:** Within the model the symmetry argument is correct and protects point nodes.

### C-02: Out-of-plane component gaps

**Check.** A finite cos ζ gives dx ≠ 0, removing the crossing generically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** Follows from dx ≠ 0.

### C-03: Weyl nodes with opposite charge

**Check.** With dy odd and dz even in q the windings at ±q are opposite. Fig. 3f shows the winding of one node.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** Parity of the d components gives opposite charges at ±q.

### C-04: Spin–orbit needed for nodes and tilt

**Check.** sy and s0 are differences of the two Rashba-split branches and vanish at a = 0; Fig. D2d then shows a nodal line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (C1); paper: Fig. D2d
- **Summary:** sy and s0 vanish without spin–orbit coupling.

### C-05: Linearized cone parameters

**Claim (verbatim).** "To examine the spectrum next to the gap-closings, we linearize d around +q 0 and get" (App. C, Eq. (C5))

**Internal evidence.** (The quoted sentence introduces Eq. (C5); what is judged is its printed values vx,y = −5Jsy l/4 and vy,0 = 3Js0 l/4.) Differentiating Eq. (C4) at θ = 0, q0 = (0, 4π√3/(9l)) gives ∂dy/∂qx = −3Jsy l/4, not −5Jsy l/4, and ∂d0/∂qy = −3Js0 l/4, opposite in sign to the printed vy,0. d0(0) = 3Js0/2 and vy,z = −3Jsz l/2 agree (reviewer's calculation, analytic and numerical).

**Literature.** None needed.

**Alternatives.** A sign convention cannot account for the 5/4.

**Standard practice.** Appendix algebra should recompute. (P-15)

**Strongest reading.** The type-I/type-II condition |2sz| < |s0| is unaffected, since it uses only |vy,z| and |vy,0|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (C4) against Eq. (C5)
- **Would settle it:** A corrected Eq. (C5).
- **Summary:** vx,y should be 3Jsy l/4 and vy,0 has the opposite sign; the type criterion is unaffected.

### C-06: Type I or II by parameters

**Check.** Panels d and g differ only in a and show both types; App. C gives |2sz| < |s0| for type II, which follows from Eq. (C4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d,g; C-006
- **Summary:** Both types occur in the model and the criterion follows.

### C-07: Type I for Co/Nb(110)

**Claim (verbatim).** "for the present system type-I Weyl nodes are predicted" (Sec. 1)

**Internal evidence.** No node type is reported for any material-specific parameters. Fig. 3d uses illustrative values. The only parameters tied to this system are the fitted ones of Figs. 6 and D2. Diagonalizing Eq. (9) in momentum space with them (reviewer's calculation) gives the ten nodes of Fig. D2a: two on the qx = 0 line, at ql = (0, ±1.94), are type I (tilt ratio 0.15), and the other eight, at (±1.30, ±1.49) and (±1.76, ±0.82), are type II (tilt ratio 7.4 and 7.8; above 1 means type II). A direct scan of directions around a node confirms that both branches lie on one side of the node energy in some directions. The result is unchanged if each hopping is counted twice.

**Literature.** None needed.

**Alternatives.** The Appendix C criterion |2sz| < |s0| covers only the nodes on the ky axis of the nearest-neighbour model, which are the type-I pair here. "The present system" might mean the continuum model of Fig. 3, but its parameters are not derived from Co/Nb(110).

**Standard practice.** A material prediction needs parameters tied to the material and the type of every node (P-28).

**Strongest reading.** Some nodes of the fitted model are type I; most are type II.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (9), (D7); paper: Fig. 6 parameters; paper: Fig. D2a
- **Would settle it:** Tilt ratios at all ten nodes reported by the authors, or parameters derived from first principles that give only type-I nodes.
- **Summary:** With the paper's own fitted parameters, eight of the ten Weyl nodes are type II, not type I (reviewer's calculation).

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: splits or merges, or none: none
