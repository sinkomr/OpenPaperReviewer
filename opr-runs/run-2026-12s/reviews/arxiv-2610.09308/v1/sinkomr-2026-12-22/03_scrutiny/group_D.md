# Phase 3: Group D

### D-01: Nominal stress is compressive

**Check.** With REBCO toward the inside of the winding and an outward Lorentz force, the REBCO is pushed onto the substrate. [C-002] states the same. Thermal contraction stresses are not discussed; paraffin impregnation is used to limit them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from winding geometry.

### D-02: Screening currents give both signs

**Check.** A screening loop carries current in both directions across the width, so J x B changes sign; shown in Fig. 1(b) and in [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard electromagnetics, as in the cited work.

### D-03: Negative current from inductive voltage

**Check.** The source is a conference presentation that could not be opened [C-009]; no calculation or measurement is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** A circuit simulation or the published form of [12].
- **Summary:** The cited presentation could not be read.

### D-04: Short-sample bubble supports the inference

**Claim (verbatim).** "This supports the inference that the delamination bubbles found in coils are due to electromagnetic stress." (Abstract; Sec. III C, p. 4)

**Internal evidence.** Fig. 7 shows a bubble after a screening-current test; Fig. 6 a detached island. The coil has large screening currents and nominally compressive transport stress.

**Literature.** [C-001] and [C-002] (earlier work sharing authors with this paper) support that screening-current stress can delaminate this tape type.

**Alternatives.** Thermal stress, winding or unwinding damage and trapped-cryogen expansion are not tested; the wording claims support, not proof, and allows for them.

**Standard practice.** P-6: two lines of support (coil bubbles with cross-section, short-sample test).

**Strongest reading.** The inference is supported as an inference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C; C-001; C-002
- **Summary:** Hedged inference backed by the short-sample test and earlier work.

### D-05: Coil bubbles were caused by EM stress

**Claim (verbatim).** "They were caused by electromagnetic stress during coils tests at 4.2 K in an 11.4 T background field." (Sec. V, p. 4)

**Internal evidence.** No stress or field-angle calculation for any module or joint; no comparison of bubble positions with expected tensile regions. Fig. 4 is a schematic. The joints have no confirmed delamination (B-13).

**Literature.** [C-001] and [C-002] make screening-current delamination credible. [C-007] treats screening-current effects in windings numerically, which the paper does not do.

**Alternatives.** Thermal stress on cool-down, quench heating, trapped helium expanding on warm-up and unwinding are not excluded. A reviewer estimate: starting from 3.6 MPa at 9 T [C-001] (sheet current K = 4e5 A/m) with K proportional to B^-a, a = 0.2-0.8, K is about 2.5-3.8e5 A/m at 11.4-16.4 T and K x B about 4-6 MPa at small field angle, so the mechanism has the right size; larger angles lower it, and the estimate ignores the transport-current compression.

**Standard practice.** P-4, P-13.

**Strongest reading.** Screening-current stress is large enough in order of magnitude and is the leading candidate for the module 5 delamination.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, V; C-001
- **Would settle it:** A screening-current stress calculation for module 5 and the joint turns, compared with measured bubble positions (which half of the width, which turns).
- **Summary:** Plausible but not shown: no coil stress analysis, and alternatives are not tested.

### D-06: Similar bubble in similar conditions

**Claim (verbatim).** "A similar bubble was reproduced in a short REBCO sample by a torque magnetometry measurement in similar conditions." (Sec. V, p. 4; Abstract)

**Internal evidence.** Coil: rows of regularly spaced transverse bumps (Fig. 2a,c) in a wound, paraffin-impregnated module, total field up to 16.4 T. Short sample: one irregular bump (Fig. 7a) on an etched, clamped, unsupported 5 mm area in 7-12 T, cooled in helium gas in the earlier use of this probe [C-001]; no co-wind or neighbouring turns.

**Literature.** [C-001] describes the method; no comparison with coil conditions there.

**Alternatives.** The resemblance may be only that both are delaminations.

**Standard practice.** P-13: stress states were not compared.

**Strongest reading.** A delamination bubble can form in a short sample under screening-current testing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 7; Table I; Sec. III C
- **Would settle it:** Computed stress histories for both, and a short-sample test with constraint and support like a wound turn.
- **Summary:** Both are bubbles, but shape, constraint and stress state differ or were not compared.

### D-07: Linear stress through the thickness

**Check.** For uniform J and B and a traction-free top side, integrating the body force gives a linear rise to the buffer interface. The uniform-J assumption is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct under the stated assumption.

### D-08: Lower stress at an internal crack

**Check.** Follows from D-07: the stress at a plane inside the layer is the fraction of the total set by the thickness above it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the linear profile.

### D-09: Delamination is within the REBCO layer

**Claim (verbatim).** "We found that the delamination occurs within the REBCO layer, not at the REBCO/buffer interface as one would expect." (Sec. V, p. 4)

**Internal evidence.** Fig. 3(a,b): gap inside REBCO in one SEM and one TEM section (sample not identified; on the right of Fig. 3b about 0.3-0.7 µm above the buffer, read at 400 dpi). Fig. 6: residue on the substrate side of one island. Fig. 2(b): residue on both faces of a hand-peeled coil piece, which points to a weak plane in the REBCO but does not locate the original cracks. In Fig. 3(b) the crack also reaches the Ag interface.

**Literature.** [C-002] found delamination within REBCO, near the buffer, in another coil. [C-001] found mostly REBCO but also buffer-interface areas in its island sample.

**Alternatives.** Fracture planes may vary across a bubble and between samples; manual peeling and colour cannot fix the original plane.

**Standard practice.** P-10, P-12: more sections across several bubbles.

**Strongest reading.** In the sections and areas examined, the crack lies mainly within REBCO rather than along the buffer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 6; C-001
- **Would settle it:** Sections from several bubbles in coil and short samples, with crack depth statistics.
- **Summary:** Shown at the places imaged; not established as general from one SEM and one TEM field.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
