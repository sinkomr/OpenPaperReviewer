# Group B: Measurement method

### B-01: sub-ps timescale

**Claim (verbatim).** "one can extract relaxation of the system upon optical excitation with sub-picosecond timescale." (p. 4)

**Internal evidence.** ΔI data begin at td = 0.4 ps and end at 1.4 ps in Fig. 2g; no negative delays and no pulse cross-correlation are shown. The pulse width is 240 fs, so the intensity cross-correlation FWHM is about 1.41 × 240 = 340 fs for Gaussian pulses. A fit to Fig. 2h gives τ of 0.17 to 0.22 ps (C-05), shorter than the pulse FWHM.

**Literature.** Iwaya et al. [C-009] measure the cross-correlation and assign their zero-delay feature to it. Ref. 33 [C-006] uses the same lock-in scheme in a different material and mode.

**Alternatives.** Pulse overlap or pedestal could set part of the fast decay.

**Standard practice.** Delay-time modulation is used, which suppresses thermal expansion (P-9, met). The instrument response should be measured (P-10, not met).

**Strongest reading.** A delay-dependent signal that falls to near zero within about 1 ps is resolved; the time resolution itself is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Methods 3; C-009
- **Would settle it:** A cross-correlation at the junction and ΔI(td) through td = 0 to negative delays.
- **Summary:** Sub-ps window shown, resolution not measured.

### B-02: second pulse gives smaller current

**Claim (verbatim).** "as the 2nd pump arrives while the system is still partially excited, generating smaller amount of i2." (Fig. 2b caption)

**Internal evidence.** Fig. 2b,c draw i2 smaller than i1 at short delay, which makes ΔI = I(td) - I(∞) negative. Every measured ΔI (Figs. 2 to 4, Supp. Figs. 4, 6, 9) is positive, at negative and positive bias (Fig. 4d: ΔI/I > 0 at +40 mV as well). No sign convention or lock-in phase is stated.

**Literature.** Ref. 33 [C-006] writes the term as an integral of i1 i2 without fixing its sign.

**Alternatives.** A sign flip in the lock-in; a magnitude convention at negative bias; a supralinear (not saturating) response, which the fluence exponent above 1 (B-03) would allow.

**Standard practice.** State the sign convention and show ΔI against I(∞) (P-11).

**Strongest reading.** ΔI is a delay-dependent nonlinear current; whether the second pulse adds or removes current is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c,e-g; Supp. Fig. 4
- **Would settle it:** The sign of the lock-in output relative to the DC photocurrent at both bias polarities.
- **Summary:** Schematic sign is opposite to the data, and no convention is given.

### B-03: quadratic fluence

**Claim (verbatim).** "with quadratic fits with respect to the fluence, implying ΔI ~ FL2 from both the terrace and edge." (Supp. Fig. 4 caption)

**Internal evidence.** Read from Supp. Fig. 4c,d: terrace 0.085 to 0.69 pA and edge 0.11 to 1.13 pA for a fivefold fluence increase, ratios of 8 and 11 against 25 for FL². Log-log slopes over five points: 1.26 (terrace), 1.43 (edge). A quadratic with a positive offset (a FL² + c, c ≈ 0.06 pA terrace, 0.04 pA edge) follows the points to within about 0.04 pA, and a constant floor of about 0.06 pA would make the terrace FL². Forced through zero, FL² is three times low at 0.05 mJ/cm2. The edge/terrace ratio goes 1.29, 1.24, 1.36, 1.64, 1.64 across the series.

**Literature.** Supp. refs 7, 8 are cited for linear single-beam photocurrent and were not opened.

**Alternatives.** A linear plus quadratic mixture; saturation; a noise or rectification offset.

**Standard practice.** Fit with stated function and exponent, with error bars (P-2, P-5).

**Strongest reading.** ΔI grows faster than linearly. FL² holds only with an additive floor that the paper neither reports nor explains; without one the exponent is near 1.3 to 1.4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 4b-d
- **Would settle it:** A fit with stated offset and free exponent, a measured zero-fluence floor, and lower fluences.
- **Summary:** FL^2 rests on an unexplained constant offset; the raw points scale as about FL^1.3-1.4.

### B-04: polarization type

**Check.** Supp. Fig. 6c,d: absolute level differs by about 4 between P and S while normalized profiles overlap within their scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 6
- **Summary:** Ratio is the same within noise on one edge.

### B-05: no circular dichroism

**Claim (verbatim).** "There is no circular dichroism in ΔI." (Methods 5)

**Internal evidence.** Supp. Fig. 6c: RCP lies above LCP over most of the line by about 10% (terrace about 0.45 against 0.41 pA). No repeat or uncertainty is given; the normalized curves overlap.

**Literature.** Not needed.

**Alternatives.** Power or alignment difference between the two settings; a real small dichroism.

**Standard practice.** Repeated, interleaved RCP/LCP scans with uncertainty (P-2, P-8).

**Strongest reading.** No dichroism in the edge/terrace ratio is resolved; a difference of order 10% in level is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 6c
- **Would settle it:** Interleaved repeats with a power check.
- **Summary:** A 10% level difference is visible and unquantified.

### B-06: in-plane polarization direction

**Check.** Supp. Fig. 7d peaks are 1.45 and 1.48 for the two in-plane directions, at td = 0.4 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 7
- **Summary:** Profiles nearly identical at the delay shown.

### B-07: atomic resolution under light

**Check.** Supp. Fig. 1b shows the atomic lattice under 0.15 mJ/cm2. This concerns topography, not ΔI maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 1b
- **Summary:** Lattice visible under illumination.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
