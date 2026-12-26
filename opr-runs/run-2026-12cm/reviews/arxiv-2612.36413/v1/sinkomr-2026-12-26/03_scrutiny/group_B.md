# Phase 3: Group B, Positioning and imaging

### B-01: Capacitive search resolution

**Check.** Fig. 2(b.2-b.4) follow the metal and gap geometry of the optical image; finger stripes of about 5 um period (estimated from the 50 um bar) appear in b.4. The maps carry step units only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 maps follow the electrode geometry, with fingers a few um apart visible.

### B-02: Smallest distinguished features

**Check.** The stripes in b.4 have a period of about 10 steps (about 4.4 um), so lines of about 2 um width. The tip height is stated, not shown; map axes in um would make this checkable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Finger-scale stripes of about that width are visible in Fig. 2(b.4).

### B-03: Maximum scan area

**Check.** The largest map (purple box in Fig. 2b.1) is about 175 um on a side, about 0.03 mm2. A large-area map with its scan time would show the capability; it may well be within positioner travel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** the measurement or record named in the check above
- **Summary:** The maps shown cover about 0.03 mm2 at most.

### B-04: Feedback response time

**Claim (verbatim).** "Implementation on a fast input/output board [NI PCIe 5321, see Fig. 1(a)] reduced the feedback response time to below 20 µs" (Sec. III)

**Internal evidence.** No measurement of the loop response is shown. The current converter's own 10-90 % time (Fig. 4b) is 18-19 us, time constant about 8 us, before board latency.

**Literature.** Not a literature question.

**Alternatives.** The figure may refer to the board's software latency only, not the closed loop.

**Standard practice.** A measured step response of the loop (P-2).

**Strongest reading.** A response of order tens of us is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 4(b)
- **Would settle it:** A recorded trace from current threshold crossing to piezo command.
- **Summary:** No loop timing is shown; the converter step alone takes about 18 us.

### B-05: Robustness of touch scanning

**Check.** Figs. 3(a,b) show the mode works on 20 nm steps. No comparison with constant-current scanning or tip-crash count supports 'substantially reduces'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** the measurement or record named in the check above
- **Summary:** No comparison of tip damage or tuning effort is reported.

### B-06: Imaging of test structure

**Check.** Line profiles show flat-topped pillars 18-20 nm high at both temperatures with noise of a few nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Steps of about 20 nm are resolved at 300 K and 77 K.

### B-07: Lateral resolution of topography

**Claim (verbatim).** "The lateral resolution of the instrument is at the nanometer scale, which is more than enough to resolve the typical grain size of various thermally evaporated metal films" (Sec. III; Abstract)

**Internal evidence.** Fig. 3(c1) resolves grains about 30 units across with boundaries; read as nm (see B-08) this is grain-scale imaging. Step edges in Fig. 3(b2) are sharp to about 0.01-0.02 um. No edge-width or known-period measurement is given.

**Literature.** Not a literature question.

**Alternatives.** Tip convolution limits lateral resolution to the apex geometry; the stated 10 nm radius is not shown.

**Standard practice.** A quoted resolution from an edge profile with length calibration of the piezos (P-14).

**Strongest reading.** Features on the scale of roughly 10 nm are resolved; atomic resolution is disclaimed by the paper. The claim concerns topography, not noise (see E-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c)
- **Summary:** Grains of about 30 nm and step edges near 10 nm are resolved, reading Fig. 3(c) axes as nm.

### B-08: Units of Fig. 3(c)

**Claim (verbatim).** "(c) grains of Au thin film on a glass substrate measured at 4.2 K." (Caption of Fig. 3)

**Internal evidence.** Panels (c1) and (c2) label X and Y in um, spanning 140 um, with height -1 to 2 nm. Grains 30 um across with 2 nm relief on an evaporated film, scanned in the fine piezo mode, are not credible; Sec. III speaks of nanometer resolution and grain size.

**Literature.** Not a literature question.

**Alternatives.** A labelling error (nm typed as um) explains everything.

**Standard practice.** Correct axis units (P-9).

**Strongest reading.** The image shows Au grains; the lateral scale as printed is wrong by what appears to be a factor of 1000.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Corrected axis labels with the piezo length calibration.
- **Summary:** Panel axes read micrometres (140 um field) where nanometres must be meant.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
