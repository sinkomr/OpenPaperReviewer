# Group A: Design and resonator

### A-01: CERN version-II mode separation

**Check.** The cited talk [25] is unpublished and was not opened. Table 3 of the authors' design paper [24] lists Δf = 0.64 MHz for the second CERN QPR (10.3 MHz for the first) [C-001], which agrees with "below 1 MHz".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** An opened source gives 0.64 MHz for the CERN version-II geometry.

### A-02: Simulated mode separation of 10.6 MHz

**Claim (verbatim).** "The closest quadrupole-dipole separation is increased to 10.6 MHz, exceeding the 6 MHz requirement" (Sec. II, p. 3)

**Internal evidence.** A CST result listed in Table I for the first mode at 0.8 mm gap. No measured mode spectrum is shown.

**Literature.** The design paper [24] lists the same eight dimensions as Table II here (rod 12, loop height 8, loop radius 5, width 39, coil 20.89, separation 15, transitions 15 and 8 mm) but gives Δf = 8.5 MHz, c1 = 1422 m⁻² and a sample-to-cavity field ratio 0.87, against 10.6, 1401 and 0.88 here [C-001]. The paper does not say what changed (gap, mesh, a later model).

**Alternatives.** The difference could come from the assumed gap or solver settings; neither is stated in [24] in a way that settles it.

**Standard practice.** A measured spectrum would confirm the separation (P-15). It would be good to have; the claim is about the optimized model.

**Strongest reading.** The simulated optimized model separates the modes by well over the 6 MHz requirement and far more than the CERN version-II value. Both 8.5 and 10.6 MHz support that.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Table II; C-001
- **Summary:** Holds as a simulated design value; the authors' earlier paper gives 8.5 MHz for the same dimensions, which should be explained.

### A-03: Design requirements met

**Check.** Each value in Table I satisfies its requirement. ∫B²dS/U computed from c2/c1 = 0.13/1401 is 93 mT² m² J⁻¹, close to the listed 89.7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I values meet the stated requirements.

### A-04: Four usable quadrupole modes

**Claim (verbatim).** "the JLab design supports four usable quadrupole modes at 400, 806, 1221, and 1640 MHz" (Sec. II, p. 3)

**Internal evidence.** FIG 13 and FIG 14 show Rs data on P1 at all four frequencies, including 1640 MHz. FIG 11–12 show three modes for JN1.

**Literature.** Earlier work on the CERN design noted that further quadrupole modes can exist up to 2 GHz while equipment covered 400, 800 and 1200 MHz [C-008].

**Alternatives.** At 1640 MHz a parasitic or dipole-contaminated loss could inflate Rs; the flat 280–300 nΩ below 3.5 K (FIG 14) is not tested for this (P-12). That bears on accuracy, not on whether the mode was driven and measured.

**Strongest reading.** All four modes were excited and used to take data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: FIG 13, FIG 14
- **Summary:** Data are shown at all four frequencies.

### A-05: Low Q0 of modes 2 and 4 from the middle flange

**Claim (verbatim).** "The lower values of the second and fourth quadrupole modes are attributed to additional RF loss at the middle flange" (p. 5)

**Internal evidence.** Q0 of 4e6 and 3.5e6 against about 1.5e8 for modes 1 and 3; FIG 2 field maps. No loss integral on the flange, no calculated Q0 for the flange and no test with a changed flange is given.

**Literature.** Flange-related parasitic losses are a known issue in quadrupole resonators and were studied by coating the adapter flange at HZB [C-007], on a different flange.

**Alternatives.** Coupler or port losses, or mode mixing, could lower Q0 in particular modes.

**Standard practice.** A simulated flange loss with an assumed steel or contact resistance, giving Q0 of order 4e6, would make this quantitative.

**Strongest reading.** The pattern is consistent with a field antinode at the flange for modes 2 and 4; the attribution is plausible and untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, FIG 2
- **Would settle it:** a simulated flange-loss Q for all four modes compared with the measured Q0.
- **Summary:** The attribution is plausible from the field maps but not quantified.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
