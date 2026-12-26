# Phase 3: Group C, Controls

### C-01: Persistence to 150 K

**Check.** Fig. S6 shows the features at 5-150 K with shifts in arrival time and some amplitude and shape change, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Features are visible at all ten temperatures.

### C-02: Probe-fluence control

**Claim (verbatim).** "This confirms that the observed picosecond-scale dynamics are not significantly affected by probe-induced perturbations under our experimental conditions." (Results, p. 7; S7)

**Internal evidence.** Fig. S8 shows ellipticity at 0.07-1.2 mJ/cm2. The picosecond features are in the rotation signal, and the paper says ellipticity lacks them. No rotation data against probe fluence are shown.

**Literature.** None needed.

**Alternatives.** Steady probe heating (milliwatts on a 2 µm spot) or photo-excited carriers could change the photoelastic constants that set the rotation shape; the ellipticity result makes a large effect unlikely but does not test the rotation shape.

**Standard practice.** Run the control on the observable that carries the claim (P-4).

**Strongest reading.** Ellipticity profiles are independent of probe fluence over a factor of 17. The rotation features also persist from 5 to 150 K (S5), so probe heating is unlikely to create them, and no conclusion of the paper depends on probe-fluence independence beyond this sentence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8, p. 33-34
- **Would settle it:** Rotation traces at two or three probe fluences.
- **Summary:** The probe-fluence test used ellipticity, which has no picosecond features.

### C-03: Direct excitation and probe

**Claim (verbatim).** "These results indicate that direct optical excitation and probe-induced perturbations have no significant influence on the measured picosecond-scale photoelastic response." (S7, p. 34)

**Internal evidence.** The leakage estimate (0.01 mJ/cm2) holds (A-01), and arrival after about 17 ns cannot be prompt optical excitation.

**Literature.** None.

**Alternatives.** Probe effects on the rotation shape, see C-02.

**Standard practice.** As in C-02.

**Strongest reading.** Direct pump excitation does not produce the features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S7
- **Would settle it:** Rotation against probe fluence.
- **Summary:** Pump leakage is excluded; the probe part is tested only on ellipticity.

### C-04: Extra layers

**Claim (verbatim).** "Therefore, within the experimentally relevant frequency range, the additional layers and surface roughness are not expected to significantly modify the temporal profile of the reflected acoustic pulse." (S8, p. 34-35)

**Internal evidence.** The estimate covers capping layers and roughness. Fig. S3 shows that Ta/W add echoes to the thickness signal.

**Literature.** None.

**Alternatives.** W has about 2.8 times the acoustic impedance of Mn3Sn by the paper’s constants, so the underlayer reflects part of the pulse.

**Standard practice.** Simulate with and without the layers in the optical signal (P-5).

**Strongest reading.** Cap and roughness are negligible below 0.3 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, S8
- **Would settle it:** Fig. 4e with the full stack.
- **Summary:** Plausible for cap and roughness; the Ta/W underlayer does alter the response in the paper’s own Fig. S3.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
