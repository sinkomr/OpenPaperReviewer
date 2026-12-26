# Phase 3: Group D, Endurance and capacitive window

### D-01: Windows retained to 1e8

**Claim (verbatim).** "All configurations retained measurable polarization windows through 108 stress cycles." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4a: every band stays above about 55% of the initial window at 1e8 cycles. Stress was ±3.0 V at 100 kHz. In Fig. 3a (1 kHz PUND) the ascending branch at +3 V is at about +5 (SS), +3 (NL1) and +6 (NL2) µC/cm2, that is about 65%, 60% and 75% of the positive-going switching (80–85% at −3 V on the descending branch); at 100 kHz less would be expected from the frequency dependence of Ec (not measured here). The paper states the amplitude and says it maintains switching. Ec falls during cycling (Fig. 4b), which raises the switched fraction later on.

**Literature.** Not needed.

**Alternatives.** Partial switching lowers fatigue stress; the statement that a window survives is unaffected.

**Standard practice.** P-24.

**Strongest reading.** As written, under ±3 V, 100 kHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** No curve approaches zero; the stress was ±3 V, which in the 1 kHz PUND loops reaches about 60–75% of the positive-going switching.

### D-02: Final windows 70, 98, 105%

**Claim (verbatim).** "At 108 stress cycles, the mean 2Pr relative endurance reached approximately 70%, 98%, and 105% for SS, NL1, and NL2, respectively." (Results, p.7; Conclusion)

**Internal evidence.** Fig. 4a at 1e8: SS 70 (57–84), NL1 98 (62–134), NL2 105 (100–109), ±2 by reading. The NL1 and NL2 means lie at the middle of the min–max band (within reading error) at the points checked in all three panels, which is what two devices would give; SS also lies at or near the middle at most points. The paper states no count. The two-device reading is my inference.

**Literature.** Not needed.

**Alternatives.** The NL1 near-initial mean may describe no single device. The paper itself says it does not imply unchanged switching.

**Standard practice.** Device count and individual traces (P-19, P-22).

**Strongest reading.** The means are as plotted; NL1's final value varies between roughly 60% and 135% across devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Number of devices and the individual traces.
- **Summary:** The means match the plot, but the device number is not given and NL1 devices span about 62% to 134%.

### D-03: NL2 most stable window

**Claim (verbatim).** "NL2 showed the most stable measured window, although at lower initial polarization." (Conclusion)

**Internal evidence.** NL2 stays within about 89–110% throughout; SS falls to 57–84% and NL1 ranges over 62–134%.

**Literature.** Refs. [35] and [36] report better reliability for superlattices [C-011, C-020].

**Alternatives.** NL2 has lower Ec, so ±3 V drives it further past coercivity (3.0 − 2.47 = 0.53 V against 0.27 V for SS); this would be expected to stress it more, not less.

**Standard practice.** The device count is missing (P-19), noted under D-02.

**Strongest reading.** Among these films, under this protocol.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Within this protocol the NL2 band stays within about 89-110% and separates from SS at 1e8.

### D-04: NL1 late rise is non-switching

**Claim (verbatim).** "In NL1, the late increase in 2Pr coincided with loop rounding and asymmetry, suggesting a growing non-switching contribution." (Conclusion; Results p.7)

**Internal evidence.** Fig. 4 shows the late rise in 2Pr and in Ec; loop rounding is only in Figure S3.

**Literature.** Not needed.

**Alternatives.** Recovery of pinned domains or the onset of breakdown would also raise the value.

**Standard practice.** PUND after cycling would separate these (P-23).

**Strongest reading.** The window and both Ec rise after about 2e7 cycles.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** Figure S3, or PUND after 1e8 cycles.
- **Summary:** The loop shapes are in Figure S3, not supplied.

### D-05: Capacitive window 66% larger

**Claim (verbatim).** "its capacitive memory window was 66% larger than that of SS at a common subcoercive bias." (Abstract; Results p.8; Fig. 5)

**Internal evidence.** 2.31/1.39 = 1.66; 0.60/0.48 = 1.25; the branch separations of Fig. 5a agree. Fig. 5 is one 40 µm capacitor per configuration (caption). The ratio depends on bias: both windows vanish near −0.3 to −0.4 V; away from there Fig. 5b gives about 1.6–2. The wake-up state of these two devices is not stated. In relative terms NL1 is 2.31/26.5 ≈ 9% at 0.72 V and 0.60/26.3 ≈ 2% at 0 V. Both εr use d = 13 nm, so 1.66 is also the ratio of the capacitance windows and does not depend on thickness.

**Literature.** Ref. [33] links higher Pr and lower Ec to larger CMW and reports CMWε ≈ 20 on a different stack [C-008]; ref. [34] stresses that the read bias must avoid switching [C-009].

**Alternatives.** Device-to-device variation, a different wake-up state or imprint offset could change the ratio. The 2Pr spread in Fig. 3c is a few percent; the CMW spread is unknown.

**Standard practice.** Several devices with their spread, and a read-disturb check (P-19, P-25).

**Strongest reading.** The SS and NL1 capacitors shown differ by 66% at +0.72 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption; paper: Fig. 5b
- **Would settle it:** C–V on several woken devices of each type, with the spread, and repeated reads at +0.72 V.
- **Summary:** The ratio holds for one capacitor of each type at one bias; it is 25% at 0 V and device scatter is unknown.

### D-06: Zero-bias windows

**Check.** 0.60/0.48 = 1.25 and Fig. 5a agrees. The sentence is limited to the displayed traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Matches Fig. 5 for the displayed traces, which is how it is worded.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-05
- Registry changes made in this phase: none
