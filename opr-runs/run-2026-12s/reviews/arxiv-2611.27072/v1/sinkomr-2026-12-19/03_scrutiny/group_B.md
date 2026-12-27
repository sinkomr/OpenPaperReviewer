# Group B: Structure

### B-01: Same hexagonal NiAs-type structure for all three routes

**Check.** Table I gives the same space group P63/mmc, Z = 2 and lattice parameters within 0.06% in a and 0.67% in c for the three crystals; Tables II, VI, IX place Cr on 2a and Sb on 2c (Sb z = 0.75 in Table II is an equivalent setting, see Q-11); bond lengths in Tables V, VIII, XI follow from the lattice parameters (Sb-Cr = √(a²/3 + c²/16): 2.7377, 2.7345, 2.7401 Å recomputed, against 2.73768, 2.7345, 2.74015 in the tables; Cr-Cr = c/2: 2.7170, 2.7083, 2.72635 recomputed against the tables). R(F) is 0.011-0.020. Goodness of fit is 1.37-1.68 and the site occupancies are listed as 1 (not stated as refined), so the data fix the structure type but not the composition at the percent level. HAADF-STEM and SAED (Fig. 2) are consistent with the same structure. The NiAs-type structure is the established one [C-002, C-005].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Same space group and structure in Table I, with refinement indicators consistent with a good fit and bond lengths that recompute.

### B-02: In-plane variation below 0.06%, c-axis variation about 0.67%

**Check.** From Table I: (4.1171 − 4.1148)/4.1148 = 0.056% for a, and (5.4527 − 5.4166)/5.4166 = 0.667% for c. Both agree with the text. The c differences are far larger than the quoted standard uncertainties: Sb-flux against Bi-flux 0.0174 Å (11σ), CVT against Sb-flux 0.0187 Å (37σ). The comparison mixes crystals measured at the temperatures that Table I and Sec. II disagree about (B-06), so it is arithmetically right but not shown to be like for like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both percentages recompute from Table I; the comparison inherits the temperature question of B-06.

### B-03: c-axis particularly sensitive to growth conditions

**Claim (verbatim).** "These observations suggest that the crystallographic c-axis is particularly sensitive to growth conditions, potentially reflecting subtle differences in stoichiometry, defect concentrations, or residual strain." (Sec. III A, p. 5)

**Internal evidence.** One crystal per route, with c = 5.4340(4), 5.4166(15) and 5.4527(3) Å. Occupancies are fixed at 1; no composition data (the EDX named in Sec. I is not shown). Table I gives 250 K for the CVT crystal, where the text gives 120 K.

**Literature.** The lattice of CrSb changes with temperature through the Cr moment, anisotropically [C-006, abstract only]; the size of the effect between 120 K and 250 K was not reached. Other labs report c = 5.469(3) Å from powder data for a CVT sample [C-005] and a = 4.12 Å for a self-flux sample [C-001]; these are different samples and temperatures.

**Alternatives.** Temperature mismatch (if Table I is right), composition (Cr deficiency or Bi or Sb inclusion), twinning or absorption systematics at µ ≈ 23 mm⁻¹, and crystal-to-crystal scatter within a route. Nothing in the paper excludes any of them.

**Standard practice.** The same temperature for all crystals, refined occupancies, composition by a second method and several crystals per route (P-25, P-26). The claim is worded as a suggestion.

**Strongest reading.** The three crystals measured differ in c by up to 0.67%, by amounts far above the refinement uncertainty; the cause is not established, and the CVT value may include a temperature effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Table I, p. 3; Sec. II, p. 2; C-006
- **Would settle it:** SC-XRD at one temperature on several crystals per route, with refined occupancies and EDX or wavelength-dispersive composition.
- **Summary:** The c-axis differences are real for the three crystals; a growth cause is neither shown nor separated from temperature and crystal-to-crystal scatter.

### B-04: SAED lattice parameters agree with SC-XRD

**Check.** Differences of the SAED a against SC-XRD a: 4.13(1) against 4.1168 (1.3σ), 4.07(3) against 4.1148 (−1.5σ), 4.14(1) against 4.1171 (2.3σ), by combining the quoted uncertainties in quadrature. The agreement is within about 0.5% for each, which is the resolution of SAED, as the paper itself says. The calibration of the camera length is not described, and the patterns in Fig. 2 are not indexed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All three SAED values lie within 2.3σ of the SC-XRD values; the calibration is not described.

### B-05: Additional diffraction features in SAED and the precession image

**Check.** Fig. 2(b) shows weak spots between the strong reflections; Fig. 2(d) and (h) show many weak spots and diffuse arcs in addition to the strong six-fold pattern. This is an observation, described as such. It is not indexed or explained (superlattice reflections, double diffraction in the lamella, secondary phase, or a feature of the detector); the paper does not use it for any conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The extra weak features are visible in Fig. 2(b), (d), (h); their origin is not given and no conclusion rests on it.

### B-06: SC-XRD at T = 120 K

**Claim (verbatim).** "Structural characterization was performed using single-crystal X-ray diffraction (XRD) at T = 120 K." (Sec. II, p. 2)

**Internal evidence.** Table I, p. 3, lists the temperature as 120(2) K for the Sb-flux and Bi-flux crystals and "250.00" K for the CVT crystal. The bare "250.00" has no uncertainty and a different number format, which suggests an entry made by hand. Sec. III A treats the three lattice-parameter sets as comparable.

**Strongest reading.** The Sb-flux and Bi-flux data were taken at 120 K; for the CVT crystal the paper gives two temperatures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I (temperature row), p. 3; Sec. II, p. 2
- **Would settle it:** the data-collection temperature of the CVT crystal, from its reflection file or CIF.
- **Summary:** Table I gives 250 K for the CVT crystal against 120 K in the Methods; one of them is wrong and the c-axis comparison depends on which.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
