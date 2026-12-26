# Group D

### D-01: Test devices differ only in pitch

**Check.** The pitch is the designed difference, but keeping every third row and column leaves about 121 resonators in the same band. The deposited design files give a median fractional spacing of 6.0 × 10−4 for B and 2.3 × 10−3 for C, so spacing is not approximately the same; photographs also show different metal and resonator density.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B 2 (C keeps one detector in nine of B); Fig. 6a,e
- **Would settle it:** State the number of resonators and spacing of device C.
- **Summary:** Spacing differs by about a factor of 4 and necessarily so.

### D-02: Scatter of B and C

**Check.** Recomputed from deposited data: 4.49e-3 and 1.09e-3, ratio 4.1. Restricting B to a one-in-nine subset of pixels leaves 4.5e-3, so the smaller sample of C does not account for the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced, and not a sampling-size effect.

### D-03: Only the pitch can cause the difference

**Claim (verbatim).** "This difference can only be caused by the difference in pixel pitch as the pixel design and fabrication as well as measurement and analysis are exactly the same for both devices." (Sec. III B, p.7)

**Internal evidence.** One chip of each kind, from the same wafer at similar off-centre positions (Sec. II B 2). Fig. 6d shows structure that Fig. 6h lacks.

**Literature.** Not a literature question.

**Alternatives.** Besides pitch: number of resonators and frequency spacing, ground-plane and metal filling, chip-to-chip lithography or film variation, and separate cooldowns and mapping runs. Sampling size is excluded by subsampling B (D-02); the others are not excluded.

**Standard practice.** Replicate chips or a second pitch (P-3, P-4).

**Strongest reading.** The dense array of this design had four times the scatter of its sparse copy, and the excess is spatially structured. That array packing is the cause is plausible; "only" the pitch is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B 2, Fig. 6
- **Would settle it:** Repeat on further chip pairs, or vary pitch at fixed resonator number and layout.
- **Summary:** One chip pair; pitch is varied together with resonator number and metal layout.

### D-04: 1.1e-3 as the floor of design and process

**Check.** A single sparse chip after one quadratic detrending gives one value; it does not bound what the process can do.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6g
- **Would settle it:** Scatter of several sparse chips and wafers.
- **Summary:** One chip cannot establish a lowest obtainable value.

### D-05: Electron-beam lithography limits yield

**Check.** The sparse chip has σ = 1.1 × 10−3, above the requirement of Fig. 1, so something in the initial fabrication limits yield. No measurement separates lithography from film thickness, resistivity or etch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Metrology of finger widths and film maps against the residuals.
- **Summary:** Initial fabrication limits yield; the lithography step is not isolated.

### D-06: Two distinct spatial patterns

**Check.** Fig. 6d shows a smooth radial rise and a separate step at the outermost row and column of opposite sign, over one pixel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both patterns are visible in Fig. 6d.

### D-07: Origin of the radial pattern

**Check.** "Electromagnetic environment" is offered as likely, with no simulation or measurement that reproduces it. The exclusion of cross-coupling rests on mapping responses that are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** Show the mapping cross-talk limit and an array-scale EM model.
- **Summary:** Mechanism and exclusion are asserted, not shown.

### D-08: Magnetic origin of edge offsets

**Check.** The left–right asymmetry follows the inductor position, which fits any field or current effect acting on the inductor. No field-dependent measurement is made; the paper words it as likely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** Cooldowns with an applied field.
- **Summary:** No measurement varies the magnetic environment.

### D-09: Flux trapping in the outer ground plane unlikely

**Check.** Edge offsets reverse sign between Fig. 6d (no holes) and Fig. 5c (holes), as stated. That shows the outer ground plane affects the edge offset; it does not by itself separate flux trapping from an EM effect, and A and B also differ in film and inductor design.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5c, 6d
- **Would settle it:** Field-cooled comparison on one design with and without holes.
- **Summary:** A sign change on altering the ground plane does not exclude that plane.

### D-10: Frequency trend independent of pitch

**Claim (verbatim).** "The dependence of ϵM on FD is present in both devices and not impacted by the difference in pixel pitch." (Sec. III B, p.8)

**Internal evidence.** Fig. 6b: the fit for B rises from about 14e-3 to 42e-3; Fig. 6f: C from about 10e-3 to 25e-3. Linear fits to the deposited data give 7.3e-3 per GHz for B and 3.9e-3 per GHz for C; a one-in-nine subset of B gives 9.2e-3.

**Literature.** Not a literature question.

**Alternatives.** Both rise with FD, so a shared cause in the resonator design can contribute; the factor of about two in slope shows a second, array-dependent part (or chip-to-chip variation).

**Standard practice.** Compare the fitted coefficients, not only the presence of a trend (P-9).

**Strongest reading.** Both devices show a frequency-dependent trend of the same sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b,f
- **Would settle it:** Quote the fit coefficients of B and C.
- **Summary:** The slopes differ by nearly a factor of two.

### D-11: Only the capacitor changes with frequency

**Check.** Sec. II B 1 says the coupler bar length is varied between detectors, and for device A the inductor taper depends on the resonance frequency. The capacitor is therefore not the only component that changes with FD.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B 1
- **Would settle it:** Say why coupler length and taper cannot give the trend.
- **Summary:** The paper describes other components that vary with frequency.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
