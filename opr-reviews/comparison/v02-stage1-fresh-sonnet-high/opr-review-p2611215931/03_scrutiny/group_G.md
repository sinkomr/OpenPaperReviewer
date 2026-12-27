# Group G: Second device and shell orientation

### G-01: device 2 shows continuous, hysteretic phase evolution

**Check.** Fig. S2(a) shows two distinct branches for the two sweep directions, remaining separated at zero field, with phi0 running from about +0.9 pi to about -0.5 pi (read +/-0.1 pi), a smaller excursion than device 1 and a steeper drop near zero field. Points are less dense than in Fig. 2(c). It supports reproducibility of the hysteretic, history-dependent phase in a second device, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S2(a) shows two separated hysteretic branches over about 1.4 pi.

### G-02: back-gate response of device 2 is consistent with device 1

**Check.** Fig. S2(b) has two points: delta-phi0 about 0.9 pi at VBG = -7 V and about 1.1 pi at VBG = 10 V (read +/-0.05 pi), joined by a dashed guide line, no error bars. The sign agrees with device 1, but the change is about 20%, against a factor of about 4 in device 1 (0.5 pi to 2.1 pi). So "consistent" holds for the sign only; with two points, a monotonic trend cannot be distinguished from a non-monotonic one, and no uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b); Fig. 3(a)
- **Would settle it:** a full gate series with error bars on device 2.
- **Summary:** Same sign as device 1 from two points; the change is about 20%, not the 4-fold of device 1.

### G-03: plunger-gate response of device 2 is opposite

**Check.** Fig. S2(c): delta-phi0 about 0.8 pi at VPG = -5 V and about 1.0 pi at +5 V (read +/-0.05 pi), two points, fixed VBG = 5 V (device 1 used VBG = 10 V). Delta-phi0 decreases with decreasing VPG, opposite to the increase in Fig. 3(b). The observation is as stated, within the limits of two points and no error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two points in Fig. S2(c) give a decrease with decreasing VPG, opposite to device 1.

### G-04: orientation explains the opposite plunger-gate responses

**Claim (verbatim).** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates" (SM p. 10)

**Internal evidence.** The text gives a qualitative argument ("expected to redistribute electronic states toward the upper-left Al-covered region ... favor the lower-right EuS-covered region") for the inset orientation in Fig. S2(a). No simulation was run for device 2's orientation, although the same code produced Fig. 4 for device 1. Any sign could be rationalized by choosing which region (Al or EuS) is favoured, because the argument has no calculated sign. Within the paper's logic, an orientation of device 2 that reproduces the opposite sign would count as support for the simulation approach; this has not been done.

**Literature.** None needed.

**Alternatives.** Differences in lead doping, junction transparency, the number of occupied modes or the magnetic state between nominally identical devices (a device-to-device variation not tied to orientation).

**Standard practice.** A model that explains a reversal should reproduce it (P-30). The SM itself calls the argument "a qualitative explanation", and no main-text claim depends on it alone, which is why the severity is Minor.

**Strongest reading.** Orientation differences between devices are a possible cause; the paper offers a qualitative argument and no calculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 10, Fig. S2(a); Fig. 4(a)
- **Would settle it:** the simulation of alpha for device 2's orientation with the same code, showing an opposite VPG response.
- **Summary:** The opposite VPG trend is attributed to orientation by a qualitative argument; no simulation of device 2 is shown.

### G-05: shell orientation inferred from micrographs and growth geometry

**Check.** The orientation of the shells relative to the gates is inferred from the nanowire tip and shell profile in an electron micrograph taken before gates were made (Fig. S1) plus the known facet coverage during growth. It is a plausible inference, with no uncertainty stated and no independent check (for example a cross-sectional image of the measured wire, which would destroy it). The inferred orientation is the input of the main-text simulations, whose gate responses the paper itself says depend on this orientation (p. 4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM p. 9-10, Fig. S1
- **Would settle it:** the simulation repeated for the alternative orientations (rotated by 60 degrees steps), to show the result is robust.
- **Summary:** Orientation is inferred from the tip profile and growth, without stated uncertainty, and drives the simulation.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05 (G-04, F-04)
- Registry changes made in this phase: none
