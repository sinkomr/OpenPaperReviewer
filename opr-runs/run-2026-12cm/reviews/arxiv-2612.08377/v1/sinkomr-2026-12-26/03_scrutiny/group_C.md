# Group C: constant-field reconstruction

### C-01: magnet spacing from geometry

**Check.** Sixteen 0.635 mm shims are 10.16 mm, exactly 40% of 25.4 mm, so experiment a at −40%, b at −20% (8 shims) and c at 0% share one magnet spacing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The shim arithmetic is consistent with the extraction points.

### C-02: equal shims keep the specimen centred

**Check.** With s_b and s_t the shim stacks, the specimen centre sits (s_b − s_t)/2 from the magnet midplane at any strain (platen walls assumed equal), so equal stacks keep it centred.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the geometry.

### C-03: reconstruction of constant-field behaviour

**Claim (verbatim).** "A post-processing strategy is introduced that reconstructs constant field material behavior from a sequence of standard compression tests." (Abstract, p. 2)

**Internal evidence.** Each curve rests on three points (0, −20, −40%), one from each experiment, joined by an unstated interpolation; the dense diamonds and dashes are interpolation, not data (Figs. 3d, 4d). The first point is the same run c in all cases. No direct test at a fixed magnet gap is compared with the reconstruction (P-20), although with a fixed gap being the thing emulated this is the natural check.

**Alternatives.** The construction assumes the force at a given strain and gap does not depend on the history that led there. Viscoelasticity, Mullins softening and the field-history memory the paper itself describes (p. 3) would break this: the specimen reaching point 3 saw a weaker field on the way than a fixed-gap test would.

**Strongest reading.** Three points at equal magnet spacing and different strains can be assembled from three shim settings; in scenario 2 they are also equally centred. In scenario 1 the offset changes from point to point (0, 2.5, 5.1 mm). The result is an estimate of the fixed-gap load curve, not a validated material response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5, Figs. 3–4
- **Would settle it:** one experiment with the magnet gap held fixed during compression, overlaid on the reconstructed curve.
- **Summary:** A three-point, unvalidated estimate of the fixed-gap curve; history independence is assumed.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
