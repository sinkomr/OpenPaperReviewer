# Group C: χ, temperature dependence, comparison

### C-01: magnitude of χ

**Claim (verbatim).** "providing a reasonable agreement with experimental data σ_exp ∼ 5 × 10−3 AV−2" (p. 9)

**Internal evidence.** The paper defines χ = σ³a2 = σ³E^2ω/J² (p. 6). Fig. 2(d), 50 K, x': a2 = 0.045/(9.4×10⁷)² = 5.1×10⁻¹⁸ V·m³/A². χ = 3.7×10⁻³ A/V² (Fig. 2e) then needs σ = 9×10⁴ S/m, ρ = 11 µΩ·m. At 200 K and 250 K the same arithmetic needs ρ = 18 and 24 µΩ·m.

**Literature.** CoSi crystals have ρ of 1 to 2 µΩ·m at 300 K and less on cooling [C-001]. Using ρ = 2 µΩ·m, an upper bound there, gives χ = 0.64 A/V² at 50 K, about 170 times the plotted value; lower ρ widens the gap.

Fig. 2(e) does not say which component it plots (C-02). If it were the half-difference (x' − y')/2, the needed ρ would fall to about 4.5 µΩ·m at 50 K, and χ at 2 µΩ·m would still be about 11 times the plotted value; a half-sum gives nearly the same numbers as a single component.

**Alternatives.** FIB damage could raise ρ, but a tenfold rise on a ~30 µm device is not reported; no device resistivity is given. A different definition of J, a factor in the axis units, or rms versus peak (a factor of about 2) could account for part.

**Standard practice.** Device ρ(T), cross-section and a worked conversion (P-2, P-9).

**Strongest reading.** The internal ratios of χ may be right; the absolute scale does not follow from the plotted data and the stated formula for any published CoSi resistivity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2(d,e); C-001
- **Would settle it:** device ρ(T), width, thickness, and the conversion of one curve.
- **Summary:** Fig. 2(d), the stated formula and literature resistivity give χ at least ten times, for single components about 170 times, above Fig. 2(e).

### C-02: sign reversal

**Claim (verbatim).** "the NLHE signal exhibits a temperature-dependent sign reversal" (abstract)

**Internal evidence.** Fig. 2(e): χ crosses zero near 138 K (Samp1) and 130 K (Samp2), with positive and negative lobes far larger than the error bars. But Fig. 2(d), the only voltage data across the range, shows every curve positive, with E^2ω rising monotonically from 50 to 250 K in both directions. With σ > 0, χ = σ³a2 has the sign of a2. The figures agree only if Fig. 2(d) shows magnitudes or sign-adjusted data, which is not said.

Fig. 2(e) also does not say which component or combination of χ_y'x'x' and χ_x'y'y' it plots. In Fig. 2(d) the x' curve minus the y' curve is about +0.006 and +0.025 V/m at 50 and 100 K, about zero at 150 K, and −0.06 and −0.04 V/m at 200 and 250 K (J = 0.094 mA/µm²). A plot of that difference would therefore reverse in sign although neither measured voltage does. This is not shown to be what was plotted: at 150 K the difference is near zero while Fig. 2(e) is already clearly negative, and the sample in Fig. 2(d) is not named.

**Literature.** Not needed.

**Alternatives.** A change of the drive-direction anisotropy shown as a sign change; a lock-in phase or lead convention change; a thermoelectric contribution that changes sign (B-05).

**Standard practice.** Signed raw curves on both sides of the reversal (P-5).

**Strongest reading.** A fitted coefficient that changes sign near 130-140 K is reported for two devices. That it is a sign change of the NLHE depends on B-05, and the displayed raw data do not show it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d,e)
- **Would settle it:** signed in-phase and quadrature E^2ω(J) below and above 140 K.
- **Summary:** The derived χ changes sign in two devices, but the raw curves shown are all positive and the origin is not established.

### C-03: multiple disorder profiles

**Check.** Two devices are shown. No residual resistance ratio, resistivity or mobility is given for either, so different disorder is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), p. 8
- **Would settle it:** ρ(T) and RRR of each device.
- **Summary:** Two devices with uncharacterised disorder.

### C-04: among the strongest responses

**Claim (verbatim).** "Our measurements place CoSi among the strongest nonlinear Hall responses, in both bulk crystals (squares) and van der Waals devices (circles), achieved with modest current density." (p. 6)

**Internal evidence.** Fig. 2(f) places CoSi at 6×10⁻³ A/V². That value is not reliable (C-01). The panel also puts atomically thin devices on an A/V² axis, which needs a thickness convention that is not given; the next paragraph uses a 2D quantity, χ^2D, with other units.

**Literature.** Ref. 36 quotes 8.76 µm·S/V for a moiré device [C-009], a sheet-type unit that cannot be placed on the same axis without a thickness.

**Alternatives.** Not applicable.

**Standard practice.** State the conversion for every literature point (P-8).

**Strongest reading.** None of the ranking is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 2(f); C-009
- **Would settle it:** a table of source values, units, thicknesses and conversions.
- **Summary:** The ranking rests on an inconsistent χ and undocumented unit conversions.

### C-05: eight orders in moiré systems

**Check.** Ref. 36 reports a value four orders above WTe2 [C-009]; ref. 45's text could not be opened [C-010], so the combined figure cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-009
- **Would settle it:** the two values in common units.
- **Summary:** Only one of the two works could be read.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
