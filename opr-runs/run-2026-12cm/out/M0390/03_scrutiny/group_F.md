# Group F: Time-resolved RIXS

### F-01: reference frames suppress artifacts

**Check.** No comparison of difference spectra with and without alternating reference frames is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** the difference noise with and without referencing for equal counts.
- **Summary:** The benefit is expected but not demonstrated.

### F-02: reference and −2 ps spectra both at equilibrium

**Claim (verbatim).** "The reference spectrum is consistent with the spectrum measured before time zero (−2.0 ps), confirming that both represent the equilibrium state." (p. 13)

**Internal evidence.** Fig. 14(b) left: the two nearly overlap, but the difference has a bipolar shape of about ±0.3 on a peak of 4.3 (7%). Half-maximum midpoints read from the image differ by about 10 meV (signal above reference). No error bars.

**Literature.** None needed.

**Alternatives.** An energy shift between alternate bursts (incident energy drift or pump-correlated detector or mechanical effect), or accumulated pump heating: 0.3 mJ/cm² × 33 kHz ≈ 10 W/cm² average.

**Standard practice.** Counting errors on the difference (P-3, P-7).

**Strongest reading.** Agreement to within about 7% of the peak; equilibrium is consistent with the data, not confirmed to better than that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 14(b)
- **Would settle it:** error bars on the difference and several negative delays.
- **Summary:** A structured residual of about 7% remains before time zero.

### F-03: magnon shoulder

**Check.** Fig. 14(b) shows weight between 0.2 and 0.5 eV. Ref 74 studies La1.875Ba0.125CuO4 at the Cu L3 edge and reports damped spin excitations [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14(b); C-005
- **Summary:** The shoulder lies where paramagnons are reported in this compound.

### F-04: resolution of about 0.1 eV in the LBCO run

**Check.** No elastic reference for this run is shown. The reviewer reads the quasielastic FWHM from the image of Fig. 14(b) as 0.146 and 0.167 eV (reference spectra at −2 and +2 ps); La2CuO4 in Fig. 13(b) reads ≈0.14 eV. These include phonons and any elastic-energy drift, so they bound the instrument width from above only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 13(b), 14(b)
- **Would settle it:** an elastic-line measurement under the run's settings.
- **Summary:** The peaks shown are wider than 0.1 eV and no resolution measurement is given.

### F-05: quasielastic line suppressed after time zero

**Claim (verbatim).** "The quasielastic line is suppressed after time zero" (Fig. 14 caption)

**Internal evidence.** At +2 ps the signal peak is ≈3.0 against ≈4.1 for the interleaved reference, a 27% drop; the pre-time-zero residual is about 7% (F-02). Widths are nearly unchanged (0.167 and 0.170 eV), and the loss tail is unchanged. 10 s per delay; no error bars.

**Literature.** Ref 28 saw suppression of the same feature [C-002].

**Alternatives.** Energy shift between pumped and unpumped frames would give a bipolar difference, not a one-signed dip. Sample heating or motion common to both is cancelled by interleaving; a pump-on-only drift of the illuminated spot is not excluded.

**Standard practice.** Error bars and a delay or fluence dependence would be normal (P-3, P-7); the one-signed 4-fold excess over the residual is enough for the sign.

**Strongest reading.** As written, at one delay.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 14(b); C-002
- **Summary:** A one-signed 27% drop, about four times the pre-time-zero residual.

### F-06: consistent with charge-order melting of ref 28

**Claim (verbatim).** "consistent with the photoinduced melting of charge-order correlations reported in Ref. 28." (Fig. 14 caption)

**Internal evidence.** One momentum, q = (0.23, 0, 1.72), near the ordering wavevector; the Ba content and any momentum scan are not given.

**Literature.** Ref 28 (x ≈ 1/8, 1.55 eV pump, 12 K) found the energy-integrated charge-order peak suppressed by 75% at 0.1 mJ/cm² [C-002]. Here the pump is 1030 nm at 0.3 mJ/cm², 25 K, and the drop is 27%: three times the fluence, about a third of the fractional effect.

**Alternatives.** A non-order elastic background (surface scattering, phonons within 0.15 eV) dilutes the fraction; pump–probe overlap or penetration mismatch lowers it; the quantities differ (peak height in energy at one q against an integrated momentum peak). None is addressed.

**Standard practice.** A momentum scan to separate the order peak from background (P-5).

**Strongest reading.** Same sign as ref 28; the size is not reconciled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 14(b); C-002
- **Would settle it:** the momentum profile at ±2 ps, the doping, and the pump spot and overlap.
- **Summary:** The sign agrees with ref 28; the much smaller size is not discussed.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
