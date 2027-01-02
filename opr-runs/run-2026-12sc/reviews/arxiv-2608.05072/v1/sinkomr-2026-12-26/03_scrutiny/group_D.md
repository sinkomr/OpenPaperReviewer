# Group D

### D-01: two detectors have the same sensitivity

**Check.** In Fig. 7 left the two sets of spectra reach similar white levels, about 4e-16 W/√Hz at 66.9 pW (±15%). This covers two detectors only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two plotted detectors agree within reading uncertainty.

### D-02: TLS noise below photon noise

**Claim (verbatim).** "the two-level system (TLS) noise is subdominant to the photon noise" (Sec. 4.2)

**Internal evidence.** Loaded spectra lie above the unloaded ones, and the white level grows with power. But at the highest loads both detectors rise from about 4e-16 W/√Hz to about 1e-15 W/√Hz at 1 Hz, a factor of about 6 in noise power. The paper does not discuss this rise. No TLS, photon and amplifier decomposition is given.

**Literature.** Ref. 27 was not opened; by its title it concerns TLS noise reduction. A related study fits a 1/f plus white model [C-009].

**Alternatives.** The low-frequency excess may be blackbody temperature drift, gain drift, common-mode bath fluctuations or TLS. Nothing shown separates them. The comparison with dark noise also mixes changes in responsivity with changes in noise, because Qi and internal power fall with load.

**Standard practice.** A noise model fit with a stated knee frequency, a dark resonator or common-mode removal (P-4, P-14).

**Strongest reading.** Above roughly 10 Hz the loaded noise is set by a load-dependent white component well above the dark noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 left; C-009
- **Would settle it:** Common-mode-subtracted loaded spectra with fitted knee frequencies at the scan-signal frequencies.
- **Summary:** Holds in the white band, not shown at low frequencies.

### D-03: white NEP matches 75% efficiency

**Claim (verbatim).** "the measured white NEP matches the expected modelled optical efficiency of the array of 75% under loading" (Sec. 4.2)

**Internal evidence.** Fig. 7 right overlays curves for η = 1, 0.75 and 0.1; nothing is fitted and no error bars are shown. The curves follow NEP² = 2Phν/η + 2P²/Δν with Δν ≈ 150 GHz at 850 GHz (this review's reconstruction; reproduces both curves to a few percent). Inverting it for each digitised point gives η from about 0.34 to 1.3. Per resonator the typical values are about 0.5 (Res 1), 0.6 (Res 2), 0.7 (Res 3) and 0.9 (Res 4). Res 3 at 66.9 pW lies below the η = 1 curve. At 66.9 pW the bunching term is about 40% of the η = 0.75 NEP², so the η = 1 and 0.75 curves differ by only 9% there. With Δν from 120 to 200 GHz the range stays about 0.34 to at least 1.0.

**Authors' best reply.** The claim says 'under loading': from about 12 pW up, the points lie within roughly 20% in NEP of the η = 0.75 curve (up to 14% above about 45 pW). That supports agreement in size. It does not determine η, which for those points runs from about 0.5 to 1.3.

**Literature.** A TiN feedhorn study fits η with photon, recombination and constant terms [C-004]. With Tc near 1 K [C-002] and ηpb ≈ 0.57, recombination would add about 7% to NEP, which the plotted model appears to omit; that raises the implied η. A related CCAT study reports unphysical efficiencies above 100% for TiN at 280 GHz by a similar method [C-009].

**Alternatives.** Agreement may reflect an error in the incident-power scale, direct absorption of stray light, or readout noise offsetting a lower efficiency. No blanked-horn or dark-resonator control is shown.

**Standard practice.** Fit of η with uncertainty, calibrated incident power, stray-light test (P-2, P-3, P-4, P-12).

**Strongest reading.** White NEP rises with power roughly as photon noise predicts, at a level corresponding to η of order 0.3 to 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 right; C-004; C-009
- **Would settle it:** A fit of η per resonator with the power-calibration uncertainty, over many resonators, with a blanked-horn control.
- **Summary:** Points imply η from 0.34 to above 1; 75% is an overlay, not a measurement.

### D-04: deployment-band efficiency above 90%

**Claim (verbatim).** "the expected optical efficiency of the deployment band is projected to be >90%" (Sec. 4.2)

**Internal evidence.** No passbands, calculation or simulation are given; only that the filtering differs.

**Literature.** Ref. 11 reports a preliminary absorber simulation with 93% detector efficiency between 800 and 900 GHz [C-002]; that is not a measured system efficiency, and the paper does not cite it here.

**Alternatives.** The 75% measured-setup value may be limited by the detector or horn, not the filters; then the projection fails.

**Standard practice.** The two passbands and the integrated absorption for each (P-6).

**Severity reason.** The text words this as a projection (Sec. 4.2), and neither the abstract nor the Conclusions uses the figure, so their statements do not change if it is removed or left unbacked.

**Strongest reading.** A design simulation suggests high absorption in part of the band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2; C-002
- **Would settle it:** Measured passbands (FTS) and a simulated or measured efficiency for both filter sets.
- **Summary:** No calculation or measurement supports the projection.

### D-05: detectors and feedhorns work as expected

**Claim (verbatim).** "This result confirms both the detectors and feedhorns work as expected" (Sec. 4.2)

**Internal evidence.** Only the combined response is measured, on four resonators. Nothing separates horn from detector or compares with a horn-blanked case. The setup description does not mention feedhorns.

**Literature.** A TiN study blocked the horn apertures to exclude stray coupling [C-004].

**Alternatives.** Direct absorption bypassing the horns would also give an optical response.

**Standard practice.** Beam or polarization measurements, or a blanked-horn test (P-4, P-5).

**Strongest reading.** The illuminated detectors respond optically with noise of the expected order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Sec. 4.2, Fig. 7; C-004
- **Would settle it:** Blanked-horn measurement and a beam or FTS test.
- **Summary:** Optical response is shown; horn performance is not isolated.

### D-06: array confirmed photon-noise limited at expected efficiency

**Claim (verbatim).** "this work confirms the expected optical efficiency and photon noise-limited performance of the array" (Conclusions)

**Internal evidence.** Rests on four resonators (NEP) from sampled regions, with no efficiency fit (D-03) and a low-frequency excess (D-02). Res 4 stops at 47.5 pW and only one Qi point lies in the expected-loading band. The text also warns that shallow resonances raise amplifier-noise susceptibility under load. The paper itself calls results preliminary.

**Literature.** The companion paper estimates about 60% of resonators collided under expected loading before trimming, against 11.1% dark [C-001]; array-level performance depends on this.

**Alternatives.** Amplifier noise or power-scale error could contribute to the measured white level.

**Standard practice.** Array statistics: fraction of resonators photon-noise dominated at operating load (P-11, P-14).

**Strongest reading.** A few sampled resonators show load-dependent white noise of the order of the photon-noise prediction below about 67 pW.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02, D-03
- **Basis:** paper: Figs. 7, 8, Sec. 5; C-001
- **Would settle it:** NEP and efficiency statistics over a large sample at 70–110 pW, after trimming.
- **Summary:** Shown for a few resonators in the white band, not for the array.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
