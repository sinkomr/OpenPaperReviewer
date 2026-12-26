# Phase 3: Group C, Low-energy background

### C-01: 500 Hz single-pair background, bias independent

**Claim (verbatim).** "This low-energy background, on the order of 500 Hz, shows no dependence on the applied Ge bias for VNTL ≲ 70 V" (Sec. IV, p. 5)

**Internal evidence.** The 1-pair peak of Fig. 3(a) (4e7 per pair, FWHM about 0.24 pair, 8 h 20 min) integrates to about 4e2 Hz, and Fig. 3(b) shows 9 pulses in 10 ms; both fit 'order of 500 Hz'. No rate-versus-bias data are shown. In Fig. 3(c), taking the bins of about 0.026 e-h visible in the figure, the laser histogram would hold more events than 2 h of 10 Hz pulses (72,000); the binning or normalisation should be stated.

**Literature.** Not applicable.

**Alternatives.** Leakage current would depend on bias, which is why the unshown bias scan matters.

**Standard practice.** Plot rate against bias. (P-6, P-18)

**Strongest reading.** The single-pair background rate at 50-70 V is a few hundred Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Rate against bias from 20 to 90 V.
- **Summary:** The rate fits the figures; bias independence is stated but not shown.

### C-02: Background from far-infrared photons

**Claim (verbatim).** "is primarily attributed to far-infrared photons producing single-charge excitations in the Ge absorber" (Sec. IV, p. 5; Sec. VI)

**Internal evidence.** No change of shielding, filtering or stage temperature is reported. Sub-gap photons can only ionise impurities, giving one carrier; with most of the drop at the TES a hole from the bulk would still look like about one pair, so the idea is self-consistent.

**Literature.** The paper cites Si work as suggesting a similar origin; those sources concern Si [C-002][C-003].

**Alternatives.** Charge leakage through contacts, luminescence from holder materials [C-011], or carrier release from shallow traps.

**Standard practice.** Vary the infrared load and watch the rate. (P-6, P-8)

**Strongest reading.** Stray infrared is a plausible source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Change the radiative load (extra filter or a heated stage) and measure the rate.
- **Summary:** Plausible hypothesis with no test in this set-up.

### C-03: Extra backgrounds above 70 V

**Claim (verbatim).** "Additional detector-intrinsic background contributions become apparent at NTL voltages ≳ 70 V. These include electric-field-assisted tunnel ionization of Ge impurities [42], as well as charge injection associated with leakage currents" (Sec. IV, p. 5)

**Internal evidence.** No spectra or rates above 70 V are shown, and the two mechanisms are not separated.

**Literature.** [42] was not opened.

**Alternatives.** Either mechanism alone, or heating.

**Standard practice.** Rate against bias and temperature. (P-8)

**Strongest reading.** Excess single-pair events appear at high bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Rate against bias and contact polarity.
- **Summary:** Neither the onset data nor a test separating the mechanisms is shown.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
