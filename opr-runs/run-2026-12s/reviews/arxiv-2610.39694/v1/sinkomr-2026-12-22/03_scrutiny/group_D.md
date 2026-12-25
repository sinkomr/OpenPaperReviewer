# Group D: Lattice matching

### D-01: Chain spacing matches within 1%

**Claim (verbatim).** "the one-dimensional (1D) transition-metal atomic chains unique to the A15 structure exhibit a near-perfect lattice match (mismatch < 1%) with graphene edges." (Abstract; p. 5; Conclusions)

**Internal evidence.** The paper does not measure a; it takes 4.95 Å from [42] (not accessed). Recomputed from Fig. 3a with d = λ/(2 sin θ), λ = 1.5406 Å, a = d·√(h²+k²+l²): peak A 35.68° → 5.03 Å; peak B 39.94° (210) → 5.04 Å; the weak 43.9° peak (211) → 5.05 Å. Chain spacing a/2 = 2.52 Å against 2.46 Å is 2.4%. Reading uncertainty ±0.1° gives a = 5.02–5.06 Å and 2.0–2.8%. A mismatch below 1% needs a ≤ 4.97 Å, i.e. (200) at ≥ 36.13°, 0.45° above the data. The hcp reference lines match the observed hcp peaks, so there is no comparable zero shift. The red A15 lines drawn in Fig. 3a sit at 36.03/40.46/44.52°, which is a = 4.98 Å, giving 1.2%.

**Alternatives.** θ–2θ XRD measures out-of-plane spacing; compressive stress, reported for sputtered Mo–Re [C-001], could make the in-plane a smaller. About 1.4% anisotropy between 5.04 Å and the 4.97 Å needed would be required. It is not impossible: if the stress-free a were the card value 4.98 Å, an out-of-plane 5.04 Å (+1.2%) in an isotropic biaxially compressed film (assumed Poisson ratio 0.3) would put the in-plane value near 4.91 Å. That takes several GPa of stress and a particular stress-free a, and neither is measured. The paper itself assumes a cubic cell (a = b = c, p. 5), and under that assumption its peaks contradict 4.95 Å.

**Literature.** Matching also needs a particular in-plane alignment of grain and etched edge, which is not shown.

**Strongest reading.** For an assumed a = 4.95 Å the arithmetic gives 0.6%; the measured films give about 2.4%.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** In-plane lattice constant of the contact metal from grazing-incidence XRD or nanobeam diffraction.
- **Summary:** The paper's own XRD peaks give a ≈ 5.04 Å, hence 2.4% mismatch; even its reference card gives 1.2%.

### D-02: Armchair registry

**Claim (verbatim).** "for the armchair edge, the diagonal atomic arrangement in the A15 (110) plane also demonstrates excellent registry." (p. 6, Fig. 5e,f)

**Internal evidence.** Spacing a√3/2 = 4.29 Å (a = 4.95) gives 0.6% against 4.26 Å; a = 5.04 Å gives 4.36 Å, 2.5%. The row in Fig. 5b is corner and body-centre (2a) sites, not the chains the paper credits. **Strongest reading.** A 2a-site row is within a few percent of the armchair period.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 5b
- **Would settle it:** As for D-01.
- **Summary:** 2.5% with the measured a, and the atoms matched are not the 1D chain atoms.

### D-03: hcp has no <1% row

**Claim (verbatim).** "none of the possible atomic configurations in the hcp phase achieve a mismatch below 1% for any crystal plane." (p. 6, Fig. 5e)

**Internal evidence.** Recomputed minima: (0001) 2.4% (√3a vs 2×2.46 Å), (10-10) 5.3%. Only two planes were examined. **Strongest reading.** Among the rows in Fig. 5c,d none is below 1%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c-e
- **Would settle it:** State the claim for the planes examined.
- **Summary:** True for the two planes and rows tried (best 2.4%), not shown for any plane.

### D-04: Commensurability as origin

**Claim (verbatim).** "This remarkable real-space structural commensurability constitutes one of the key factors of the highly transparent superconducting contacts formed at the A15-MoRe/graphene interface." (p. 6; Conclusions 'rooted in its unprecedented compatibility')

**Internal evidence.** With a = 5.04 Å, A15 chain–zigzag mismatch is 2.4%, the same as the best hcp row (2.4%), so the contrast that carries the argument disappears. No image shows chains aligned with an edge; CF4-etched edges in polycrystalline contacts have uncontrolled relative orientation. No experiment varies commensurability.

**Alternatives.** Orbital chemistry independent of lattice period; calculations find strong d–p hybridisation at bcc-Mo–graphene edge contacts [C-003]. That model strains Mo to remove its 4% mismatch, so it does not test whether mismatch matters.

**Strongest reading.** Some A15 rows have periods close to graphene's; relevance to transparency is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3a, 4g, 5
- **Would settle it:** Compare contacts on crystallographically defined zigzag and armchair edges, or an interface calculation versus mismatch.
- **Summary:** No orientation, interface phase or effect on transport is shown, and A15 is no better matched than hcp with the measured a.

### D-05: Fig. 5e against its equation

**Claim (verbatim).** "The minimum lattice mismatch 𝛿𝑚𝑖𝑛 is defined as follows" (p. 5, equation and Fig. 5e)

**Internal evidence.** d3 = a√2 = 7.00 Å: with n, m ∈ {1,2} the zigzag minimum is 42%; 5.1% needs 3 × 2.46 Å. The other points reproduce. **Strongest reading.** The equation holds with m up to 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e
- **Would settle it:** Correct the stated index range or the point.
- **Summary:** The d3 zigzag point (about 5%) requires m = 3, outside the stated n, m = 1, 2.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
