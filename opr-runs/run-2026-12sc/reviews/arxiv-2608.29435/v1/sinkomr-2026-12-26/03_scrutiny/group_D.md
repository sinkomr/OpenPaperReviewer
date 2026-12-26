# Group D: Parametric gain

### D-01: Switch to the high branch

**Check.** Fig. 4(a) shows a single dip at high pump frequency evolving into dip plus bright mirrored feature as ωp is lowered. In the Kerr model this side is continuous with the low-amplitude state until the fold; the branch wording is a description, and the data show the mirrored response it refers to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in Fig. 4(a).

### D-02: Tracking and broadening

**Check.** Fig. 4(a) shows both features moving down with the pump and the bright feature growing toward the jump.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in Fig. 4(a).

### D-03: Maximum amplification of 15 dB

**Claim (verbatim).** "The gain of the device was maximized by further decreasing the pump frequency, showing a maximum amplification of 15 dB." (Abstract)

**Internal evidence.** Fig. 4(b) peaks at 10 dB on a −5 dB off-resonant baseline: 15 dB, as stated, and Sec. 3.3 says how it is referenced. It is one trace. No pump-off trace is shown, the probe power for Fig. 4 is not stated, and the maximum is the last point before the jump on a 6 kHz grid: in the model with the paper's parameters, peak gain changes from about 14 to 40 dB within the last few kHz, so the number is set by the step as much as by the device.

**Literature.** Gains of 2 and 8 dB were reported with this procedure in an Al device [C-002]; larger gains are routine in dedicated amplifiers [C-015].

**Alternatives.** Pump-induced compression of the following amplifiers would change baseline and peak together. The pump-off transmission at the peak frequency, far from the bare resonance, would equal the baseline.

**Standard practice.** Pump-off reference, probe power, repeat (P-13, P-16).

**Strongest reading.** A transmission increase of 15 dB over the off-resonant baseline was observed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Sec. 3.3
- **Summary:** Read directly from Fig. 4(b); single trace.

### D-04: Bandwidth about 300 kHz

**Check.** From the embedded image of Fig. 4(b) the −3 dB full width is 316 ± 30 kHz. The probe power is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 4(b).

### D-05: Operates as a four-wave-mixing parametric amplifier

**Claim (verbatim).** "We showed the resonator can be operated as a parametric amplifier in the 4-wave-mixing regime providing a maximum gain of 15 dB." (Sec. 4)

**Internal evidence.** Figs. 3 and 4 show pumped mirrored response, a generated idler and 15 dB transmission gain. Noise, saturation and stability are not measured, and the paper says noise and dynamic range remain to be studied.

**Literature.** Operation of a high-Q Kerr cavity as an amplifier beyond bifurcation follows [C-002].

**Alternatives.** Nothing further is claimed here than gain.

**Standard practice.** Noise temperature and compression point for an amplifier claim (P-17); the paper presents them as future work.

**Strongest reading.** The pumped resonator amplifies a probe by up to 15 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** Gain and idler are shown; noise performance is not claimed.

### D-06: Gain attributed to a Kerr oscillator based on the nanobridges

**Claim (verbatim).** "Parametric amplification in a Kerr Oscillator based on Ne FIB Nanobridges" (Title)

**Internal evidence.** Low-power K is consistent with a Josephson estimate (B-02) and changes with field. At the gain point, however, the paper's model (Fig. 4(c) parameters) needs nc ≈ 4.1 × 10^8, 13 times beyond the largest nc in Fig. 2(b). With E = nc h f = Ltot I0²/4 (λ/4 resonator, Z0 = 50 Ω assumed) the peak current is 1.7 mA, against a zero-field SQUID critical current of 0.66 mA for two 330 µA bridges. At zero flux, a power-independent bound points the same way: the Josephson part of the SQUID inductance moves f0 by at most f0 LJ,SQ/Ltot ≈ 1.3 MHz in total, and raising the current to Ic increases its effective value by 4/π − 1 = 27% for a sinusoidal junction, a self-shift of the pumped mode of about 0.35 MHz. The model's upper branch at the gain point needs about 0.88 MHz. In Fig. 3(a) the dip sits 2.25 MHz below f0 at −40 dBm; that is a probe (sideband) frequency, not a self-shift, but read with Eq. 5 it implies about 1.3 MHz. The bound assumes no flux suppression of the SQUID critical current; the field of Figs. 3 and 4 is not stated, and a 2.5-fold suppression (to about 0.26 mA) would admit 0.88 MHz while widening the current excess.

**Literature.** The group's related Ne-FIB Nb nanobridge resonator (an rf-SQUID, so only indicative) tuned by only 300 kHz over its whole flux range and had bridge critical currents of 235–320 µA [C-003]. Skewed current–phase relations in Nb constrictions are modelled as a junction plus linear inductance [C-004], which does not raise the bound. The source of the 330 µA value [C-005] was not open.

**Alternatives.** Kinetic-inductance nonlinearity of the Nb film or constricted resonator end, quasiparticle heating and phase slips all give power-dependent red shifts; none is tested, although the chip has other resonators.

**Standard practice.** A SQUID-free resonator under the same pumping, f0 versus flux, and gain versus flux (P-7, P-8, P-11, P-19). The claim needs at least one of these.

**Strongest reading.** Parametric gain is observed in a resonator terminated by a Nb nanobridge SQUID, with a Kerr-like response. That the bridges' Josephson nonlinearity produces it at the gain pump power is not shown. Sensitivity: the current estimate scales as the square root of on-chip power (8 dB less power than nominal would bring I0 down to Ic); the shift bound does not depend on power calibration and, at zero flux, scales as 1/(Z0 Ic): at Ic = 235 µA it is about 0.5 MHz, and it would reach 0.9 MHz only for Z0 near 25 Ω with that Ic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Sec. 3.3, Fig. 3(a), Fig. 4 caption; C-003
- **Would settle it:** Gain and Kerr shift measured against flux, and the same pump sweep on a SQUID-free resonator of the same chip.
- **Summary:** Gain is real; its origin in the bridge nonlinearity at the gain point is not established.

### D-07: First four-wave-mixing gain with Nb nanobridges

**Check.** Two web searches in this run found no earlier report of four-wave-mixing gain with Nb nanobridges; [C-004] reports Nb nanobridge Kerr circuits without gain. The searches were limited, and the claim is hedged ('to our knowledge'). It refers to a device containing the bridges; see D-06 for attribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counterexample found in a limited search.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
