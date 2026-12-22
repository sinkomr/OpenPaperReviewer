# Group D: Thermodynamic results

### D-01: divergence in dS/dT

**Claim (verbatim).** "For LN-frozen samples, the entropy derivative exhibited a sharp divergence near 0 °C…" (pp. 7-8)

**Internal evidence.** Fig. 8b reproduces as the slopes of straight lines through five points: differences of the printed Isym areas over 5 K give +0.60, +0.60, -1.23, -0.03 (x1e6 per K). The result is a finite step at the data point at 0 C, and similar steps occur at ±5 C. The "|dS/dT| peak" at about 0.1 C is a small overshoot at the joint of two segments, and the "phase window" has no stated definition.

**Alternatives.** Any five-point series with a maximum at 0 C would give the same picture.

**Standard practice.** A divergence or onset needs sampling much finer than the feature (P-6).

**Strongest reading.** The slope of Isym between the 0 and 5 C points is the largest in magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 8a, 8b
- **Would settle it:** temperature steps of 0.1-0.5 K through the transition.
- **Summary:** The curve is a finite step from five-point linear interpolation, not a divergence.

### D-02: CaCl2 entropy fluctuations

**Check.** Fig. 8d is again the four slopes (+0.09, +0.58, -0.47, -0.14, x1e6). "Fluctuations" are differences between adjacent slopes of single measurements, with no uncertainty; no broadened transition is resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 8c, 8d
- **Would settle it:** repeated, finely stepped series with calorimetry on the same solution.
- **Summary:** Slope changes between five unrepeated points do not show impurity broadening.

### D-03: enthalpy curves of Fig. 9

**Claim (verbatim).** "Figure 9 displays ∆𝐻(𝑇) based on the corresponding 𝑑𝑆/𝑑𝑇…" (p. 8)

**Internal evidence.** Eq. (9) is ΔH = integral of T' dS. With T in kelvin (about 263-283), this is nearly proportional to Isym(T) - Isym(-10 C): it would peak at 0 C and return near zero. With T in Celsius it would fall monotonically. Fig. 9 instead has a minimum near -6.7 C and a maximum near 3.3 C (LN). Its five values are reproduced, within reading error (0.01e5), by H = 0.012 × integral (Isym - c) dT, with c ≈ 3.12e6 (LN) and 2.29e6 (CaCl2): an integral of the intensity minus a sample-specific constant, not of T dS. This fit is the reviewer's inference; the caption's "cumulative Raman intensity" agrees with it.

**Alternatives.** An unstated baseline or normalization; none is described.

**Standard practice.** The formula used, its constants, units and code (P-1, P-6).

**Strongest reading.** Fig. 9 is a cumulative integral of band area with an arbitrary offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (9), Figs. 5, 6, 9
- **Would settle it:** the Python script used for Fig. 9.
- **Summary:** Fig. 9 does not follow from Eq. (9); it tracks an integral of intensity minus a constant.

### D-04: latent heat of pure ice exceeds that of CaCl2 ice

**Claim (verbatim).** "…latent heat of pure ice (LN) is higher than one of CaCl2-doped ice." (p. 8)

**Internal evidence.** No latent heat is defined or extracted from Fig. 9: no value, window integral or baseline is given. The axis reads "kJ/mol" x1e5, so the LN curve reaches 2.0e5 kJ/mol, about 3e4 times the latent heat of ice, 6.01 kJ/mol [C-009]. No calibration from counts to energy exists. The difference between the curves follows from the arbitrary intensity scale of two separately measured samples and from the offset constant (claim D-03). The CaCl2 sample is not shown to be ice or to melt (claim A-02).

**Literature.** [12] is cited for latent heat in solutions; it could not be read [C-007]. A lower latent heat for a salt solution than for pure ice may well be true; these data do not show it.

**Alternatives.** Different focus, sample surface or scattering volume scale each curve independently.

**Standard practice.** Calorimetry, or an intensity proxy calibrated against it, with repeats (P-2, P-14).

**Strongest reading.** The arbitrary-unit curve of the LN series has a larger swing than that of the CaCl2 series.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03, A-02
- **Basis:** paper: Fig. 9, p. 8; C-009
- **Would settle it:** DSC of both samples.
- **Summary:** No latent heat is measured; the uncalibrated curves are about 3e4 times the latent heat of ice in their stated units.

### D-05: CaCl2 modifies the latent-heat signature

**Claim (verbatim).** "…CaCl₂ induces systematic shifts and measurable modifications in the apparent latent-heat signature." (Abstract)

**Internal evidence.** No peak shift is reported. The "latent-heat signature" is Figs. 8 and 9, which are slopes and an integral of five band areas per sample (claims D-01, D-03). One series per composition cannot show a systematic effect. The CaCl2 sample's phase sequence is not that of a melting ice (claim A-02).

**Literature.** Salt changes the O-H band and the melting temperature [C-002]; this does not quantify latent heat.

**Alternatives.** Sample-to-sample differences in optics and surface; contamination (sharp non-water features in Fig. 6).

**Standard practice.** Several concentrations, repeats, calorimetry (P-10).

**Strongest reading.** The two single series give different area-versus-temperature curves.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-02, D-03
- **Basis:** paper: Figs. 6-9
- **Would settle it:** a concentration series with DSC and repeated Raman runs.
- **Summary:** No shifts are reported and the latent-heat signature is not a calibrated or repeated quantity.

### D-06: entropy drops at the transition

**Claim (verbatim).** "…both systems exhibited sharp entropy drops at the transition…" (p. 9)

**Internal evidence.** The "drops" are the falls of Isym above 0 C read as entropy through Eq. (8). Melting increases entropy, as the paper itself says (p. 4): by 6.01 kJ/mol / 273.15 K = 22 J/(mol K) for ice [C-009].

**Alternatives.** The band area fell; the entropy did not.

**Strongest reading.** Isym falls between 0 and 5 C in both series.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 4, p. 9; C-009
- **Would settle it:** calorimetry.
- **Summary:** Entropy rises on melting; the reported drop is a fall in band area.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
