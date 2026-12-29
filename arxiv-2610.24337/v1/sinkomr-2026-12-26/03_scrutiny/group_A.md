# Group A: Mission context and prototype design

### A-01: mission description

**Check.** The FIRESS preprint (C-005) and the PRIMAger preprint (C-006) confirm two instruments and a 1.8 m cooled telescope. The PRIMAger preprint gives its long-wavelength limit as 264 um, not 261; the published version was not opened, so this is only noted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-005; C-006
- **Summary:** Consistent with the instrument papers' abstracts and text.

### A-02: mapping-speed forecast

**Check.** A forecast, not tested here. The preprints of [2] and [3] (C-005, C-006) do not state it in these words as far as searched; C-001 states an orders-of-magnitude sensitivity gain over earlier far-infrared observatories, and mapping speed scales as the inverse square of the noise-equivalent flux.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** A design forecast that follows from the large sensitivity gain reported elsewhere.

### A-03: flight FPGA board

**Check.** A design statement, repeated in C-001 (Sec. III and abstract).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Same design as in the cited earlier paper.

### A-04: equivalent parts

**Check.** Not itemised here. C-001 says the prototype uses evaluation modules of the candidate flight ADC, DAC and FPGA, and X-Microwave blocks for the RF board; that is the sense in which the statement holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The earlier paper describes evaluation modules of the flight-candidate chips.

### A-05: KIDs as leading technology

**Check.** Background statement; nothing in the review depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. 1
- **Summary:** A common field view; not tested by the paper.

### A-06: calibration sweep software

**Check.** Method description; Fig. 3 shows the product of such a sweep.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 3
- **Summary:** Description consistent with the sweep shown.

### A-07: new material

**Check.** C-001 reports a FIRESS comb, 100-tone loopback noise and states that deglitching in firmware was still in progress; the cross-talk, PRIMAger-mode noise, detector sweep and firmware removal here are new.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Cross-talk, second-zone noise, sweeps and on-board removal are not reported in the earlier paper.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
