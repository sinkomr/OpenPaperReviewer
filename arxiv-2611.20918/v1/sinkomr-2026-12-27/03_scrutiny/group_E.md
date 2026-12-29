# Group E: scope

### E-01: averaging depth O(a)

**Claim (verbatim).** "FF-TFM only provides an average stiffness for a layer at the top of the substrate with a thickness of O(a)." (Sec. III)

**Internal evidence.** Asserted, in the paragraph that states the homogeneity assumption as a limitation. The fit excludes r < 16 µm ≈ 2a (Sec. II.B). A first-order calculation for a top layer of thickness h (05_methods, Topic 4) gives its weight in the fitted F̂: 0.12 (h = 4 µm), 0.30 (8 µm ≈ a), 0.56 (16 µm), 0.79 (32 µm). Half of the weight lies within about 13 µm (1.6a) and 80% within about 32 µm (4a), for a field 243 µm wide.

**Literature.** A silicone gel modulus varying over about 20 µm from the surface has been reported [C-005].

**Alternatives.** The depth follows the radii of the fitted tracers. For a 120 µm field the half-weight depth is about 9 µm; a wider field or a larger exclusion radius makes it deeper.

**Standard practice.** No layered or graded sample was measured (P-27). The calculation is linear in the modulus contrast.

**Strongest reading.** With the paper's exclusion radius and field, FF-TFM returns a depth-weighted average whose half-weight depth is of order a, with a long tail (a fifth of the weight below about 4a). The depth is set by the fitted radii, not by the contact radius itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B (r < 16 µm), Sec. III
- **Would settle it:** Measure a bilayer of known top-layer thickness at several Rex.
- **Summary:** Of order a for the radii fitted here, with a long tail; the fitted radii set the depth.

### E-06: profiling with normal force

**Claim (verbatim).** "Heterogenous stiffness profiles can thus be probed by performing FF-TFM as a function of normal force" (Sec. III)

**Internal evidence.** Asserted, as an outlook. No layered or graded sample was measured. At a fixed exclusion radius and field, the calculation of Topic 4 (point force, weak contrast) has no dependence on normal force: the load changes the contact radius, which does not enter the far-field fit.

**Literature.** None needed.

**Alternatives.** Scaling the exclusion radius with a would change the depth, but only as far as a changes with load. The paper does not propose this.

**Standard practice.** A depth-profiling claim is shown on a sample of known profile (P-27).

**Strongest reading.** Profiling would need the exclusion radius and field to be varied; normal force alone is not shown to do it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B (r < 16 µm), Sec. III
- **Would settle it:** A bilayer measured at several normal forces with the fitted radii fixed.
- **Summary:** Not shown; at fixed fitted radii, load should barely change the sampled depth.

### E-02: unaffected by surface tension and roughness

**Claim (verbatim).** "Our technique is not affeectd by these issues." (Sec. III)

**Internal evidence.** The preceding sentences name surface tension with small probes and roughness changing contact area and adhesion. Far-field fitting does not depend on contact area or adhesion.

**Literature.** Surface tension governs small soft contacts [C-006]; silicone gels also show strain-dependent surface stress [C-012], which acts on the whole surface, not only the contact.

**Alternatives.** Surface elasticity of modulus Ys changes far-field in-plane response by order Ys/(μr); Ys is not measured here.

**Standard practice.** Only one large probe (R = 40 µm) and smooth surfaces were used.

**Strongest reading.** Contact-local effects do not enter the far-field fit; surface elasticity remains untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-012
- **Would settle it:** Repeat with a much smaller probe or smaller fitted radii.
- **Summary:** Contact effects drop out; free-surface stress is not excluded.

### E-03: any probe shape, contact details ignorable

**Check.** Follows from St. Venant for r much larger than the contact size, if total tangential force is known. Irregular contacts were not tested; small sizes relative to the field are required.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** One experiment with a non-spherical probe.
- **Summary:** Sound in principle for compact contacts; untested.

### E-04: reported 100:1 values spread

**Check.** Norman et al. give 0.1 kPa by nano-indentation and 41 to 245 kPa by AFM, each citing primary work [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** The review says this; primary sources not opened.

### E-05: a contact-model-free route

**Check.** B-02 and C-01 establish a working route for flat, transparent elastomers with 38-220 kPa moduli; the averaging depth follows the fitted radii (E-01) and slip precision is limited (D-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 1, 4, 5
- **Summary:** Demonstrated as a route for this material class.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
- Phase 7: E-01 split into E-01 and E-06
