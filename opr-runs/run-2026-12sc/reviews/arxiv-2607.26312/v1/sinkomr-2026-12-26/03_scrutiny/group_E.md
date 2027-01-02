# Phase 3: group E, Time-domain analysis

### E-01: Two packets in processed S21

**Check.** The vector data of Fig. 6 give envelope peaks at 86.6 and 126.0 ns. This concerns the processed trace only; times before 70 ns are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** The plotted trace has envelope maxima near 86.6 and 126.0 ns.

### E-02: Velocities and mode assignment

**Claim (verbatim).** "this corresponds to group velocities of roughly 5900 and 4000 m/s, corresponding to Sezawa and fundamental Rayleigh modes, respectively [22]." (Sec. V)

**Internal evidence.** 500 um/85 ns = 5900 m/s and /125 ns = 4000 m/s: arithmetic agrees. In the Fig. 6 data 99.9 % of the energy lies between 5.3 and 6.2 GHz apparent frequency (sample step 0.081 ns, so true RF frequencies may be aliased or offset), and the windows 70-108 and 108-145 ns have the same line structure there. A transducer of fixed period selects one wavelength, at which the Sezawa branch lies above the Rayleigh branch in frequency (separate bands in [C-008]), so arrivals of the two modes should not share spectral lines. The 5900/4000 ratio is of group velocities, so it does not fix the size of the difference.

**Literature.** Velocities of a few km/s, Sezawa above Rayleigh, are typical of ScAlN on SiC [C-008]; [22] does not show in its abstract a dispersion for this case [C-006].

**Alternatives.** Echoes of one signal between mismatched tapers, bonds or cables; a repeated feature from the gate and window; electrical delay. None is excluded.

**Standard practice.** Sliding-window spectra, a second delay length, and a control (P-3, P-10).

**Strongest reading.** The delays are numerically compatible with SAW velocities over 500 um.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-008; C-006
- **Would settle it:** Spectrum of each gated packet, and delay scaling with a second device length.
- **Summary:** The two packets contain the same frequencies, which two SAW modes of one periodic transducer should not.

### E-03: Modes unambiguously identified

**Claim (verbatim).** "both the fundamental Rayleigh and Sezawa modes are unambiguously identified in time domain analysis." (Sec. VI; Sec. V)

**Internal evidence.** Fig. 6 is the only time-domain result. It comes from S21 with no transmission calibration (D-01), after a gate whose limits and a Kaiser window whose parameter are not given. Only 70-150 ns is shown. The two windows share their frequency content (E-02). Velocities are obtained by assuming the path is acoustic and 500 um long.

**Literature.** No source gives the expected velocities at this device's (unstated) wavelength.

**Alternatives.** Multiple reflections in cables and tapers; electrical delay in about centimetres of slow nanowire plus tapers; processing. A single meander passage of a few cm at 1.3e7 m/s is only a few ns, so single-pass EM delay does not explain 126 ns, but multiple reflections are untested. In favour of acoustics, each packet is about 20 ns wide at half maximum, near the 18 ns (35 ns base) expected from two 0.07 mm transducers at 4000 m/s. The faster mode should give about 12 ns, yet the early packet is as wide. This assumes 0.07 mm lies along the propagation direction (see C-02). Sec. V also says the fundamental mode cannot be unambiguously identified in the frequency data without imaging.

**Standard practice.** Delay proportional to length on two or more devices; disappearance on a control; raw data.

**Strongest reading.** Delayed signals appear at times compatible with SAW propagation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 5
- **Would settle it:** Repeat with a second delay length: the arrivals must shift by (change in D)/v.
- **Summary:** One device, one delay length, undisclosed gating, identical packet spectra and no control do not identify either mode.

### E-04: Agreement with platform dispersion

**Claim (verbatim).** "the extracted group velocities are in strong agreement with the well-studied dispersion of the ScAlN on SiC platform." (Sec. V)

**Internal evidence.** The comparison has no numbers on the model side, and lambda_A of the device is not stated, so kh and hence velocity cannot be predicted from the paper.

**Literature.** The abstract of [22] describes delay lines with standard and focusing IDTs [C-006]; full text not opened.

**Alternatives.** Any delays between about 70 and 150 ns over 0.5 mm give km/s velocities.

**Standard practice.** Predicted group velocities with uncertainty at the measured frequency.

**Strongest reading.** The values are of the usual order for SAWs on fast substrates [C-008].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-008; paper: Sec. V
- **Would settle it:** Plot measured velocities on a computed dispersion diagram for this stack.
- **Summary:** No dispersion curve, wavelength or predicted velocity is given.

### E-05: Delay line with 125 ns delay

**Claim (verbatim).** "experimentally confirmed through demonstration of a 500 µm delay line exhibiting a 125 ns time delay" (Abstract)

**Internal evidence.** The device exists (C-01) and Fig. 6 has a packet near 126 ns. A larger packet arrives at 86.6 ns, so 125 ns is not the delay of the line as a whole. Attribution to a Rayleigh wave fails for the reasons in E-02 and E-03.

**Literature.** Not needed.

**Alternatives.** Echoes or processing (E-03).

**Standard practice.** Length scaling and control.

**Strongest reading.** A device of 500 um length whose processed transmission has a component delayed by about 126 ns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Fig. 4a
- **Would settle it:** A second delay length.
- **Summary:** A 500 um two-transducer device shows a processed packet at 126 ns; that it is an acoustic delay is not shown.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
