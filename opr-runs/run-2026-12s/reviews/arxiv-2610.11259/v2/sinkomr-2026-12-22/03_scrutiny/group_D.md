# Group D

### D-01: inner-edge field as the limit

**Claim (verbatim).** "The simulation results, summarized in Figure S4 and S5, show that the coil Ic is governed by local maximum field in the inner edge." (§2-1)

**Internal evidence.** Fig. S4e shows that the contour of inner-edge field 570 Oe follows the coil #1 data, while the centre field or solenoid formula overestimate Ic0 (about 115 against 84 A). However, the contour also gives Hext ≈ 565 Oe at zero current: at the wire surface the applied field is not concentrated at all. The stated µr = 1e-5 describes a nearly perfect diamagnet, which should roughly double a transverse applied field at the wire surface. A reviewer calculation with perfectly screening toroidal turns in the FEM geometry (05_methods.md, Topic 3) gives a maximum surface field of 2.16 Hext at zero current, Ic0 = 64 A, and a surface that cannot stay everywhere below 570 Oe above about 264 Oe at zero current, or above about 330 Oe at any current. These are limits of the fully screening state, not of superconductivity: beyond them flux must enter the wire. The coils carry current up to 550 Oe.

**Literature.** No source is cited for applying a surface-field criterion to this alloy wire. Silsbee's rule for a type-I wire is the textbook form of such a criterion (not opened in this run).

**Alternatives.** Flux penetrates the wire (intermediate or mixed state; Fig. S1 departs from linear diamagnetism below 570 Oe) and Ic is set by pinning. The agreement would then come from a non-screening, uniform-current field estimate acting as an effective description.

**Standard practice.** A field model of a superconductor should say which electrodynamics it represents and be checked in a limit (P-12). Coil #1 only; no model of coils #2 and #3 (P-13).

**Strongest reading.** A uniform-current estimate of the inner-edge field reproduces coil #1's Ic(Hext). It does not establish that a local critical field of 570 Oe at the inner edge is the physical limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4e, FEM section
- **Would settle it:** The model's own surface field at I = 0 reported, and a calculation with flux penetration compared with straight-wire Ic(H) in transverse field.
- **Summary:** The fit holds, but the field model is not one of a screening superconductor, so the mechanism is not shown.

### D-02: model contour against data

**Check.** In Fig. S4e the green contour passes through the coil #1 points on both branches. The agreement is visible; what it means physically is judged under D-01. Whether the model dimensions were measured from coil #1 is not said.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted contour matches the coil #1 data.

### D-03: centre field against solenoid formula

**Check.** The purple dotted and dashed lines of Fig. S4e coincide. Recomputed: H = NI/L with N = 8.5, L = 21 mm, H = 570 Oe = 45.4 kA/m gives I = 112 A, matching the intercept.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The centre-field curve agrees with the solenoid estimate.

### D-04: expected gain above 250 Oe

**Check.** Fig. S5 extrapolates coil #1 linearly to 168 A at 570 Oe. Coils #2 and #3 confirm a further rise of ΔIc up to about 500 Oe, and a fall beyond; the claim is only that values are larger above 250 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Borne out to about 500 Oe by the later coils.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-02)
- Registry changes made in this phase: none
