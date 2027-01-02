# Group D: Spectrum and model

### D-01: quantized modes resolved

**Check.** Fig. 2b shows eight separated peaks with spacings of 80-215 MHz, far above their widths; Fig. 2c shows at least four ridges and Fig. 3c many more. Spacings match the review's WKB calculation to about 3% (D-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Separated radial modes are plainly resolved with a single NV.

### D-02: linear spectrum with 2 MHz half width

**Claim (verbatim).** Registry D-02 (p. 2).

**Internal evidence.** The 2 MHz comes from one Kittel line at 0.185 T and −7 dBm (B-04). In Fig. 2b (0.280 T) the lower-mode half widths read about 3-5 MHz (marker size limits this), mode 3 more and double-topped. Fig. 2b is taken at −5 to +7 dBm, although bistability starts at −3 dBm for the Kittel mode at 0.86 GHz; the antenna response at 3.35 GHz is not given. The Kittel peak is about 35 µT at z = t. Eq. (1) with a J0 profile (coefficient 0.065 at z = t, review calculation) then gives θ0 ≈ 4.6° and, by Eq. (3), a Kerr shift of about 8 MHz, several times η ≈ 2.3 MHz (η0 + αω). The paper's own criterion for a linear spectrum is a Kerr shift below η (p. 1) (P-12).

Without those relations: that 35-38 µT at z = t corresponds to about 30 µT at z = 2t for the same angle, 1.5-2 times the 15-20 µT dip of Fig. 1e at the −3 dBm onset of bistability; the Kittel line also has a longer low-frequency side than high-frequency side.

**Literature.** Not applicable.

**Alternatives.** Eqs. (1) and (3) may not close (C-05): then the angle is uncertain, and linearity still has no direct test. A much flatter profile would raise the inferred shift further.

**Standard practice.** Show that peak position and width do not change with power.

**Strongest reading.** A mode-resolved spectrum with line widths of several MHz at weak to moderate drive; linearity is shown for none of the higher modes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 1-3, Figs. 1e, 2b, Eqs. (1), (3)
- **Would settle it:** Fig. 2b repeated at 6 and 12 dB lower power with fitted positions and widths.
- **Summary:** Modes are resolved, but the 2 MHz width and linearity are not shown for the spectrum.

### D-03: only zero-orbital-momentum modes excited

**Check.** A uniform in-plane drive on a centred, axially symmetric disk couples only to the azimuthally uniform modes by symmetry; the observed peaks match that family. Antenna uniformity is not measured. Refs 35, 36 were not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard symmetry selection rule, consistent with the peaks.

### D-04: parameter-free agreement in frequency and field dependence

**Claim (verbatim).** Registry D-04 (p. 2; summary).

**Internal evidence.** The review solved Eq. (4) with the printed dispersion and Table I, using the thickness-averaged Nzz of the disk (N(0) = 0.972). Mode spacings agree with the paper's ticks and dots to about 3%. Absolute frequencies do not (MHz, review minus paper): at 0.280 T, Kittel 3459 against 3353 (+106; n = 7: +79); at 0.216 T, 1619 against 1645 (−26; n = 6: −56); at 0.1911 T, 900 against 1002 (−102); at 0.185 T, 722 against Kittel data at 857 (−135). The sign changes between fields, so no single convention explains it: a phase term of 3/4 instead of 1/2 moves all values up by about 55 MHz and leaves the field dependence unchanged. Independently of the review's code, the paper's own predicted values give f − γH0 = −4.68 GHz (0.280 T), −4.55 (0.216 T) and −4.48 (0.1911 T), whereas the stated model is linear in γH0 to about 10 MHz here. Reproducing the paper's Kittel markers needs fields of about 0.2763, 0.2169 and 0.1947 T. At 0.1911 T the dots of Fig. 2c do lie on the measured ridges; it is the stated model that does not give them there. Fig. 2c carries predictions at one field only, 0.1911 T, which the text never explains, so the field dependence is not compared with the model (P-3, P-7).

**Literature.** The Damon-Van de Vaart construction is standard [C-011].

**Alternatives.** Stated fields are nominal and the model was evaluated at fields fitted per run; or a different γ or Ms per run. Either is an adjustable parameter or an unstated input. An error in the review's calculation would not remove the inconsistency among the paper's own predicted values.

**Standard practice.** State the field used in each calculation and how it was measured; overlay model curves against field.

**Strongest reading.** The relative mode spacings agree with a parameter-free dipolar model; the absolute frequencies agree only with a field (offset of 0.9-3.7 mT) chosen for each data set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c, 3c, Eq. (4), Table I
- **Would settle it:** The script and field values behind the ticks, and the NV-measured field for each run.
- **Summary:** Spacings agree, but markers cannot all come from the stated model at the stated fields.

### D-05: rigid translation at high field, compression at low field

**Check.** The Fig. 2c Kittel ridge has slope about 28.4-28.7 GHz/T and the ridges converge toward saturation. "High field" here means up to 0.200 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 2c over its range.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
