# Phase 3: Group D, Band topology and symmetry

### D-01: Z4 = 2

**Claim (verbatim).** "Evaluating the symmetry indicator Z4 = ∑TRIM(n+ − n−)/2 (mod 4) yields Z4 = 2 [15]" (Abstract; Sec. 3)

**Assessment.** The counts n+/n- are of states (68 + 40 = 108). The indicator is the sum over TRIM of (n- - n+)/2 with n counting Kramers pairs [C-001], or one quarter of the sum of (n+ - n-) over states [C-003]. Recomputed: sum(n+ - n-) = 28 (Γ) + 3×16 (M) + 0 (A, 3L) = 76. Divided by 4 gives 19, Z4 = 3 mod 4 (Z4 = 1 with the opposite sign convention). The paper's division by 2 gives 38 ≡ 2. Also Z4 = 2 is even and implies ν0 = 0 [C-001], so the pair (Z4 = 2, ν0 = 1) cannot both hold. The indicator further presumes a band set satisfying compatibility relations (D-03).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 3; C-001; C-003
- **Would settle it:** Recompute with the correct normalization and state for which band set the indicator is defined.
- **Summary:** The formula halves instead of quartering for state counts; the paper's counts give an odd value.

### D-02: Strong index

**Claim (verbatim).** "corresponding to the strong topological index ν0 = 1 and precluding an atomic-insulator description" (Abstract; Sec. 3)

**Assessment.** Fu-Kane product from the counts: Γ has 20 odd Kramers pairs (+1); each M has 23 (-1); A and L have 27 each (-1, four points, +1). Product -1, so ν0 = 1 for the 108-band set. It does not follow from Z4 = 2. The paper also says compatibility along Γ-A cannot be met by an isolated filled set; then the index is not a bulk invariant of this metal [C-004]. Narrower statement established: the parities of the lowest 108 states give an odd product, given the quoted counts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-001; C-004
- **Would settle it:** Show a continuous direct gap (curved chemical potential) for the chosen band set, or drop the index.
- **Summary:** The parity counts do give an odd Fu-Kane product for 108 bands, but not from Z4 = 2, and TiAs has no isolated band set.

### D-03: Symmetry-enforced semimetal

**Claim (verbatim).** "band compatibility relations along the Γ–A line cannot be satisfied by an isolated set of filled bands, rigorously confirming TiAs as a symmetry-enforced topological semimetal" (Sec. 3; Conclusion)

**Assessment.** No irrep labels, compatibility table or output of irvsp/irrep is shown, and there is no supplement. Fig. 4a,b show metallic bands crossing EF, which is consistent with but does not prove an enforced crossing at filling 108.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. 3
- **Would settle it:** List the irreps at Γ and A and along Γ-A for the bands near EF.
- **Summary:** No irreducible representations or compatibility table are given.

### D-04: Fourfold zone-boundary plane

**Claim (verbatim).** "the nonsymmorphic {C6z|τ} screw symmetry enforces pairwise band sticking across the entire kz = π/c (A–L–H) zone-boundary plane, yielding fourfold-degenerate Dirac nodes" (Abstract; Sec. 1; Sec. 3; Conclusion)

**Assessment.** Without spin-orbit coupling the whole face is fourfold; with it, the splitting vanishes only on the A-L lines [C-002]. A numerical check made in this review (P63/mmc operations, spin-1/2, time reversal times inversion) gives minimum degeneracies of 4 at A, L and along A-L, and 2 at H, along A-H and at a general point of the face. Established: fourfold states at A, L and along A-L. Another source opened here words the SG 193/194 assignment of A-L and A-H ambiguously [C-005]; the calculation and C-002 agree on A-L.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: Fig. 4h
- **Would settle it:** Plot SOC bands along L-H or A-H showing the splitting.
- **Summary:** With spin-orbit coupling the fourfold degeneracy is protected at A, L and along A-L, not on the whole plane.

### D-05: Node at A

**Claim (verbatim).** "The lowest-energy crossing is pinned at the A point at E − EF = −0.14 eV" (Sec. 3, Fig. 4b)

**Assessment.** Fig. 4b shows a fourfold point at A near -0.14 eV. It also shows one at A near -0.95 eV, so it is not the lowest; presumably 'closest to EF below it' is meant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Reword.
- **Summary:** A node at A near -0.14 eV is shown, but lower crossings exist.

### D-06: Ti 3d dominance

**Check.** The colour projection in Fig. 4a is predominantly Ti-like near EF and As-like deeper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The orbital projection shows this.

### D-07: Band inversion

**Claim (verbatim).** "an inverted As 4p band disperses upward into the Ti 3d manifold, producing an orbital band inversion that underpins the multi-band crossings resolved experimentally near −0.5 eV" (Sec. 3, Fig. 4a)

**Assessment.** Fig. 4a does not mark an inverted band or a reference ordering, and Fig. 3b does not resolve crossings near -0.5 eV (C-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 3b
- **Would settle it:** Show parity/orbital order at Γ with and without the hybridization.
- **Summary:** No inversion is identified in the figure and the experimental crossings are not resolved.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
