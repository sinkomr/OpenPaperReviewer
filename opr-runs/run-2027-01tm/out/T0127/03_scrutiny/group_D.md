# Phase 3: Group D, Nonlocality

### D-01: Surface-lead spectrum

**Check.** Fig. 4(c): G/GN ≈ 1.4 with features within about ±10 mV, unlike the edge-lead data. One device configuration is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** The surface-lead spectrum has gap-like structure with enhancement about 1.4.

### D-02: Premise of the drain test

**Claim (verbatim).** "since the superconducting bulk of the Fe(Te,Se) flake is shorted by dissipation-less supercurrent, a local process at the source interface must not depend on where the drain electrode is placed." (Sec. IV, p. 8)

**Internal evidence.** In a three-probe measurement an ideal superconducting flake does decouple the drain from the source voltage. It fails if the current redistributes, the local current density near the source depends on the drain position, or dissipation at a resistive drain heats the device. Currents here reach the switching range (Fig. 3(b,e)), and a drain through the top oxide may dissipate more.

**Literature.** Not applicable.

**Alternatives.** Drain-dependent heating or current distribution changing the local critical current.

**Standard practice.** P-22, P-23.

**Strongest reading.** Drain independence is expected only while nothing in the path switches or heats.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 4(b)
- **Would settle it:** Compare the two drain positions at equal, measured dissipation and with the contact resistance of each drain reported.
- **Summary:** The premise holds for a linear local interface below all critical currents, not once any part of the current path switches or heats.

### D-03: Drain moved to the top surface

**Check.** Fig. 4(d) shows rounded peaks for the top-drain configuration in both devices and flat tops for the edge-drain one. The peak heights (about 0.50 and 0.67 S) are close to the plateau heights (0.68 and 0.78 S).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** Fig. 4(d) shows the change of line shape for both devices.

### D-04: Is an edge path required?

**Claim (verbatim).** "This plateau requires both the source and drain to be attached to uninterrupted sharp edges" (Abstract, p. 1)

**Internal evidence.** Two devices show a flat top with an edge drain and a peak with a top drain (D-03). The drain move changes both the topology of the path and the drain interface (through the oxide). No experiment keeps the drain interface the same while cutting the edge between source and drain.

**Literature.** Non-local conductance predicted for chiral Majorana edges is measured with its own leads and is chirality-sensitive [C-012]; no chirality test is made here.

**Alternatives.** A higher drain resistance or heating lowers the switching current and rounds the window; different current distribution. Neither is excluded.

**Standard practice.** P-6, P-23.

**Strongest reading.** The line shape depends on which drain is used.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4(b,d); Fig. 3(b)
- **Would settle it:** Cut or step the edge between two edge contacts of the same quality (e.g. focused etching) and remeasure the same pair.
- **Summary:** Moving the drain also changes its interface; requiring an edge path has not been separated from that.

### D-05: Length scales

**Check.** The scale bars of Figs. 3 and 4 show micrometre separations. The value of ξ is cited from ref. 47, not opened [C-013]; the comparison holds for any value of a few nanometres. A supercurrent also extends this far, so the length does not single out edge modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a,d), 4(a)
- **Summary:** Contacts are micrometres apart and any plausible coherence length is nanometres.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
