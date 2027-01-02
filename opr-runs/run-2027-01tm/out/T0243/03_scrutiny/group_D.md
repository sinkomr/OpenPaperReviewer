# Group D: Torque ratios

### D-01: SHE anti-damping ratio 0.065

**Claim (verbatim).** "yielding a value of 0.065 ± 0.005 for the Mn3Ge single crystal." (Sec. III, p. 4, Fig. 4)

**Internal evidence.** Fitted amplitudes: Fig. 3c sin-term 1.375 uV, Fig. 3d reference 21.27 uV; 1.375/21.27 = 0.0646, which is the quoted 0.065. Eqs. (2),(3) give tau_in/tau_out = (V_S/V_A) sqrt(1+Meff/Hr). The factor is not in the number. With Kittel f = g' sqrt(Hr(Hr+Meff)), sqrt(1+Meff/Hr) = f/(g' Hr) = 11 GHz/(2.94 GHz/kOe x 1.25 kOe) = 3.0 (2.9 to 3.3 for g = 2.0 to 2.1 and Hr = 1.20 to 1.30 kOe). The corrected value is about 0.19.

**Literature.** [37] gives the same factor [C-003], and [30], cited for Eqs. (2),(3), includes it [C-001].

**Alternatives.** A different definition of xi: none is given; the paper defines xi as a torque ratio.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3), Figs. 2, 3; C-003
- **Would settle it:** Recompute all V_S-derived ratios with the factor and report Meff and Hr.
- **Summary:** The value is the raw V_S/V_A amplitude ratio; Eqs. (2),(3) require a further factor of about 3.

### D-02: SSW field-like ratio -0.077

**Claim (verbatim).** "ξ_z^FL[SSW] and ξ_z^AD[SSW] are determined to be −0.077 ± 0.004" (Sec. III, p. 4)

**Internal evidence.** -2.549/32.92 = -0.0774. With the factor of D-01 it is about -0.23 (-0.22 to -0.25). The label SSW is judged separately (E-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3), Fig. 3a,b; C-003
- **Would settle it:** As D-01.
- **Summary:** -0.077 is the raw V_S/V_A ratio; the paper's equations give about -0.23.

### D-03: SSW anti-damping ratio and uncertainty

**Claim (verbatim).** "are determined to be −0.077 ± 0.004 and −0.01 ± 0.05 from the fits of Figs. 3(a) and 3(b), respectively" (Sec. III, p. 4)

**Check.** Refit: -0.345/32.92 = -0.0105 +/- 0.0050. Fig. 4 shows a bar of about 0.005, and the quoted +/- 0.008 on xi_z^AD[MSHE] = sqrt(0.006^2+0.005^2) needs 0.005.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4
- **Would settle it:** Correct the text.
- **Summary:** The central value is reproduced; the uncertainty should read 0.005.

### D-04: MSHE anti-damping assumed 2%

**Claim (verbatim).** "we approximate τ_y^FL[SHE] ≈ τ_y^FL[SHE] + τ_z^AD[MSHE] as τ_z^AD[MSHE] is only about 2% of τ_y^FL[SHE] [28]." (Sec. III, p. 4)

**Check.** The derived xi_z^AD[MSHE] = -0.063 is 6.3% of the reference. Using it, the measured in-plane reference is (1 - 0.063) = 0.937 x Oersted and the in-plane ratios shrink by about 0.94 (SSW field-like -0.077 becomes -0.073). The 2% figure was not found in the main text of [28], which is a Mn3Sn study [C-002].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** Solve the normalisation self-consistently.
- **Summary:** The paper then finds this term to be 6.3% of the reference.

### D-05: Out-of-plane field-like sum -0.091

**Claim (verbatim).** "we extract ξ_z^FL[MSHE] + ξ_z^FL[SSW] = −0.091 ± 0.004" (Sec. III, p. 4)

**Check.** -1.944/21.27 = -0.0914; times 3.0 is -0.27.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3), Fig. 3c,d; C-003
- **Would settle it:** As D-01.
- **Summary:** Raw ratio without the sqrt(1+Meff/Hr) factor; about -0.27 with it.

### D-06: Out-of-plane anti-damping sum -0.073

**Check.** -1.567/21.27 = -0.0737 +/- 0.0056, and the fit report in the PDF text layer gives -1.5637/21.281 = -0.0735. The fit there includes an offset C = 0.41 +/- 0.08 uV not in Eq. (9); it does not change this coefficient.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Reproduced from the plotted points; both torques come from V_A, so no factor applies.

### D-07: MSHE field-like ratio -0.014

**Claim (verbatim).** "one obtains ξ_z^FL[MSHE] = −0.014 ± 0.006" (Sec. III, p. 4)

**Internal evidence.** -0.014 is a difference of bare V_S/V_A amplitude ratios; Eqs. (2),(3) require the factor of about 3 (D-01), giving about -0.042 [C-003]. Separately, the four V_S coefficients give two estimates. From the constant terms: -0.0914 - (-0.0774) = -0.014 +/- 0.005 (the paper). From the sin(phi) terms: 0.657/32.92 - 0.0646 = 0.020 - 0.065 = -0.045 +/- 0.007. They differ by 0.031 +/- 0.009 (3.4 sigma); with the in-plane renormalisation of D-04, by 0.027. The paper uses only three of the four numbers. With the factor the two are about -0.04 and -0.14.

**Alternatives.** The mismatch can arise from unequal SHE in the two devices (D-09), a Nernst or spin-pumping voltage in the in-plane device (E-06), or a model term missing from Fig. 3a: an added cos phi or cos 3phi term takes -0.90 +/- 0.18 uV (5 sigma). The sin(phi) coefficient then moves from 0.66 to -0.24 uV (cos phi) or 1.55 uV (cos 3phi); with cos 3phi the two estimates agree (-0.017 against -0.014), so the mismatch holds for Eqs. (6),(8) as written.

**Strongest reading.** The MSHE field-like ratio is not determined by these data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (2),(3), (6), (8), Fig. 3; C-003
- **Would settle it:** Apply the factor, and use a model that fits all four V_S coefficients, with measured SHE anisotropy.
- **Summary:** The value omits the factor of about 3 required by Eqs. (2),(3); as modelled, the in-plane sin(phi) coefficient also gives a different value.

### D-08: MSHE anti-damping ratio -0.063

**Claim (verbatim).** "ξ_z^AD[MSHE] = −0.063 ± 0.008, by assuming the same contribution of SSW for both in-plane and out-of-plane devices" (Sec. III, p. 4)

**Check.** -0.073 - (-0.010) = -0.063. No sqrt factor applies. It is the difference of the constant V_A terms, and is conditional on D-09. It is also the one channel with a large difference between devices (7 times).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** Octupole reversal in one device.
- **Summary:** Arithmetic reproduces; the value holds only if SSW is the same in both devices.

### D-09: SSW equal in both devices

**Claim (verbatim).** "by assuming the same contribution of SSW for both in-plane and out-of-plane devices due to interface similarity from the same fabrication process" (Sec. III, p. 4)

**Internal evidence.** STEM and EDX are for the in-plane device only (Fig. 5). Thickness is given only generically (about 250 nm, Sec. II), not per device. Ratios to the Oersted torque scale inversely with current-carrying thickness.

**Literature.** In Hazra et al., the z torque ratios in Mn3Sn/Py drop to a small value when the current is turned 90 deg in the same films [C-001]. The calculated Mn3Ge spin Hall tensor differs strongly between the elements relevant to the two devices: sigma^y_zx = -18 and sigma^z_yx = -115 (hbar/e)(ohm cm)^-1 [C-004].

**Alternatives.** The MSHE values of D-07 and D-08 need only equal SSW. The cross-device reading of SHE compensation (E-05) also needs equal SHE: with SHE smaller by 6.4 in the in-plane device, the in-plane sin(phi) term would give xi_z^FL[MSHE] = +0.010, opposite in sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-001; C-004
- **Would settle it:** Measure SHE and interfacial torques on both crystal faces with a non-magnetic-order reference (for example above the Neel temperature), or reverse the octupole in one device.
- **Summary:** No out-of-plane interface data; the faces differ, and published z torques change with current direction.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-07, D-08, D-09
- Registry changes made in this phase: none
