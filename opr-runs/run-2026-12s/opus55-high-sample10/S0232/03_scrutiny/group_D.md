# Group D: Vortex–antivortex structures and their topological charge

### D-04: Q can vary arbitrarily and continuously

**Claim (verbatim).** "Values of Q can vary arbitrarily and continuously above and below zero, spanning smoothly varying vortex-like spin configurations" (Introduction, p. 1–2)

**Internal evidence.** The preceding sentence defines Q by Eq. (1) "over a closed 2D surface" as the number of times n "wraps the unit sphere". For a closed surface, or a plane with uniform magnetization at infinity, that number is an integer (the degree of a map to the sphere). Non-integer values arise only when Eq. (1) is integrated over a finite region with an arbitrary boundary, as in Table I; the paper itself uses ±1/2 for merons, which requires an in-plane boundary condition. The statement is right for partial integrals and wrong for the quantity as defined, and the paper does not say which it means.

**Literature.** The paper cites [16] and [33] on vortex and meron charges. [16] was not opened; the abstract of [33] [C-011], read in Phase 7, gives "an explicit method for calculating the corresponding integer indices in continuous and discrete systems", consistent with integer Q for closed configurations.

**Alternatives.** None: this is a matter of definition.

**Standard practice.** P-27: state the region and the lattice formula for any regional Q.

**Strongest reading.** Eq. (1) integrated over a finite region can take any value; over a closed surface it is an integer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1) and the sentence before it, p. 1
- **Would settle it:** a statement that fractional values refer to integrals over stated finite regions.
- **Summary:** True for finite-region integrals, not for Q over a closed surface as Eq. (1) defines it.

### D-01: Vortex–antivortex structures present in all reconstructions

**Claim (verbatim).** "Universal to these reconstructions is the presence of vortex-antivortex structures within the skyrmion phase envelope, irrespective of field or disorder…" (Results, p. 5)

**Internal evidence.** Fig. 5 and Supp. Fig. 3 show highlighted vortex and antivortex regions in all five slices (four states). The observation holds for the reconstructions shown.

**Literature / derivation.** The presence is required by geometry (derivation, this review). On a periodic slice (a torus), the indices of the zeros of the in-plane field (mx, my) sum to the Euler characteristic, 0 (Poincaré–Hopf). Each skyrmion core is a zero of index +1, so zeros with total index −1 per skyrmion must exist elsewhere. For the ideal triple-q lattice, m⊥ = −(ẑ × ∇f)/q with f = Σᵢ cos(qᵢ·r). Its zeros are the critical points of f: one maximum (core, +1), two minima (triangular interstitials, +1 each: in-plane vortices) and three saddles (bond midpoints, −1 each: antivortices) per unit cell, summing to 0. At the interstitials and saddles mz has the background sign, so small regions around them carry Q ≈ 0. Interwoven vortex and antivortex lattices with vanishing regional Q are therefore a property of any triangular skyrmion lattice's in-plane projection. Disordered textures must still satisfy the index sum, with fractional regional Q where the background is distorted. The paper does not mention this.

**Alternatives.** Geometric necessity (above) is the ordinary explanation for the presence of these structures, and it is consistent with what is shown.

**Standard practice.** Compare the reconstructions with an ideal-lattice reference (P-8).

**Strongest reading.** As written: vortex–antivortex structures appear in every reconstruction. Geometry requires this, so it is not evidence of a special role (F-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in all reconstructions, and required by the index theorem for any skyrmion lattice.

### D-02: Ordered states have vortices with vanishing Q

**Claim (verbatim).** "More notably, ordered states with higher topological charge saturation (Fig. 5b)… tend to manifest vortex-antivortex structures with vanishing topological charge." (Results, p. 5)

**Internal evidence.** Table I and Supp. Table I give regional Q for 4–8 hand-selected regions in one slice per state, with no rule for choosing or bounding the regions and no uncertainty (P-3, P-7, P-20, P-22). Mean |Q| (my calculation): 0.015 T D 0.195 (n = 8); 0.025 T D 0.136 (n = 5); 0.025 T O 0.033 (n = 4); 0.035 T O 0.140 (n = 5, values up to 0.38). The 0.035 T ordered state lies outside the claim, which is scoped to near-ideal lattices (Fig. 5b); the supplement puts it near the phase boundary (p. 15). (Corrected in Phase 7.) The "topological charge saturation" of each state is never given numerically (Q-6). All four regions in Fig. 5b lie at interstitial positions in the top-left corner, where D-01's derivation predicts Q ≈ 0 for a near-ideal lattice. Regional Q also depends on where each boundary is drawn (D-04).

**Literature.** None cited for the trend.

**Alternatives.** (1) Geometry: near-ideal lattices give near-zero Q at interstitials by construction (D-01). (2) Region selection and boundary choice. (3) Field differs between the main-text comparison (0.015 T D against 0.025 T O). None is excluded.

**Standard practice.** Identify all in-plane zeros automatically, integrate Q over a fixed-radius disc around each, and report distributions with uncertainty for each state and several slices (P-7, P-21).

**Strongest reading.** In the regions selected in one ordered 0.025 T slice, |Q| ≤ 0.07, smaller than in most regions selected in the disordered slices; this is what geometry predicts for a near-ideal lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Table I; paper: Supp. Table I (column d); paper: Fig. 5b
- **Would settle it:** Q distributions of all in-plane zeros, with fixed integration regions, across many slices of each state, compared with an ideal-lattice reference.
- **Summary:** Consistent with the selected regions and with lattice geometry, but rests on four hand-picked regions in one slice without uncertainty.

### D-03: Inverse relation between total Q and vortex Q

**Claim (verbatim).** "As a result, we note an inverse relationship between the total topological charge of the skyrmion state and the topological charge of the vortex structures within the state." (Supp. p. 15)

**Internal evidence.** The total topological charge of no state is reported anywhere, so the relationship cannot be checked. With four states, a relationship would rest on four points.

**Literature.** [21] [C-001] reported "topological saturation" (63 %) for its reconstruction; this paper gives no equivalent.

**Alternatives.** As D-02.

**Standard practice.** Report both quantities, with uncertainties, per state (P-3, P-21).

**Strongest reading.** Not established; nothing narrower can be stated without the totals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Supp. p. 15; paper: Supp. Table I
- **Would settle it:** total Q (or topological saturation) and mean vortex |Q| for each state, with uncertainties.
- **Summary:** The total topological charge of the states is never reported, so the stated relation has no data.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03 (F-02, F-04, G-04)
- Registry changes made in this phase: none
