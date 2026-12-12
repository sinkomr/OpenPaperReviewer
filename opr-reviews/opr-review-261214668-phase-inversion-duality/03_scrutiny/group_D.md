# Group D: Duality and matching lattices

Re-read: pp. 2-3 (Eq. 2 and the duality section), Fig. 2(a)-(b) at 250 dpi, SM V (derivation), SM IV and Fig. S9, p. 4 discussion. Reviewer derivation used below: if s(p) is any self-dual curve, s(q) s(1-q) = h, and the two branches are the same curve shifted in opposite directions, sigma~heat(p) = s(p - D) and sigma~cool(p) = s(p + D), then sigma~heat(p) sigma~cool(1-p) = s(p - D) s(1 - p + D) = h for every p and D, and the sqrt(h) crossings are 1/2 + D and 1/2 - D, summing to 1.

### D-01: The heating-cooling product equals h

**Claim (verbatim).** "This 180o rotation symmetry between the heating and cooling curves for a given scan rate implies σ̃heat (p, h) · σ̃cool (1 − p, h) ≈ h. (2) The realization of this relationship can be seen as the nearly flat line at the bottom of Fig. 2 (a)." (p. 2)

**Internal evidence.** In Fig. 2(a) the product curves for all seven rates lie between roughly 4e-4 and 6e-4 across 0 < p < 1 on a log axis spanning three decades, against a single-branch variation of ~2000. No uncertainty or quantitative deviation is given (P-18, P-21). The product equals h at p = 0 and p = 1 by the normalization, so the content is in the middle of the range. The assumption of temperature-independent h (A-04) enters directly: the two branches reach a given p at temperatures several kelvin apart, and the insulating-phase conductivity of VO2 is thermally activated; the size of this effect is not estimated (Q-10).

**Literature.** Not needed for the observation.

**Alternatives.** None needed for the claim as an empirical regularity of the plotted curves.

**Standard practice.** The deviation of the product from h with an uncertainty (P-18).

**Strongest reading.** As claimed, within the resolution of the plot.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Eq. 2

### D-02: Heating and cooling pass through phase-interchanged microstructures

**Claim (verbatim).** "Thus the nearly flat line in Fig. 2 (a) implies that the heating and cooling transitions obey duality, viz., they proceed through statistically equivalent microstructures with the role of metallic and insulating regions interchanged." (p. 3; abstract)

**Internal evidence.** The only evidence is D-01. No image of either microstructure is presented; the simulated microstructures of Fig. 4(b) are constructed to reproduce the curves (F-03). The theorem (SM V) runs one way: phase-interchanged, isotropic 2D media obey the product relation. The paper reads it in the converse, which the theorem does not provide. The preconditions (checklist A-1) are assumed, not checked: strictly 2D conduction (thickness not measured, A-01), statistical isotropy (vdP averaging only, P-29), T-independent sigma_I and sigma_M (A-04), and a phase-fraction scale that treats p and 1 - p alike (A-03).

**Literature.** Mendelson [C-002] states the relation, including that without statistical isotropy the x-conductivity of one medium pairs with the y-conductivity of its dual. Keller [C-001] read at abstract level; Dykhne [C-003] not reached. Lin et al. [C-010], who imaged V2O3, found more nucleation sites on warming than on cooling at the same minority fraction, i.e. the two directions were not statistically phase-inverted there.

**Alternatives.** (i) The derivation above: any near self-dual quasistatic curve (which Fig. 2 shows the loops approach, D-03) with branches displaced symmetrically by a rate-dependent amount satisfies Eq. 2 and pc1 + pc2 = 1 exactly, whatever the microstructures. A symmetric probe lag (B-03) produces exactly such a displacement. (ii) Approximate Eq. 2 is also what a GEM-like pair with pc2 = 1 - pc1 gives (C-02), so any data well described by such a pair will show it. The paper does not test either against the microstructural reading.

**Standard practice.** An independent line of evidence for the microstructure (P-11): spatially resolved imaging on both branches at matched p and 1 - p, or a test that breaks the symmetric-shift alternative (e.g. hold-and-relax data, B-03). Replication on a second film of the same thickness (P-60).

**Strongest reading.** The narrower statement that stands: the measured heating and cooling curves obey the Keller-Dykhne-Mendelson duality relation empirically (D-01). That they arise from statistically phase-interchanged microstructures is consistent with this but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), p. 3, SM V; C-002; C-010
- **Would settle it:** imaging of the metallic/insulating texture in the contacted region during heating at p and cooling at 1 - p, with a statistical comparison (e.g. two-point or cluster statistics) of the inverted images.

### D-03: Approach to self-duality

**Check.** The paper hedges ("seem", "suggesting") and later states "we do not actually observe this phase-inversion symmetric percolation" (p. 4). Fig. 2(b) shows both thresholds approaching 0.5 at low rates. The hedged claim matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Thresholds sum to one

**Check.** Fig. 2(b) stars (from sigma~(pc) = sqrt(h)) give pc1 + pc2 between about 0.98 and 1.02 at all seven rates. As an observation this holds; its evidential weight is taken up in D-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Matching lattices as independent evidence

**Claim (verbatim).** "Quite remarkably, Fig. 2 (b) provides an independent motivation for the mapping to the square lattice ... implying that the percolation transitions while cooling and heating essentially occur on phase-interchanged dual lattices [85]." (p. 3; abstract)

**Internal evidence.** pc is defined by sigma~(pc) = sqrt(h). If Eq. 2 holds, sigma~heat(pc2) = sqrt(h) gives sigma~cool(1 - pc2) = h/sqrt(h) = sqrt(h), so pc1 = 1 - pc2. The sum rule is therefore an algebraic consequence of Eq. 2 and the threshold definition, not independent of it. The GEM thresholds sum to 1 by construction (C-02, C-04). Fig. 2(b) thus restates D-01.

**Literature.** The Sykes-Essam relation for matching lattices [C-007, metadata only] is stated in Mendelson 1997 [C-008]. That relation concerns geometric thresholds of two lattices; nothing in the paper establishes that the films' heating and cooling realize a lattice and its matching lattice, beyond the "as if" analogy.

**Alternatives.** The symmetric-shift alternative (D-02) gives pc1 + pc2 = 1 without any lattice structure.

**Standard practice.** An observable that tests matching lattices independently of Eq. 2, e.g. geometric thresholds from imaging on both branches.

**Strongest reading.** The sqrt(h)-crossing thresholds sum to ~1, as Eq. 2 requires; this is analogous to, not evidence for, percolation on matching lattices.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 3 definition sigma~(pc) = sqrt(h), Eq. 2, Fig. 2(b) and caption
- **Would settle it:** threshold estimates from a quantity not tied to Eq. 2, such as geometric connectivity measured by imaging on each branch.

### D-06: Thicker film behaves differently

**Check.** Fig. S9(c) shows a ~100 nm film at 2 K/min whose heating and cooling sigma~(p) nearly coincide, are strongly asymmetric about p = 0.5 (GEM pc = 0.8875) and rise from ~7e-3 at p = 0 (read from the plot), i.e. a contrast about fifteen times smaller than the 40 nm film. The comparison claim holds. As a control for two-dimensionality it is confounded: one film, one rate, different h and possibly different quality (P-61, P-62); see G-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (G-01), D-06 (G-01)
- Registry changes made in this phase: none
