# Phase 3: Group C, neutron diffraction

### C-01: field stabilizes selected domains

**Claim (verbatim).** "an applied magnetic field selectively stabilizes symmetry-related antiferromagnetic domains" (Abstract)

**Internal evidence.** (0,1,1) falls to about 0.60 and (1,0,1) rises to about 1.33 at 3.6 T, many error bars from unity, smoothly with field.

**Literature.** Domain selection by a field in a collinear antiferromagnet is long established; the paper cites the NiO work [51].

**Alternatives.** A uniform change of the ordered moment or of the structure would move both reflections the same way. Field-induced crystal motion would more likely change both peak positions, which are unchanged in Fig. 3a,b.

**Standard practice.** One crystal and one field direction in neutrons (P-16); adequate for this qualitative claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** Two magnetic reflections change in opposite directions with field.

### C-02: neutron diffraction reveals redistribution

**Check.** Unpolarized neutrons see only the moment component normal to Q, so moving population between L∥a and L∥b changes (1,0,1) and (0,1,1) in opposite senses, as observed. The quantitative fractions are judged in C-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Opposite intensity changes are a direct signature.

### C-03: domain A fraction at 3.6 T

**Claim (verbatim).** "cA decreases progressively from 0.50 at zero field to 0.03(2) at 3.6 T, indicating that nearly the entire sample is converted into Domain B" (Results c, p. 8)

**Internal evidence.** At 3.6 T Fig. 3c gives I101 = 1.33, I011 = 0.60 (±0.01 reading). Eq. S5 with Eq. S4: Delta = (S/D)(I101-I011)/(I101+I011) = (13.49/-6.12)(0.729/1.938) = -0.83, so cA = (1+Delta)/2 = 0.086. Propagating the plotted error bars (about ±0.05 and ±0.02) gives about ±0.02. Fig. S5 plots 0.032. The same offset, 0.02 to 0.06, appears at every field from 1 T up (for example 0.26 against 0.21 at 2 T).

**Literature.** Not applicable.

**Alternatives.** Normalising each reflection differently, or using 1.50 for I101, would reproduce 0.03; neither is described.

**Standard practice.** Domain fractions should follow from the stated data and formulae (P-13). The equal-population assumption at zero field is untested, and no refinement of many reflections at field is given (P-19).

**Strongest reading.** About 90 % of the sample is in domain B at 3.6 T, under the assumption of equal zero-field populations.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, SI Note 1 (Eqs. S1-S5), Table S2, Fig. S5
- **Would settle it:** The integrated intensities used for Fig. S5, or a corrected figure.
- **Summary:** The paper's own equations and intensities give about 0.09, not 0.03.

### C-04: half conversion coincides with dM/dH anomaly

**Claim (verbatim).** "Half of the initial Domain A population has been converted at approximately 1.9 T, coinciding with the dM/dH anomalies in Fig. 2(d)." (Results c, p. 8)

**Internal evidence.** Neutrons were taken at 5 K. Fig. 2d H∥a maxima: about ±2.2 T (2 K), ±3.2 T (4 K), ±3.7 T (6 K), ±0.3 T reading. Interpolated to 5 K, about 3.5 T. The half-conversion field is 1.9 T from Fig. S5 and about 2.1 T from Eq. S5 applied to Fig. 3c (C-03). Only the 2 K maximum is close.

**Literature.** Not applicable.

**Alternatives.** A temperature offset between instruments would have to be about 3 K to match the 2 K curve; the thermometry offset the paper mentions for Fig. S4 is a few tenths of a kelvin.

**Authors' reply.** The anomaly is broad, and 1.9 T lies on the rising flank of dM/dH at 4-6 K, where the fractions change fastest; a distribution of critical fields could also put the maximum above the median, because each jump in M grows with H. Neither is argued in the paper, which says the two coincide.

**Standard practice.** Compare at the same temperature (P-12).

**Strongest reading.** Both features occur between 1 and 4 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. S5
- **Would settle it:** M(H) and neutron intensities at the same temperature on the same crystal.
- **Summary:** At 4 and 6 K the dM/dH maxima are near 3.2 and 3.7 T, not 1.9 T.

### C-05: local spin-flop with distributed critical fields

**Claim (verbatim).** "This agreement supports a picture in which each region of the sample undergoes a spin-flop-like 90° switching at a local critical field, while the distribution of these critical fields broadens the response" (Results c, p. 8)

**Internal evidence.** The only support offered is the coincidence judged in C-04. The gradual curve itself is data.

**Literature.** Not applicable.

**Alternatives.** Reversible domain-wall motion against a restoring (elastic or pinning) force gives the same gradual, hysteresis-free repopulation without local spin flops; the Discussion itself invokes such forces. No measurement tells the two apart.

**Authors' reply.** The paper names demagnetizing fields, strain and defects as sources of a distributed switching field (p. 10). These explain how broadening could arise, not that local spin flops occur.

**Standard practice.** Spatially resolved imaging, or rate and angle dependence.

**Strongest reading.** The population changes gradually and reversibly with field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3c
- **Would settle it:** Domain imaging in field, or the angle dependence of the switching field.
- **Summary:** The agreement it rests on does not hold, and domain-wall motion is not excluded.

### C-06: reversible control

**Claim (verbatim).** "enabling reversible control of the Néel vector without a conventional metamagnetic transition." (Abstract)

**Internal evidence.** After field removal (0,1,1) returns to 0.98 ± 0.04 of its initial value; εc(H) retraces between ascending and descending sweeps (Fig. 5b); M(H) shows no jump.

**Literature.** Not applicable.

**Alternatives.** The neutron recovery is one number for one reflection, with no descending sweep shown; the dielectric loop is an indirect probe. Together they are consistent.

**Standard practice.** A full descending neutron sweep would be optional.

**Strongest reading.** As written: reversible repopulation, returning to a multidomain state at zero field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 5b
- **Summary:** Zero-field intensity recovers and the dielectric sweep retraces.

### C-07: opposite changes of about 60 and 140 percent

**Check.** Fig. 3c at 3.6 T: 0.60 and 1.33 (1.39 at 3.4 T). Peak heights in Fig. 3b give about 1.26.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** the missing measurement or correction named in the check above
- **Summary:** The (1,0,1) value at 3.6 T is about 133 %, not 140 %.

### C-08: order-parameter fit

**Check.** The curve matches the points from 8.5 K. The dependence on the window start and on points just above TN (critical scattering) is not shown, so the quoted ±0.025 is statistical only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The fit follows the data over the stated window.

### C-09: quasi-2D XY-like critical behaviour

**Claim (verbatim).** "This suggests quasi-two-dimensional correlations within the Co layers, with weak interlayer coupling, consistent with easy-plane spins subject to a weak fourfold in-plane anisotropy." (Results c, p. 8)

**Internal evidence.** β = 0.250 ± 0.025 is within 1 sigma of 0.231 and about 3 sigma below 0.326.

**Literature.** Taroni et al. give a window of about 0.1 to 0.25 [C-002]; Bramwell and Holdsworth give 0.23 for finite 2D XY [C-003].

**Alternatives.** A tricritical-like value (0.25) or an effective exponent from a wide fitting window or crossover give the same number (judgement).

**Standard practice.** Fit-range test and critical scattering widths (P-20).

**Strongest reading.** β is compatible with quasi-2D behaviour; the hedged wording 'suggests' is close to this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-002; C-003
- **Would settle it:** β against fit window, and diffuse scattering showing 2D correlations.
- **Summary:** β lies at the upper edge of the 2D window; one exponent over one window cannot fix the class.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-06
- Registry changes made in this phase: none
