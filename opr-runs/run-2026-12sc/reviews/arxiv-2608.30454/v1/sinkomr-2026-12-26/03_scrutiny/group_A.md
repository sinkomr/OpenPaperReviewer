# Group A: Device, simulation and design

### A-01: Bare resonator

**Check.** The deposited fit parameters give f0 = 5.520519 GHz and QL = 8133.6 [C-001], matching Fig. 2(b). The text cites Fig. 2(a), the microscope image; the panel meant is (b). No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited fit file gives 5.5205 GHz and Q = 8134.

### A-02: Loaded resonators

**Check.** Deposited fits: 5.518680 GHz, Q 1029.0, f0/Q 5.36 MHz; 5.385843 GHz, Q 715.2, 7.53 MHz [C-001]. Each configuration is a separate chip, so the 2 MHz and then 133 MHz steps are not a measured per-stripe shift; no conclusion uses them that way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match the deposited fits; one device per configuration.

### A-03: Origin of the added loss

**Check.** Magnetic-layer and fabrication losses are the expected causes, and the sentence allows both. The contributions are not separated, and nothing later depends on the split.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary mechanism; the text already names other fabrication losses.

### A-04: Simulated angle dependence

**Check.** The deposited FFT spectra [C-001] have maxima at 5.638, 5.418 and 5.258 GHz for 0, 25 and 50 degrees. Shape anisotropy predicts this sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Deposited spectra peak at 5.638, 5.418, 5.258 GHz; the data show the same trend.

### A-05: Simulated static magnetization

**Check.** The deposited tables give a mean magnetization angle of 22.97 degrees at 25 and 46.60 degrees at 50 [C-001], a lag of 2 to 3.4 degrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Simulation tables give 23.0 and 46.6 degrees for fields at 25 and 50 degrees.

### A-06: Shortened simulated stripe

**Check.** A prism demagnetizing-factor calculation (formula as recalled, not read in this run [C-009]; factors sum to 1) with Ms = 1005 mT gives Nwidth - Nlength terms of 4.45 mT (14 x 100 um), 5.15 mT (14 x 900) and 5.90 mT (12 x 900). The trend with angle is unchanged. The simulated width (14 um) differs from the device (12 or 13 um), which matters more than the length for any quantitative comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative result survives; anisotropy field differs by some 14% with length and more with width.

### A-07: Extraction of spin-dynamics profiles

**Check.** Fig. 1(b) shows static magnetization and Fig. 1(c) spectra. No spatial map of the dynamics appears, and no angle is quoted. Nothing later uses a mode profile. Would settle it: the mode-amplitude maps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction, p. 1
- **Summary:** No dynamic mode profile or extracted angle is shown.

### A-08: Separate tuning by one field angle

**Claim (verbatim).** "This alignment enables us to separately tune their ferromagnetic resonance frequency by exploiting their shape anisotropy" (Abstract)

**Internal evidence.** Coupled-mode fits to the deposited two-stripe maps [C-001] give resonance fields of about 22 to 23 mT (both, at 25/-25), 20.5 and 25.1 mT (45/-5), 21.1 and 28.0 mT (60/10), and 21.3 and 29.0 mT (65/15). The field-linewidth implied by the same fits is about 3 mT, so the two are resolved at large angles.

**Literature.** Shape-anisotropy tuning of a single Py stripe on such a resonator is reported in [C-002].

**Alternatives.** A change of the resonator itself with field angle would move both features together; the measured splitting between the stripes changes, so it does not explain this.

**Standard practice.** One knob (angle) sets the detuning and the field magnitude sets the mean; the two frequencies are not independently settable. The conclusion says "though not completely independently" (p. 5) (P-8).

**Strongest reading.** The angle controls the difference of the two resonance frequencies; this is what the abstract's sentence means when read with p. 5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted resonance fields of the two stripes move apart with angle; the paper states the tuning is not independent.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
