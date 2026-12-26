# Group D

### D-01: No physical targets on the cavity

**Claim (verbatim).** "eliminates physical targets on the cavity" (Conclusion)

**Internal evidence.** The pipeline (pp.3–4) detects bolt holes directly; Fig. 7 shows 16 positions fitted on a flange with no added marker. A plastic flange and a calibration flange are used to verify the coupler calibration, not attached to the cavity.

**Literature.** The paper names OWLv2 [17] and SAM 2 [18] as its detection and segmentation models; those papers were not read and nothing here rests on them.

**Alternatives.** None relevant: the claim is about what the method needs.

**Standard practice.** A design statement; performance is assessed under D-02.

**Strongest reading.** The cavity needs no added targets.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp.3–4, Fig. 7
- **Summary:** The described method uses the flange's own holes.

### D-02: Alignment and assembly system developed

**Claim (verbatim).** "a markerless coupler-to-cavity alignment and assembly system has been developed" (Conclusion)

**Internal evidence.** Hardware (Fig. 5), calibration, detection, fusion and seating logic are described (pp.3–4); Fig. 7 shows detection and Fig. 8 is captioned as a fully automated installation on an HB650 cavity. No pose error against an independent reference, residual offset, number of installations or interventions is given. The SSR1 outcome is not stated. Approach steps have a confirm gate and fasteners are manual.

**Literature.** The 2024 paper listed automation as future work [C-001].

**Alternatives.** A successful mating can come from contact compliance or operator confirmation rather than vision accuracy. This bears on performance, which the sentence does not claim.

**Standard practice.** Accuracy and success rate against the mating clearance (P-4, P-10; unverified judgement). HB650 clearance of about 0.4 mm: if diametral (0.2 mm radial) on an assumed 50–100 mm bolt-circle radius, clocking must be within about 0.1–0.2 degrees.

**Strongest reading.** As written: the system has been developed and run. Its reliability and accuracy are not quantified, which is a note on the paper, not a failure of this claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp.3–4, Figs. 5, 7, 8
- **Summary:** Development is shown by the described pipeline and figures; accuracy and success rate are not reported.

### D-03: Applied with success to HB650

**Check.** Fig. 8 shows the arm at an HB650 cavity. 'Success' is not defined: no trial count, residual misalignment, whether bolts passed, or whether this was in a cleanroom.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 8
- **Would settle it:** Trial count and pass criterion for the HB650 installation.
- **Summary:** Success is undefined and unquantified.

### D-04: 15–16 holes, ~1 px reprojection

**Check.** Fig. 7 shows one frame with 16 hole positions, consistent. The number of frames and lighting/flange variation are not given; reprojection error measures fit self-consistency, not pose accuracy. Within that scope the statement is a routine report.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 7
- **Summary:** Consistent with Fig. 7; says nothing about pose accuracy.

### D-05: Single view insufficient

**Check.** No single-view and fused errors are shown. Random scatter can be reduced by averaging views, but hand-eye, intrinsic and coupler-calibration errors that are common to all views are not. The paper never states the accuracy the fusion reaches.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** Single-view and fused pose error against an independent reference.
- **Summary:** Neither single-view nor fused accuracy is reported.

### D-06: Camera calibration needed only once

**Check.** No repeat calibration or drift data over time or between assemblies. The calibration-flange check that would catch drift is described as optional (p.3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Would settle it:** Repeat hand-eye calibrations across several assemblies.
- **Summary:** Stability asserted, not shown.

### D-07: One camera is sufficient

**Check.** The Hardware section says two cameras are mounted and 'used in dual-camera mode'; Multi-View Fusion says one is sufficient. Which camera feeds detection and PnP, and whether results were obtained with one, is not stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3 Hardware vs p.4
- **Would settle it:** State which camera(s) each step uses and compare performance.
- **Summary:** Conflicts with the described dual-camera setup.

### D-08: Simulation flags collisions and plannability

**Check.** Fig. 6 shows the simulated calibration scene; this is a standard use of a motion simulator.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 6
- **Summary:** Routine simulator function, illustrated.

### D-09: Main assembly about one minute

**Check.** Reported without statistics; plausible for the listed motions and 1–3 s settles, and it depends on speed and confirm gates as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Summary:** Order-of-magnitude duration, stated with its conditions.

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
