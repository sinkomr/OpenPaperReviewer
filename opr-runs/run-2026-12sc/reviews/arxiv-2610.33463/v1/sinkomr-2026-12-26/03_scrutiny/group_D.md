# Group D scrutiny

### D-01: Field suppression of the 8 K step

**Check.** Fig. 2c–f: the upper step moves down monotonically with field and is nearly gone at 2–3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Behaviour expected of a superconducting transition.

### D-02: Lower critical fields

**Check.** Fig. 5a,b fits reach 7.7 and 5.0 mT. They are consistent with the departure from linearity in Fig. 4c,d after the stated 1/(1−N) correction. No uncertainties are given and N is in the missing supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fits and data agree.

### D-03: Upper critical fields enhanced over the parent

**Check.** 50% points in Fig. 5c,d match Fig. 2c,d; fits give 0.91 and 2.3 T, against 0.41(1) and 0.70(2) T for the parent from mid-transition values in [16] [C-003]. The extrapolation uses data at T ≥ 2 K and the H⊥b fit crosses zero near 3.8 K, but the factor of 2–3 does not depend on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Enhancement is larger than any criterion or extrapolation effect.

### D-04: Orbital limiting

**Check.** 1.86 × 4.1 = 7.6 T, well above 0.91 and 2.3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hc2 is far below the Pauli field.

### D-05: Coherence lengths

**Claim (verbatim).** "The resulting coherence lengths are ξ ∥b (0) ≈ 19 nm and ξ ⊥b (0) ≈ 7.54 nm." (Sec. 2.4, p.19; Eqs. (11),(12); Table 1)

**Internal evidence.** Eq. (11) sets ξ∥b = [Φ0/(2πHc2⊥b)]^½ and Eq. (12) ξ⊥b = Φ0/(2πξ∥bHc2∥b). For H∥b the screening currents flow transverse to b, so Hc2∥b = Φ0/(2πξ⊥²) and Hc2⊥b = Φ0/(2πξ∥ξ⊥). Then ξ⊥b = [2.07×10⁻¹⁵/(2π × 2.3)]^½ = 12.0 nm and ξ∥b = 2.07×10⁻¹⁵/(2π × 0.91 × 12.0×10⁻⁹) = 30 nm. The paper's 19 and 7.5 nm have the two orientations interchanged in the construction. The parent column of Table 1 (21.7, 28.3 nm) uses [Φ0/2πHc2]^½ per orientation [C-003], a third convention.

**Literature.** Shang et al. define ξ(0) from each Hc2 separately [C-003].

**Alternatives.** No reading of Eqs. (11),(12) makes them consistent with the anisotropic GL relations.

**Standard practice.** Uniaxial GL relations (P-6); textbook.

**Strongest reading.** ξ along b is about 30 nm and transverse about 12 nm (within the uniaxial approximation). The ratio 2.5 and the reduction relative to the parent (37 and 22 nm by the same relations) survive.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (8),(11),(12); Table 1
- **Would settle it:** Recompute Table 1 with one convention for both compounds.
- **Summary:** The orientation assignment in Eqs. (11),(12) is reversed.

### D-06: Type-II

**Check.** Eq. (14) with κ = 30 and 13.5 reproduces Hc1/Hc2 = 0.0022 and 0.0085; both far exceed 0.71.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### D-07: Penetration depth enhanced 2.7-fold

**Claim (verbatim).** "whereas λ⊥b GL is enhanced by a factor of approximately 2.7." (Sec. 2.4, p.20; Eq. (15); Table 1)

**Internal evidence.** Eq. (10) with the paper's Hc1 and κ gives λ directly. H∥b: λ² = Φ0(ln κ + 0.5)/(4πHc1) = 2.07×10⁻¹⁵ × 3.90/(4π × 5.0×10⁻³), λ = 358 nm. H⊥b: with 3.10 and 7.7 mT, λ = 258 nm. The paper reports 256 and 646 nm from Eq. (15), which inherits the swapped ξ. Against the parent 238 nm (H⊥b) the change is about 1.1, not 2.7.

**Literature.** Parent values 229 and 238 nm are as in [16] [C-003].

**Alternatives.** None: the two routes must agree within GL.

**Standard practice.** Cross-check λ from Hc1 (P-6).

**Strongest reading.** λ for H∥b is larger than in the parent (≈1.5×); for H⊥b it is nearly unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (10),(14),(15); Figs. 5a,b
- **Would settle it:** Recompute λ from Eq. (10) with corrected ξ.
- **Summary:** The paper's own Hc1 gives about 260 nm where 646 nm is reported.

### D-08: Reduced superfluid stiffness

**Claim (verbatim).** "the substantially enhanced GL-derived penetration depth, λ⊥b GL , suggests an orientation-dependent reduction of the effective superfluid stiffness upon Pb substitution" (Sec. 2.4, p.20)

**Internal evidence.** Rests only on λ⊥b = 646 nm.

**Literature.** Not needed.

**Alternatives.** The value is an artefact of Eq. (15) (D-07).

**Standard practice.** Direct λ measurement, which the paper itself suggests.

**Strongest reading.** None for the stated orientation-dependent reduction of this size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Sec. 2.4, p.20
- **Would settle it:** Tunnel-diode or µSR λ.
- **Summary:** Its only input is contradicted.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
