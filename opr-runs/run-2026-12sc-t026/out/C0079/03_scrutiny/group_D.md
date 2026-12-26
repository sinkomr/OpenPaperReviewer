# Group D: Maximum count rate

### D-01: 3-dB count rate

**Check.** Normalized SDE crosses 0.5 near 2.6e8 cps on the flux axis; 0.5 x 2.6e8 = 1.3e8 cps, consistent. The axis labelled incident photon flux equals the count rate at unit normalized efficiency (at 2.0e9, 0.12 x 2.0e9 = 2.5e8), so it is not the incident photon rate unless the system efficiency were 100%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted points; flux axis is normalized.

### D-02: Maximum measured count rate

**Claim (verbatim).** "For a single SNSPD with a kinetic inductance of approximately 200 nH, the MCR readout enables a maximum measured count rate of 254 Mcps" (Abstract; Fig. 6)

**Internal evidence.** Fig. 6 ends at 254 Mcps at the highest flux applied, with the curve still rising. Counting was by threshold on oscilloscope records; threshold, record length, bias current, light source and checks for false or missed counts are not given, and the waveforms are in the missing supplement.

**Literature.** Count rates above 200 Mcps have been reported with other SNSPD architectures [C-007].

**Alternatives.** Noise or reflection triggers, or afterpulsing, at high flux: not excluded by anything shown.

**Standard practice.** P-6 departs.

**Strongest reading.** 254 Mcps was the largest rate recorded by this threshold procedure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. 3.3
- **Summary:** The figure shows it; counting details needed to audit it are missing.

### D-03: Readout no longer the dominant limit

**Claim (verbatim).** "at which the readout circuit is no longer the dominant limiting factor of the detector's count-rate capability." (Abstract; Secs. 3.3, 4)

**Internal evidence.** The argument is that 254 Mcps is comparable to 1/tau_e = 50 ohm/200 nH = 250 MHz. The endpoint depends on the largest flux applied (the curve is still rising), 1/tau_e is not a ceiling for an exponentially recovering detector under random light, and normalized SDE is already 0.5 at 130 Mcps and 0.12 at 254 Mcps. No other readout was measured on this device. Fig. 6 also labels 254 Mcps as approximately L_k/R_L, which has units of time (it should be R_L/L_k).

**Literature.** DC-coupled readout has been shown to make count rate follow the model set by the reset time [C-002]; no such model is compared here.

**Alternatives.** The same device might reach the same endpoint with an attenuator or resistor to ground.

**Standard practice.** P-4 departs: no control. P-9: no calculation of count rate versus flux from SDE(I) and tau_e.

**Strongest reading.** With MCR the device still counted, without latching, up to a rate comparable to R_L/L_k.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Sec. 3.3; C-002
- **Would settle it:** Compare Fig. 6 with the count rate predicted from measured SDE(I) and L_k/R_L, and with a conventional or DC-coupled readout on the same device.
- **Summary:** Reaching a rate near R_L/L_k is shown; that the readout is not limiting is not tested.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
