# Group E: Uncertainty and resolution

### E-01: u(Bpk) = 8.3%

**Claim (verbatim).** "The combined relative standard uncertainties are 8.3% for Bpk" (abstract)

**Internal evidence.** ½√(15² + 7²) = 8.3%: correct arithmetic for u(Qk) = 15% and u(Pk) = 7%. The 15% is the post-adjustment maximum in FIG 16. The JN1 806 MHz data of FIG 11 carry Bpk bars of about ±21% (35 ± 7.4 mT), as expected from the pre-adjustment u(Qk) ≈ 45%. The JN1 400 MHz points also carry about ±11% (60.2 ± 6.6 mT), which the pre-adjustment u(Qk) of about 13% in FIG 16 does not explain. So the figure is not a bound for data the paper presents. Eq. 2 also contains c2, taken from simulation at an inferred gap; neither is given an uncertainty (P-3).

**Literature.** The 7% RF-power figure is cited to an unpublished talk [36] that was not opened [C-010].

**Alternatives.** Pk calibration errors are common to Qk and Bpk and partly cancel, which would lower the number; missing c2 and gap terms would raise it.

**Standard practice.** A complete budget with simulation constants.

**Strongest reading.** For the adjusted coupler setting and excluding simulation constants, u(Bpk) is at most about 8%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: FIG 11, FIG 16, Eq. 19
- **Would settle it:** a budget including c2 and gap, with the configuration of each dataset labelled.
- **Summary:** Holds at most for the adjusted couplers; plotted Nb bars reach about 11% (400 MHz) and 21% (806 MHz), and c2 is omitted.

### E-02: u(Rs) below 18% for r < 0.9

**Claim (verbatim).** "and below 18% for Rs when r = PDC2/PDC1 < 0.9." (abstract)

**Internal evidence.** √(16.6² + (0.5√(1+0.81)/0.1)²) = 17.9%: correct under the stated inputs. But FIG 11 and FIG 12 show JN1 806 MHz bars of about ±42%, and FIG 11 shows about ±22% at 400 MHz and 60 mT, where r is far below 0.9. The budget omits c1 and the gap, the uniform-Rs and heating-profile assumptions, repeatability (u_m in Eq. 8) and any parasitic-heating bias. The plotted bars also do not follow Eq. 24 at low signal: for P1, 400 MHz, 4 K, 5 mT, ΔP = 26e-9 × 2.5e-5 / 4.43e-9 = 0.15 mW against PDC1 ≈ 22 mW (FIG 9), so r ≈ 0.993 and Eq. 24 gives about 100%, while FIG 13 draws about ±22%.

**Literature.** HZB quotes about 6.5% except at very low field [C-006] and documents a systematic bias in quadrupole resonators, largest at higher modes [C-007].

**Alternatives.** If the DC readings share gain and offset errors, the difference is far better known than Eq. 24 says, which would explain the small bars but remove the basis of Eq. 24 and FIG 18.

**Standard practice.** Correlated terms and measured repeatability (P-3, P-10, P-12).

**Strongest reading.** The instrument-and-RF part of u(Rs) is about 18% in the adjusted setting when r < 0.9.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: FIG 9, 11–13, Eq. 24; C-007
- **Would settle it:** measured repeatability and a reference measurement, with one stated rule for the plotted bars.
- **Summary:** True only for one configuration and a partial budget; presented data exceed it and do not follow Eq. 24.

### E-03: Low-field error bars above 30%

**Claim (verbatim).** "the ill-conditioned region with r > 0.9 corresponds primarily to … approximately 5–10 mT. In this region, the resulting error bars of the extracted Rs are typically greater than 30%." (p. 13)

**Internal evidence.** In FIG 13 the P1 bars at 3–10 mT are about ±13–22%. In FIG 11 the only bars near ±40% are at 806 MHz, and they are equally large at 35 mT, so they come from Qk. r also depends on Rs and temperature, not on field alone.

**Alternatives.** The text may refer to calculated values from Eq. 24 and not the plotted bars; it says "error bars of the extracted Rs".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: FIG 11, FIG 13
- **Would settle it:** the formula used to draw the bars.
- **Summary:** The plotted low-field bars are mostly 13–22%, not above 30% (only the JN1 806 MHz ones are about 42%).

### E-04: Meter resolution does not limit detectability

**Check.** A 6½-digit reading of about 0.7 V and 14 mA resolves changes far below the 14 µW step considered. This speaks to readout resolution only, not to noise or drift (see E-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Summary:** Digit resolution is ample.

### E-05: Cu-based sample gives better power resolution

**Check.** FIG 19 shows Pmin for P1 below that for JN1 over the common range, and the sentence is limited to the assemblies evaluated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: FIG 19
- **Summary:** Matches the computed curves for these two assemblies.

### E-06: Bpk resolution of 1.35 mT

**Claim (verbatim).** "The worst-case Bpk resolution at the 95% confidence level is approximately 1.35 mT" (abstract)

**Internal evidence.** The method is two sentences (pp. 15–16). The power meter, its minimum detectable power, Qk, c2 and the combination rule with the 95% factor are not given, so 1.35 mT cannot be recomputed. The four values scale roughly as √(400 MHz/f) (predicted 0.95, 0.77, 0.67 mT against 0.91, 0.76, 0.64), as Eq. 2 requires for equal Qk and power floor.

**Alternatives.** A meter's specified floor ignores noise and offset at that level.

**Standard practice.** State the floor and Qk (P-2).

**Strongest reading.** A minimum field of order 1 mT is plausible; data exist down to about 3 mT.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 15–16
- **Would settle it:** the meter floor, the Qk values and the formula.
- **Summary:** The inputs of the number are not stated.

### E-07: Rs resolution below 1 nΩ

**Claim (verbatim).** "the Rs resolution is below 1 nΩ at 10 mT and 2 K." (abstract)

**Internal evidence.** Eq. 29: Rs,min = 2c1μ0²Pmin/B² = 2 × 1401 × 1.58e-12 × 1.4e-5 / 1e-4 = 0.62 nΩ, which is what FIG 20 plots. Eqs. 30–31 then take the larger of this and 1.96 u_c(Rs) at Rs = Rs,min. There ΔP = Pmin = 14 µW. The 50 Ω current step implies PDC1 = R(Pmin/(2RΔI))² ≈ 9.8 mW (consistent with the heater fit), so r = 0.9986. With the paper's 0.5% per DC power in Eq. 24, u(ΔP)/ΔP = 0.005 √2 /0.0014 ≈ 5, and 1.96 × 5 × 0.62 ≈ 6 nΩ. By the paper's own definition and the 0.5% it adopts, the resolution is about 6 nΩ; only the detectability floor Rs,min is below 1 nΩ. At 10 mT and 2 K, FIG 20 equals Rs,min, so the uncertainty term was not applied there as written. The 400 MHz panel does rise well above Rs,min at low field and 2.5–4 K (about 60 against 10 nΩ at 5 mT, 4 K), unlike the other three panels; the paper does not say why.

**Defence.** The 0.5% is the paper's conservative bound. The instrument values of Table IV, taken as printed (amperes), give about 0.36% per power reading at 14 mA and still about 4.4 nΩ. If the current offset term 84×10⁻⁶ were meant as a fraction of the 100 mA range (8.4 μA), which is not what is printed, the same calculation gives about 0.66 nΩ and the claim would hold as a calculated value. Correlation between the two DC readings would also lower the figure.

**Literature.** At HZB the resolution is set by bath-temperature fluctuations of 1.4 mK and is 0.35 nΩ at 10 mT on that system [C-006]. Here 0.1 mK is assumed and no stability is measured. Using 1.4 mK with this assembly's dP/dT (about 28 mW/K at 2 K) would give about 1.7 nΩ.

**Alternatives.** Correlated DC errors would shrink u(ΔP), but the paper assumes independence throughout and its 18% curve depends on it.

**Standard practice.** Resolution from measured heater noise at fixed temperature (P-11).

**Strongest reading.** The computed readout step (0.1 mK, 10 µA) corresponds to about 0.6 nΩ; no measured or 95% resolution below 1 nΩ is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 24, 27–31, FIG 9, FIG 19, FIG 20; C-006
- **Would settle it:** a record of PDC1 scatter at 2 K with RF off over a measurement time.
- **Summary:** The paper's 95% definition gives about 4–6 nΩ with its stated DC uncertainties; the plotted value is a calculated readout step.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-07
- Registry changes made in this phase: none
