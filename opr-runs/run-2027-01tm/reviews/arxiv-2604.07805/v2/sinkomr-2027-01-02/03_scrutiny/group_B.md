# Phase 3: Group B: Calculated singularities and topology

### B-01: Locally flat bands along U-K

**Check.** In Fig. 1e the topmost occupied band stays at E_B ≈ 0.12-0.14 eV between U and K, and Fig. 2g shows the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in two panels.

### B-02: The U-K flat segment produces the near-E_F hump

**Claim (verbatim).** "one of such local flat bands (purple arrow) produces the hump near EF" (p. 5, Fig. 1e,f)

**Internal evidence.** Fig. 1e shows band 16 level along U-K at about 0.12 eV; Fig. 1f shows a DOS hump at 0.1-0.2 eV. No band- or momentum-resolved DOS links them. The same band ranges from about 0.05 to 0.5 eV along the rest of the path, and the hump is low compared with the main peaks.

**Literature.** No source is needed or cited.

**Alternatives.** Other states at the same energy: parts of bands that cross E_F, and band 16 away from U-K. U-K is a short line, which by itself occupies no volume of the zone.

**Standard practice.** P-26: attributing a DOS feature needs a decomposition over k or an isosurface.

**Strongest reading.** The calculation has both a locally level band along U-K and a modest DOS hump at about the same energy. That the first produces the second is plausible and not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f
- **Would settle it:** DOS restricted to a momentum region around U-K, compared with the total.
- **Summary:** Coincidence in energy is shown; the causal link is not.

### B-03: Type-I SPs at L and type-II SPs at W (DFT)

**Claim (verbatim).** "SPs at the L point characterized by opposite band velocities along two orthogonal momentum cuts … are identified for bands numbered as 2, 4, 12, 14, and 16 … Similar SP characteristics are found at the W point for bands 4 and 6" (p. 5, Fig. 1e,g)

**Internal evidence.** Fig. 1e,g shows, at the marked L and W points, curvature of opposite sign along two paths; band 4 is clear: a maximum along Γ-W at W and a minimum toward U and L. Symmetry at L (inversion, threefold axis) and W (-42m) removes any linear term, so these are stationary points. SM §4 is not available.

**Literature.** The type-II definition (saddle at K ≠ -K) is that of Yao and Yang [C-004] and Meng et al. [C-005], both written for two-dimensional models.

**Alternatives.** An extremum misread as a saddle because only two cuts are shown; for band 4 the third direction follows by symmetry only at L.

**Standard practice.** P-24: a Hessian with its three eigenvalues would settle the classification.

**Strongest reading.** The calculated bands have stationary points with mixed curvature at L and W, which match the paper's type-I and type-II labels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,g; C-004; C-005
- **Summary:** Curvature signs in Fig. 1e,g and symmetry support it.

### B-04: SPs at U and K in CsBi2

**Claim (verbatim).** "These SPs are present not only at the TRIM point L (0.5, 0.5, 0.5), but also at non-TRIM points, such as W (0.5, 0.25, 0.75), U (0.625, 0.25, 0.625), and K (0.375, 0.375, 0.75)" (p. 5, Fig. 1e)

**Internal evidence.** Black dots at U and K in Fig. 1e sit at extrema of the W-U-K path. In the same figure bands arrive at K from Γ with nonzero slope.

**Literature.** Ref. [62] classifies K and U in this space group as noncritical singularities, with nonvanishing gradient along one direction, and calls one type an in-plane saddle [C-001]. Page 7 of the paper itself calls the U-point one "a noncritical SP".

**Alternatives.** Path extrema that are not stationary points of the three-dimensional dispersion.

**Standard practice.** P-24. The little group at U and K allows a velocity along its twofold axis. Reviewer's model calculation gives a nonzero gradient there (block A-02). The W part of the sentence stands (B-03).

**Strongest reading.** Saddle points at L and W; at U and K, noncritical points that are stationary in two directions only. No conclusion depends on U or K being full saddle points: L and W carry the type-I and type-II claims.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-001
- **Would settle it:** DFT group velocity at U and K.
- **Summary:** U and K have a nonzero gradient (noncritical points); the L and W saddle points are unaffected.

### B-05: One logarithmic DOS spike from degenerate SPs

**Claim (verbatim).** "the SPs at the same energy (U2 and K2, L4 and W4) generate one single logarithmic spike in the DOS [Fig. 1(f)]" (p. 5, Fig. 1f)

**Internal evidence.** Fig. 1f shows finite peaks; no fit of their shape and no decomposition is given. The pairs named are U2/K2 and L4/W4.

**Literature.** Van Hove's 1953 paper [3] was not opened here. Ref. [62] states that in three dimensions saddle points form finite cusps with divergent derivatives, and that for in-plane saddles with linear dispersion (K and U) the two-dimensional logarithm is quenched [C-001]. The paper itself says 3D saddle points typically do not cause a DOS divergence (p. 3).

**Alternatives.** Peaks from the flat segments joining these points, which give large but finite DOS.

**Standard practice.** P-13, P-26. U2 and K2 are symmetry partners in the noncritical class, so they give no logarithm. The authors could reply that the sentence is hedged ("might produce" in ref. [3]) and that nearly level L4-W4 could mimic a higher-order point; no line shape is shown for that. Two isolated 3D saddle points at one energy add two cusps and do not make a logarithm.

**Strongest reading.** The DFT DOS has finite peaks near the energies of these points. An effective quasi-2D enhancement from nearly level segments is possible and would need to be shown. The abstract and conclusion (pp. 2, 8) claim only an enhancement, not a logarithm, so they stand once the word is dropped.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, p. 3; C-001
- **Would settle it:** Momentum-resolved DOS and a fine-mesh fit of the peak line shape.
- **Summary:** 3D critical points of the kind shown give no logarithmic spike; conclusions claim only an enhancement.

### B-06: SP energies match DOS spikes

**Check.** The black-dot energies in Fig. 1e (about 0.5, 0.7, 1.6, 2.45, 3.0, 3.4, 4.05 eV) lie near arrowed peaks in Fig. 1f. Proximity does not show that the points cause the peaks (B-02, B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Energies agree within reading error for most arrows.

### B-07: Flat segments join degenerate SPs

**Check.** In Fig. 1e band 4 varies by about 0.1 eV between L and W, and band 2 by about 0.1 eV between U and K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dispersion is small on both segments.

### B-08: Only band 8 is Z2-trivial

**Claim (verbatim).** "our calculation of Z2 topological indices (Table. 1) for the occupied bands [58–60] indicates that only band 8 is trivial and all others are nontrivial with nonzero Z2 indices" (p. 5, Table I)

**Internal evidence.** Table I's 'Product of parity' columns are the running product of the parity columns over bands up to each row (checked for all eight rows), so the Z2 column belongs to the filled set up to band n, not to band n. Applying the same formula to each row's own parities gives a nontrivial result for all eight, including band 8: (1;111). Fig. 1e shows bands 2-4, 6-8, 10-12 and 14-16 joined at X and bands 4-6 and 10-12 at Γ, so most of these sets have no gap above them.

**Literature.** The Fu-Kane invariant is defined for occupied bands separated from the rest by an energy gap [C-011]. X of space group 227 carries a symmetry-enforced fourfold degeneracy [C-002].

**Alternatives.** The authors could reply that the sentence says "for the occupied bands" and the table header says "Product of parity", so "band 8" means filling through band 8. Even then, fillings up to bands 2, 6, 10 and 14 cut a Dirac point and have no defined invariant; Table I's X parities are opposite within each joined pair, as this implies.

**Standard practice.** P-15, P-25.

**Strongest reading.** Where a gap can exist, the table gives (0;000) for filling through band 8 and (1;000) for filling through bands 12 and 16 (gap at all k not shown for the last two).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1e; C-011; C-002
- **Would settle it:** Invariants listed only for isolated band groups, with the direct gap shown.
- **Summary:** The tabulated values are cumulative and mostly across gapless fillings.

### B-09: The flattened bands are topological

**Claim (verbatim).** "suggesting that the flattened bands along U2-K2, L4-W4, U10-K10, and U16-K16 paths are topologically nontrival" (p. 5; title; abstract; conclusion (iii))

**Internal evidence.** The argument is that all bands but 8 are nontrivial (B-08). Regrouping Table I into connected sets (Fig. 1e): the set {2,4,6,8}, which holds the L4-W4 and U2-K2 segments, has (0;000). The set {14,16}, which holds the U16-K16 segment, also has (0;000) if it is gapped from band 12 (a small gap appears in Fig. 1e, not checked over the zone). Only {10,12}, holding U10-K10, gives (1;000), under the same proviso. A flat segment of one band has no Z2 index of its own.

**Best reply from the paper.** Rows 16 and 12 read (1;000). If the direct gap above band 16 is open everywhere, that gap, just above the U16-K16 segment, is Z2-nontrivial; this is a common way to label a band topological, and SM §5 may argue it. It is a property of the gap, which the main text does not show to be open over the zone, and it does not help the L4-W4 bridge of the title and conclusion (iii): {2,4,6,8} is bounded by trivial fillings.

**Literature.** Gap requirement: [C-011]. No source gives a topological index to a momentum segment.

**Alternatives.** The nontrivial entries reflect the parity sum over all lower bands, not a property of the flat segment. Another diagnostic (Wannier obstruction, fragile topology) might be in SM §5, which is not available.

**Standard practice.** P-25: a topological flat-band claim needs an isolated band or band group, or an obstruction argument for it.

**Strongest reading.** The calculation has locally level bands. Table I does not show that they are topologically nontrivial; for the set holding the bridging L4-W4 segment (and U2-K2) it gives a trivial index.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1e; C-011
- **Would settle it:** Z2 or symmetry-indicator analysis of each isolated band group, or a demonstrated Wannier obstruction.
- **Summary:** The table gives a trivial index for the set holding the bridging flat band; U-K segments are at best conditionally nontrivial.

### B-10: SOC sharpens DOS peaks

**Claim (verbatim).** "SOC induces orbital hybridizations that effectively produce sharper DOS peaks compared to the SOC-free case" (p. 5)

**Internal evidence.** The comparison is in SM §6.

**Literature.** Not testable from the main text.

**Alternatives.** A different number of bands or broadening could change peak sharpness.

**Standard practice.** P-13, P-26.

**Strongest reading.** None from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** DOS with and without SOC at equal mesh and broadening.
- **Summary:** Evidence is only in the missing SM §6.

### B-11: Topology and SOC are essential

**Claim (verbatim).** "The interplay of non-trivial topology and strong SOC is thus essential for the observed electronic singularities" (p. 5)

**Internal evidence.** No calculation isolates the effect of band topology on the DOS. The TB model without SOC already has an ideal flat band and saddle points (Fig. 1c), so singularities do not require SOC.

**Literature.** None cited.

**Alternatives.** Lattice geometry and orbital content would produce flat segments whatever the invariant.

**Standard practice.** P-10: 'essential' needs a comparison in which the ingredient is removed.

**Strongest reading.** SOC changes which segments are flat and where the saddle points lie (Fig. 1c,d). The abstract and conclusion (pp. 2, 8) claim no necessity of topology, so they stand if "essential" is dropped.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09, B-10
- **Basis:** paper: Fig. 1c,d, Table I
- **Would settle it:** A model in which topology is switched while the dispersion near the singularities is held fixed.
- **Summary:** No test shows topology is needed for any singularity.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-09
- Registry changes made in this phase: none
