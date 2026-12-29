# Phase 3: Group G

### G-01: Enhanced gap

**Claim (verbatim).** "enhanced superconducting gap in YBCO|BNT|YBCO (Δ = 1.3 meV) compared with pristine YBCO (Δ = 1.05 meV)" (Abstract; Sec. 2.10, p. 32, Fig. 7)

**Internal evidence.** Tunnelling conductance is convolved with −∂f/∂E, width ≈3.5 kBT: 9 meV at 30 K, 27 meV at 90 K. This holds for a normal-metal counter-electrode, as with the tungsten tip of the methods and the form of Eq. 15; the text also calls the spectra SIS-like (p. 31), and in true SIS tunnelling sharp edges can survive. Fig. 7 shows peaks under 1 mV wide at 90 K, sharper than at 30 K, although the paper's own Eq. 15 contains this broadening. The methods give ≈4 K and a 2.5 THz bias modulation. Table 2 gives Δ = 1.77 meV at 30 K; Δ(0) is 1.3 meV here. Δ0 = 1.3 meV with Tc = 90 K gives 2Δ0/kBTc = 0.34.

**Literature.** Tabulated YBa2Cu3O7 tunnelling gaps are mostly 18-30 meV [C-005].

**Alternatives.** A proximity or surface-layer minigap would still be thermally smeared.

**Standard practice.** Raw spectra, temperature-consistent fits with Γ and Δ (P-13, P-17).

**Strongest reading.** Not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 7, p. 46, Table 2; C-005
- **Would settle it:** Unoffset raw dI/dV spectra with tip-sample conditions and temperature calibration.
- **Summary:** Sub-meV gap structure cannot survive thermal broadening at 30-90 K, and the values disagree with the paper's other gaps and with YBCO gaps.

### G-02: Agreement with BCS

**Claim (verbatim).** "The temperature dependence of the superconducting gap (Δ) at a constant 1.5 THz … aligns perfectly with the predictions of BCS theory" (Sec. 2.10, p. 32)

**Internal evidence.** BCS gives Δ(Tc) = 0, yet the text reports Δ = 0.45 and 0.52 meV at 90 K with Tc ≈ 90 K. "Referenced in Equation 15" is the conductance integral, not a gap law.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Δ(T) table and curve (P-8).

**Strongest reading.** No comparison with BCS is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** G-01
- **Basis:** paper: pp. 32-33, Fig. 7
- **Would settle it:** Fitted Δ(T) with uncertainties against the BCS curve.
- **Summary:** No Δ(T) values from the spectra are given, and a gap of 0.45-0.52 meV is reported at the critical temperature.

### G-03: Charge accumulation mechanism

**Claim (verbatim).** "polarization of BNT likely induces a charge accumulation layer at the YBCO/BNT interface, enhancing the density of states and thus increasing the pairing potential" (Sec. 2.10, p. 33)

**Internal evidence.** No charge, density of states or polarization-switching measurement.

**Literature.** None.

**Alternatives.** Differences in surface oxygen content between the two samples.

**Standard practice.** Poling-direction dependence (P-5).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-01
- **Basis:** paper: p. 33
- **Would settle it:** Gap against poling direction on the same device.
- **Summary:** The mechanism, hedged as "likely" by the paper, has no measurement or estimate behind it.

### G-04: THz suppression of the gap

**Claim (verbatim).** "At 30 K, a noticeable reduction in the superconducting gap is evident under THz exposure" (Sec. 2.10, p. 33, SI p. 55)

**Internal evidence.** Text: coherence peaks remain sharp at 30 K. Caption: suppression of coherence peaks and partial filling. SI spectra have no peaks and no gap edge in any curve, and are zero at zero bias in all four. Fig. 7 shows hard 1 mV gaps with sharp peaks. Reversibility is "not shown".

**Literature.** None.

**Alternatives.** Heating; tip change.

**Standard practice.** Repeated on/off cycles and raw spectra (P-5, P-6).

**Defence considered.** The THz-on curves are narrower around zero bias, which could be read as a smaller gap; without a gap edge, peaks or a fit, no gap value or change can be extracted.

**Strongest reading.** The plotted curves change shape when THz is on.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI p. 55, Fig. 7
- **Would settle it:** Raw spectra over repeated on/off cycles with power dependence.
- **Summary:** The SI spectra narrow under THz but show no gap edge or coherence peaks, unlike the text and Fig. 7, so no gap change is established.

## Group G summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
