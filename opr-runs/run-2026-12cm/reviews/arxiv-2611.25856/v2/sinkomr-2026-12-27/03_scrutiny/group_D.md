# Phase 3: Group D, Phase and imaginary part

### D-01: Phase readings and trends

**Check.** Readings are 12-33 degrees, falling with h and with frequency. As a statement about the size of the phase angle this holds. Its sign relative to the theory is treated in D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The plotted readings show these trends.

### D-02: Theory phase trend contrary to data

**Claim (verbatim).** "the theoretical values of the phase of the reflected lateral field are almost independent of separation from the emitter, but, contrary to the measurement data, increase with increasing height" (Sec. VI)

**Internal evidence.** Theory lies at 327-347 degrees, i.e. -13 to -34 degrees. An angle of -34 rising to -27 degrees with h is a phase shrinking in size, exactly as the data (32 to 25 degrees) do. The "opposite" trend follows from comparing angles of opposite sign convention.

**Literature.** Lock-in sine convention [C-006].

**Alternatives.** A real difference of sign would need an active plate (D-04).

**Standard practice.** State and match conventions (P-11).

**Strongest reading.** Theory and data have the same trends.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-006
- **Would settle it:** As D-03.
- **Summary:** The opposite trend is the mirror image phi -> 360 - phi; the magnitudes of the phase fall with height in both.

### D-03: Qualitative disagreement in phase

**Claim (verbatim).** "the phase of the reflected lateral magnetic field, which was measured in this experiment for the first time, demonstrates a qualitative disagreement with the theoretical predictions using the Drude model" (Conclusions)

**Internal evidence.** Theory is written with exp(-i omega t + i phi), so positive phi is a lag. Eqs. (16) and (22) set the lock-in reading equal to +phi, but a lock-in with a sine reference reports signal phase minus reference phase, lead positive [C-006]; the paper reports checking the instrument's sign with RC and RL circuits. So the reading is -phi. Numbers at x = 42 mm, h = 42 mm (data, minus theory): 12 Hz 32.4, 33.6; 15 Hz 29.4, 30.2; 20 Hz 26.5, 26.3; 25 Hz 23.8, 23.8; 50 Hz 17.7, 17.8 degrees. Over all 150 points (h = 46-56 mm from Figs. 6-7) data minus sign-corrected theory is -5.0 to +0.9 degrees, rms 1.7. As published the gap is 294-336 degrees (24-66 degrees modulo 360).

**Literature.** Passivity requires Im R_s >= 0 for evanescent waves in this convention; the evanescent energy density is proportional to it [C-005]. In Eq. (5) the weight J1(k x) is positive up to k x = 3.8 and carries almost all of the integral, so Im B_x is negative, as Drude gives, unless Im R_s is concentrated at larger k x. With 0 <= Im R_s <= 1 (the Drude values stay below 0.33), a positive Im B_x could reach at most about 3 nT at x = h = 42 mm and 21 nT at x = 62 mm, h = 42 mm (my calculation); the paper reads +109 nT at x = h = 42 mm. A circuit argument agrees: a current induced in a resistive conductor leads the perfect-mirror (high-frequency) response in time, by up to 90 degrees.

**Alternatives.** A reversed coil polarity would shift by 180 degrees and would not produce a mirror image. Read in the theory's convention, a phase of +32 degrees is a lag relative to the mirror response; a passive conductor gives a lead. The paper's reading would need a lock-in that reports lag as positive, and then a plate that supplies energy or has a sharp surface resonance that copper is not known to have.

**Standard practice.** Stating the phasor convention of instrument and theory, and a known-answer control (P-4, P-11).

**Strongest reading.** The phase data agree with Drude theory to a few degrees. Small residuals, largest at 12 Hz, remain.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (13)-(23), Fig. 5; C-005; C-006
- **Would settle it:** Put a known lag (RC) in the sensor line and compare the sign of the change with the sign used in Eq. (22); or measure at a few kHz, where the reading must fall toward zero from positive values.
- **Summary:** The measured phase equals minus the Drude phase to 1.7 degrees rms: a sign-convention mismatch, not a disagreement.

### D-04: Im B positive against Drude

**Claim (verbatim).** "both the real and imaginary parts of the measured reflected field remain positive in contradiction with the negative sign of the imaginary part predicted using the Drude model" (Conclusions; Sec. VI, Fig. 7)

**Internal evidence.** Eq. (23) takes Im B = |B| sin(phi) with phi the lock-in reading. With phi -> -phi (D-03) the data have negative Im B: at x = h = 42 mm, 12 Hz, -109 nT against -124 nT from Drude. The remaining differences in Im B (11-59% over all points, theory larger in size) follow mostly from the magnitude deficit (C-02), since the angles agree.

**Literature.** A positive Im B_x of this size would need Im R_s < 0 over the dominant wave numbers, which passivity excludes [C-005], or a very large Im R_s confined to k x above 3.8 (see D-03).

**Alternatives.** As D-03.

**Standard practice.** As D-03.

**Strongest reading.** The imaginary part has the sign Drude predicts and is somewhat smaller in size.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (23), Fig. 7; C-005; C-006
- **Would settle it:** As D-03.
- **Summary:** Im B was formed with the lock-in sign; conjugated, it has Drude's sign.

### D-05: Im B separation trend opposite to theory

**Claim (verbatim).** "for all values of fd and h the measured imaginary part of the lateral reflected field slightly decreases with increasing separation, whereas the theoretical results demonstrate the opposite tendency" (Sec. VI)

**Internal evidence.** As published (signed values), theory rises with x at h = 42 mm (-124 to -110 nT at 12 Hz) while the data fall, but at h = 62 mm theory falls (-33 to -36 nT), the same direction as the data, so "for all values" does not hold even as printed. With the sign matched (D-03), size against size, both fall with x at the small heights (109 to 88 nT in the data, 124 to 110 nT in theory at h = 42 mm), while at h = 62 mm theory rises by a few nT (33 to 36) and the data are flat or slightly falling (24 to 23).

**Literature.** Not a literature question.

**Alternatives.** The remaining difference at large h is a few nT and goes with the x dependence of the magnitude deficit (C-02).

**Standard practice.** As D-03.

**Strongest reading.** A small difference in trend remains at the largest height; there is no general opposite tendency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** As D-03.
- **Summary:** The opposite tendency does not hold for all heights; after the sign correction only small differences at large h remain.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
