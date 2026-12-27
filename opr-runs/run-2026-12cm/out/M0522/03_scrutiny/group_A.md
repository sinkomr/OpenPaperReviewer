# Group A

### A-01: PEHA modulus

**Claim (verbatim).** "The Young’s modulus, estimated from nanoindentation, is approximately E = 5.2 MPa" (§2, p. 4)

**Internal evidence.** A value is given; no indentation curve, analysis, number of particles or uncertainty appears in §2 or App. B.

**Literature.** None cited for the value.

**Alternatives.** Indentation of soft adhesive spheres depends on contact model, adhesion correction and rate; none is stated.

**Standard practice.** Curves, contact model and scatter (P-2). Nothing downstream depends on the value beyond the statement that PEHA is soft, which Tg = −59 °C also indicates.

**Strongest reading.** PEHA is much softer than glass.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2, p. 4; App. B
- **Would settle it:** The indentation data and contact model.
- **Summary:** No indentation data are shown.

### A-02: Calibration against beam theory

**Claim (verbatim).** "The results, shown in Fig. 1c, demonstrate that the stiffness can be varied over two orders of magnitude, ranging from 0.10 to 14.25 N.m−1 , following the predicted law given by eq.1." (§3.2, p. 4)

**Internal evidence.** Fig. 1c slopes, from the vector drawing: 14.25, 1.85, 0.76 and 0.10 N/m for (e, L) labelled (400 µm, 6 cm), (400 µm, 8 cm), (145 µm, 6 cm), (145 µm, 8 cm). Eq. (1), k = E w e³/4L³, with w = 1 mm and E = 64 GPa (which reproduces the quoted k = 0.095 N/m) gives 4.7, 2.0, 0.23 and 0.095 N/m. Two curves agree; the two labelled 6 cm are 3.0 and 3.4 times the prediction. Ratios between slopes do not depend on E: red/blue should be (400/145)³(8/6)³ = 50, and is 140. The red calibration line also reads 780 µN at zero deflection, where Hooke's law gives zero. The dashed lines captioned as Eq. (1) follow these data.

**Literature.** Elementary cantilever theory; [35] is cited for Eq. (1) and was not opened.

**Alternatives.** Mislabelled geometries: the yellow slope equals Eq. (1) for L = 4 cm (0.76 N/m), outside the stated 6–8 cm; the red slope is near the 12 N/m of a 550 µm, 6 cm beam (the catapult beam) or 16 N/m for 400 µm, 4 cm. Which applies cannot be told from the paper.

**Standard practice.** E, the measured beam dimensions and a calibration line through a stated zero (P-3, P-10).

**Strongest reading.** Stiffness measured from 0.10 to 14 N/m, a factor of about 140; the 8 cm beams, including the one used for most forces (§3.2; Fig. 1c inset), follow Eq. (1), so no reported force or energy changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Eq. (1), §3.2
- **Would settle it:** A table of measured e, L, k and E for each calibrated beam, with the zero offset explained.
- **Summary:** Two of four calibration curves are about three times the Eq. (1) value for their labelled geometry.

### A-03: Beam-to-beam reproducibility

**Check.** Fig. 1c inset shows nominally identical beams collapsing on one line, k = 0.095 ± 0.002 N/m. The caption says four beams while five marker shapes are visible; offsets of a few µN remain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Inset data collapse with the quoted spread.

### A-04: Force range 0.2–200 µN

**Claim (verbatim).** "The setup therefore allows force measurements over a range spanning approximately three orders of magnitude, from 0.2 to 200 µN" (§3.2, p. 4)

**Internal evidence.** 0.095 N/m × 1.5 µm = 0.14 µN per pixel, so 0.2 µN is about 1.4 pixels. 200 µN needs 2.1 mm of deflection, above the stated 1–2 mm field. Fig. C.9 shows roughly 0.8 to 200 µN, with the zoom changed between particle types, so resolution and range are not obtained at one setting.

**Literature.** None.

**Alternatives.** Tracking noise, hysteresis and drift set the real floor; no zero-load noise trace is quantified.

**Standard practice.** A noise floor and a measurement near 0.2 µN (P-3).

**Strongest reading.** About 0.5–200 µN demonstrated, across different optical settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2, Fig. C.9
- **Would settle it:** A noise trace at fixed zoom and a check weight near each end.
- **Summary:** The demonstrated span is narrower than three orders at one setting.

### A-05: Particle-size range

**Check.** Fig. C.9 shows one pull-off cycle each at 75 µm, 199 µm, 700 µm and 3 mm; Figs. 3 and 6 add statistics at about 200–350 µm. This shows the instrument operates over the range. No force is compared with an independent standard, and the sizes outside 200–350 µm rest on single pairs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Example cycles cover the stated sizes.

### A-06: Many particle pairs

**Check.** 50 pairs with four cycles each per CCGM batch (§3.3, Fig. 3); pairs, not cycles, are the independent units.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Distributions from 50 pairs are shown.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
