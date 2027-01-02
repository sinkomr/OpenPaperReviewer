# Group D: interpretation of the frequency dependence

### D-01: frequency-selective interaction

**Claim (verbatim).** "the data demonstrate a highly frequency-selective interaction between the applied microwave field and the EMP system." (Sec. IV)

**Internal evidence.** The response at a given set power does vary strongly and non-monotonically with pump frequency (Figs. 4, S3). But no reference plane for the pump power, no power at the device, and no line or package transmission against frequency, is reported (P-5, P-15). Digitized from Fig. 5, the 551.5 MHz traces for 1, 2, 3, 5, 6 and 8 GHz are close to the 9 GHz trace shifted along the power axis: at thresholds of −17, −14 and −11 dB the shift for a given frequency is nearly the same (for example 13.5, 12.0, 11.3 dB at 1 GHz; 16.5, 16.0, 15.7 dB at 3 GHz; 14.5, 14.1, 13.6 dB at 8 GHz). The shifts relative to 9 GHz are about 11 to 19 dB (reading uncertainty about 1 to 2 dB). Fig. S3 shows the same sequence (notch deepens, then fills) starting anywhere from about −55 dBm to −15 dBm. A single response to the power that actually reaches the sample, times a frequency-dependent delivery factor, produces exactly this. The 4 and 7 GHz nulls then need a factor roughly 35 dB or more below that of 9 GHz.

The paper's wording that the response depends on coupling to the "device and its electromagnetic environment" (Sec. IV) admits the path but does not test it. A 35 dB delivery loss confined to 4 and 7 GHz would be large, so device absorption remains possible.

**Literature.** A related QAH microwave study calibrates the amplitude at the sample against frequency, with a through line and a diode detector, before comparing frequencies [C-002].

**Alternatives.** Standing waves and resonances in cables, attenuators, bond wires, the inductor network and the sample box, generator output against frequency: none is measured. Intrinsic frequency dependence of absorption in the film: also possible, and not separable with these data.

**Standard practice.** Calibrate delivered power, or at least measure pump transmission at room or base temperature with a through (P-15).

**Strongest reading.** At equal stated pump power, the response depends strongly on pump frequency. Whether that is a property of the EMP system or of the path to it is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, S3; C-002
- **Would settle it:** Replot the response against calibrated power at the device for each pump frequency.
- **Summary:** Selectivity in the set power is shown; selectivity of the device is not separated from the pump line.

### D-02: distinct from microwave-induced breakdown

**Claim (verbatim).** "This behavior is qualitatively distinct from the microwave-induced breakdown of QAH transport reported in Ref.18." (Sec. IV)

**Internal evidence.** The argument is that strong and absent responses occur at neighbouring frequencies. That argument needs equal field at the sample, which is not established (D-01).

**Literature.** Ref. 18 reports, for V-doped films and 1 to 25 GHz, a breakdown amplitude at the sample that falls with frequency, attributed to heating of puddles, using calibrated amplitudes [C-002].

**Alternatives.** The same heating mechanism with uneven power delivery gives the observed pattern.

**Standard practice.** Compare at calibrated amplitude (P-15, P-16).

**Strongest reading.** The raw frequency dependence differs from that reported after calibration in Ref. 18; the mechanisms have not been shown to differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Sec. IV; C-002
- **Would settle it:** Onset amplitude at the sample against frequency, compared with the law in Ref. 18.
- **Summary:** An uncalibrated frequency axis is compared with a calibrated one.

### D-03: not frequency-monotonic heating

**Claim (verbatim).** "The observed perturbation therefore cannot be described by a simple frequency-monotonic heating picture alone." (Sec. IV)

**Internal evidence.** The data are non-monotonic in set power. Heating depends on absorbed power, which is not measured. The claim is not one the abstract depends on, so it is not marked headline.

**Literature.** As for D-02 [C-002].

**Alternatives.** Heating whose drive follows the transmission of the pump path: explains the pattern, including the shifted but otherwise similar power curves (D-01).

**Standard practice.** Temperature dependence of the spectra compared with pump dependence at matched absorbed power (P-16). The paper has spectra at 50, 58 and 260 mK but does not make this comparison.

**Strongest reading.** Monotonic heating with equal delivered power at all frequencies does not fit; that premise is not shown to hold.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 5, S3; C-002
- **Would settle it:** The same comparison at calibrated equal power.
- **Summary:** Heating is not excluded without delivered power.

### D-04: device and environment

**Check.** As worded, "the QAH device and its electromagnetic environment" includes the wiring and package, which is the ordinary reading of the data. It is an inference that any frequency-dependent delivery would satisfy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True in the broad sense that includes the pump path.

### D-05: possible contributions and Ref. 24

**Claim (verbatim).** "Possible contributions include frequency-dependent microwave absorption, coupling to localized charge degrees of freedom, and the impedance of the coupled EMP–resonator structure.24" (Sec. IV)

**Internal evidence.** Offered as possibilities.

**Literature.** Ref. 24 is a DC magnetotransport study of a 2D electron gas under a hovering split-ring resonator, on vacuum-field changes of quantum Hall gaps. It does not treat microwave drive or the impedance of a plasmon–resonator circuit [C-005].

**Alternatives.** Pump-line transmission, the most direct contribution, is not listed.

**Standard practice.** Cite a source that bears on the mechanism.

**Strongest reading.** The possibilities are reasonable; the citation does not support the one it follows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Replace or drop Ref. 24.
- **Summary:** Ref. 24 does not address this mechanism.

### D-06: robustness at selected frequencies

**Claim (verbatim).** "EMP transport can remain remarkably robust against microwave irradiation at selected drive frequencies while exhibiting a strong response at neighboring frequencies." (Sec. IV)

**Internal evidence.** The nulls are seen in |S32| at 4 and 7 GHz set frequencies (C-02). "Robust against irradiation" requires that the irradiation arrived; the pump's arrival at the device at 4 and 7 GHz is not demonstrated by any other observable.

**Literature.** As for D-01 [C-002].

**Alternatives.** Little power delivered at 4 and 7 GHz: not excluded.

**Standard practice.** An independent witness of delivered power, such as device heating or a calibrated detector (P-15).

**Strongest reading.** The transmission is nearly unchanged for certain generator settings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Figs. 4, 5, S3
- **Would settle it:** Show that 4 and 7 GHz deliver the same power to the sample as their neighbours and still give no response.
- **Summary:** Insensitivity to a setting is shown, robustness of the transport is not.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: D-03 marked not headline
