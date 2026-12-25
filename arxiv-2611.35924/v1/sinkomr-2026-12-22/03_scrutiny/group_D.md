# Scrutiny, group D: Magnetism

### D-01: Saturation magnetization near Eu2+

**Claim (verbatim).** "The saturation magnetization was 7.9 B/Eu, which is close to the theoretical magnetic moment of Eu2+ (7.0 B/Eu)." (p. 8; Fig. 4(c))

**Internal evidence.** 7.9/7.0 = 1.13. Fig. S7 shows stylus thickness below RHEED and XRD values by up to 36 % and 23 %, which covers the excess. No STO-subtraction procedure or uncertainty is given.

**Literature.** g J = 7 µB for Eu2+ (textbook).

**Alternatives.** Residual substrate or holder background is another possible source.

**Standard practice.** Thickness from XRR or fringes for the measured film (P-5).

**Strongest reading.** The moment is consistent with Eu2+ within a thickness uncertainty of order 15-30 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c), Fig. S7
- **Would settle it:** XRR thickness of the magnetization film.
- **Summary:** 13 % above the free-ion maximum; the thickness explanation is plausible but no uncertainty or correction is given.

### D-02: No hysteresis

**Check.** No coercivity or remanence is resolvable in Fig. 4(c). This is compatible with a very soft ferromagnet and equally with a paramagnet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** The 2 K loop shows no opening at the plotted scale.

### D-03: Curie-Weiss behaviour

**Check.** The line is straight from about 6 to 50 K. Its slope, about 0.71 (µB/Eu)^-1 K^-1, equals the free Eu2+ value at 0.1 T (0.709), with the scale subject to D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** Linear from about 6 K to 50 K with the Eu2+ slope.

### D-04: Tc from Curie-Weiss intercept

**Claim (verbatim).** "The Curie temperature of Tc = 3 K was determined by extrapolating the Curie-Weiss linear fit to 1/M = 0." (p. 8; Fig. 4(d))

**Internal evidence.** The intercept reads 3.3 ± 0.3 K; no fit range or uncertainty is stated.

**Literature.** Ordering temperatures are located from magnetic isotherms (Arrott criterion) [C-013] or anomalies in susceptibility or heat capacity. EuMoO3 also used a 1/M fit, alongside a resistivity kink [C-004].

**Alternatives.** A paramagnet with ferromagnetic-sign interactions has the same positive intercept.

**Standard practice.** Arrott or modified Arrott analysis (P-6).

**Strongest reading.** The Weiss temperature is about +3 K if no demagnetizing correction applies (D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); C-013
- **Would settle it:** Arrott plots from dense isotherms between 1.8 and 8 K.
- **Summary:** The intercept is a Weiss temperature, not an ordering temperature.

### D-05: Ferromagnetic metal with Tc about 3 K

**Claim (verbatim).** "EuTaO3 is a ferromagnetic metal with a Curie temperature of approximately 3 K." (Abstract, p. 1; Summary; title)

**Internal evidence.** Metallic conduction is shown on GSO and LSAT. Magnetic evidence is a positive 1/M intercept and S-shaped M(B) with no hysteresis, all from a film on STO grown at 700 °C, not the 900 °C films used for transport. At 2 K, M(B) scaled to its 5 T value is 0.29, 0.43 and 0.63 at 0.25, 0.5 and 1 T; free Eu2+ (Brillouin, J = 7/2) gives 0.25, 0.46 and 0.72. Missing hysteresis (p. 8, as in EuNbO3 and EuMoO3) fits a soft ferromagnet but does not show one. No spontaneous magnetization, susceptibility cusp or heat-capacity anomaly is shown.

**Literature.** Related Eu2+ perovskites EuMoO3 and EuNbO3 were reported as ferromagnets at 5-6 K [C-004, C-005], which makes order plausible here but does not show it.

**Alternatives.** A Curie-Weiss paramagnet with positive θ, or short-range or glassy order. A demagnetizing field would lower M(B) of an ordered film too, so the M(B) shape does not rule order out either.

**Standard practice.** Remanence or Arrott intercept, ZFC/FC curves at low field, on the same films as transport (P-6).

**Strongest reading.** Conducting Eu-Ta perovskite films whose Eu moments have ferromagnetic-sign interactions of a few kelvin; ordering near 3 K is plausible and unproven.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d), p. 3, Fig. 2 inset
- **Would settle it:** Arrott plots and low-field ZFC/FC M(T) on a film whose transport is also measured.
- **Summary:** Metallic films and ferromagnetic-sign interactions are shown; long-range order is not.

### D-06: M-H data are out-of-plane

**Claim (verbatim).** "Out-of-plane M–H curves of 57 nm-thick EuTaO3/STO at various T." (Fig. 4 caption; p. 8)

**Internal evidence.** For a flat film with the field normal, demagnetization (N = 1) limits M to about H applied. With n(Eu) = 1.56 x 10^28 m^-3 (a = 0.40 nm), 1 µB/Eu gives µ0M = 0.182 T, so at 0.1 T M cannot exceed 0.55 µB/Eu. Fig. 4(d) at 2 K reads 1/M = 1.2 (M = 0.83); Fig. 4(c) at 0.25 T reads about 2.3 against a limit of 1.4. Dividing by 7.9/7.0 for a volume error leaves 0.73 and 2.0, still above the limit. Fig. S7 allows stylus thickness to be low by up to 36 % (a factor 1.56), which would nearly remove the excess (0.53 and 1.47) but puts saturation near 5 µB/Eu, at odds with all-Eu2+ (C-01).

**Literature.** Standard magnetostatics; no source needed.

**Alternatives.** In-plane data labelled out-of-plane; a discontinuous or three-dimensional magnetic phase (N < 1); a background or zero-offset error; a scale error of about 1.5 or more.

**Standard practice.** State geometry and demagnetizing treatment (P-5).

**Strongest reading.** A large Eu-like magnetization was measured; its geometry or scale is uncertain. If the geometry really is out-of-plane and M correct, the internal Weiss temperature would exceed the quoted 3 K (by up to about 2.6 K for N = 1).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d)
- **Would settle it:** State the field orientation; show in-plane and out-of-plane M(B) with substrate subtraction and the sample dimensions.
- **Summary:** Plotted low-field M exceeds the flat-film out-of-plane limit unless the thickness, and so the M scale, is wrong by about 1.5.

### D-07: Eu 4f magnetization saturates

**Check.** Fig. 4(c) shows saturation at 2 K. Attribution to Eu2+ follows from the size of the moment (C-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** The 2 K curve is flat by 4-5 T.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
