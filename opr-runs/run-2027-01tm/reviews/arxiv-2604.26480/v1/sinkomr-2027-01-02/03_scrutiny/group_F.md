# Group F

### F-01: conductivity tensor from the data

**Claim (verbatim).** "We calculated the longitudinal conductivity σxx = ρxx /(ρ2xx +ρ2yx ), and the Hall conductivity σxy = -ρyx /(ρ2xx +ρ2yx ) by using the original experimental ρxx (B) and ρyx (B) data" (p. 4)

**Internal evidence.** The formulas are right, but the plotted results do not follow from the plotted resistivities. Since ρyx is much smaller than ρxx, σxx ≈ 1/ρxx. At B = 0 and 2 K, Fig. 3(f) gives 1.64e4 S/cm, that is 61 µΩ cm, while Figs. 2(a) and 3(a) give 101 µΩ cm. At 300 K it gives 84 µΩ cm against 213. The field dependence also differs: at 2 K, 8 T, σ(8 T)/σ(0) is 0.65 in Fig. 3(f) and about 0.43 from Fig. 3(c). Independently of scale, the Hall-angle tangent must satisfy σyx/σxx = ρyx/ρxx. At 2 K, 4 T, Figs. 3(h) and 3(f) give 2490/12900 = 0.19; Fig. 3(e) (about 7.3 µΩ cm) over ρxx ≈ 180 µΩ cm gives 0.04.

**Literature.** This is matrix inversion; no source is needed.

**Alternatives.** A different crystal, a geometry factor changed between figures, or a plotting error would each give a mismatch; a single geometry factor cannot, because the ratio changes with temperature and the Hall angle is independent of geometry.

**Standard practice.** P-4, P-8: state which crystal and data each panel uses, and show raw ρxx(B) and ρyx(B).

**Strongest reading.** The inversion formulas are correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(a), 3(a), 3(c), 3(e), 3(f), 3(h)
- **Would settle it:** Release raw ρxx(B), ρyx(B) and recompute Fig. 3(f)-(h) and the fits.
- **Summary:** Fig. 3(f)-(h) are inconsistent with the resistivity data by factors of 1.6 to 5.

### F-02: low-field conductivity shows weak antilocalization

**Claim (verbatim).** "the conductivity at lower magnetic fields exhibits a typical weak anti-localization (WAL) behavior" (Title; Abstract; Conclusions)

**Internal evidence.** The evidence is a cusp-like fall of σxx at low field (Fig. 3(f),(g)). Two features of the data speak against interference. (1) Temperature: Fig. 3(b) gives about the same MR at 1 T at 40 K as at 2 K (about 25 %), and Fig. 3(f) shows the same fractional drop of σxx at 2 T (about 11 %) at both; the 2 and 40 K Kohler curves coincide. Phase coherence should shorten strongly over this range. (2) Size: Fig. 3(g) gives Δσ ≈ −1e3 S/cm at 1 T (a comparable or larger value follows from Figs. 2 and 3(b)). For a 3D conductor the interference term is of order e²/(8π²ħ l_B) per channel, a few S/cm at 1 T: evaluating Eq. (5) of Lu and Shen with unlimited phase length and mean free path 10-94 nm gives magnitudes of 0.4 to 1.4 S/cm per Weyl valley at 1 T. Hundreds of channels would be needed. Even the most generous two-dimensional reading, one coherent channel for every 0.4 to 0.6 nm of thickness with the paper's lϕ = 36 nm, gives only about 60-90 S/cm at 1 T.

**Literature.** Lu and Shen [C-010] give the 3D form; Salawu et al. [C-007] give the 3D expression, scaling as N/l_B, and note that these effects are weaker in 3D.

**Alternatives.** Ordinary orbital MR of high-mobility multiband carriers, anisotropic scattering, disorder-induced linear MR, and field suppression of spin scattering all give low-field structure. The paper rules out only a single constant-τ calculation (E-06).

**Standard practice.** P-3, P-9: WAL claims normally show the temperature evolution of the cusp, a physically sized prefactor, lϕ(T), and a perpendicular-versus-parallel field comparison.

**Strongest reading.** The MR has a sharp, non-quadratic low-field part of unidentified origin.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3(b),(d),(f),(g); C-010; C-007
- **Would settle it:** Fit Δσ(B,T) of the corrected data from 2 to 40 K and show lϕ(T) and the channel number.
- **Summary:** The effect is hundreds of times too large and does not fade by 40 K.

### F-03: HLN fit values

**Check.** Eq. (4) is the 2D formula applied to a bulk conductivity, so α carries units of inverse length, none given. Its prefactor is e²/(πħ), 2π times the usual e²/(2π²ħ) (textbook form; [42] was not opened). The mismatch below uses the equation as printed. With the printed α = 1.7e9 and lϕ = 36 nm, Eq. (4) gives about 1.8e5 S/m at 3 T, while Fig. 3(g) shows 2.8e5 S/m.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4), Fig. 3(g)
- **Would settle it:** State the formula, units and thickness actually fitted.
- **Summary:** Printed equation and parameters do not reproduce the plotted fit.

### F-04: large α means many bulk channels

**Check.** α of 1.7e9 is a dimensional number (per metre), so it cannot be compared with the dimensionless α ∼ 1 of a single 2D channel. Read as channels per metre (one per 0.6 nm), it still does not show that coherent 2D channels exist in a bulk needle, and with the usual prefactor it gives a tenth of the plotted Δσ; the size argues against interference (F-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Convert to channels per thickness and compare with the number of pockets.
- **Summary:** Compares a dimensional fit value with a pure number.

### F-05: what Chen et al. predict

**Check.** Chen et al. [C-001] find ∝ √B for 3D weak localization (short-range disorder) and ∝ −ln B for 2D weak antilocalization (long-range disorder). The paper attributes √B to 3D antilocalization.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correct the sentence.
- **Summary:** The source assigns √B to weak localization.

### F-06: using −ln B for VP2

**Check.** The −ln B law in [C-001] comes from 2D diffusion forced by the torus-shaped Fermi surface and long-range disorder. The paper says VP2's surface is not a torus and that other geometries have shown −ln B [8], [43] (not opened); precedent in other materials is no reason for 2D diffusion in a needle crystal 50 µm thick with lϕ = 36 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 5
- **Would settle it:** Show 2D character, for example by field-angle dependence of the cusp.
- **Summary:** No reason for 2D interference in a bulk crystal.

### F-07: WAL affects Hall data only with more than one carrier

**Check.** The two-carrier argument is standard: a single carrier's Hall coefficient 1/ne does not depend on mobility. Vu et al. [C-008] (abstract) say the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct and consistent with the cited method.

### F-08: two-carrier fit parameters

**Claim (verbatim).** "yielding ne = 5.6 × 10−19 cm−3 , nh = 7.1 × 10−19 cm−3 , µe = 0.05 cm2 V−1 s−1 and eDh (0) = 0.11 cm2 V−1 s−1" (p. 6)

**Internal evidence.** As printed (densities of order 10^-19 cm^-3), σ = e(ne µe + nh µh) is about 1.7e-38 S/cm, against 1.64e4 S/cm in Fig. 3(f). With the exponent sign corrected it is 1.7 S/cm; reading the mobilities also as m²/(V s) (500 and 1100 cm²/(V s)) gives 1.7e4 S/cm. So both the exponent sign and the mobility units are wrong. The data fitted are themselves inconsistent (F-01). No uncertainties are given. Eqs. (5)-(6) also misprint the electron density index.

**Literature.** Salawu et al. [C-007] and Vu et al. [C-008] give the method; neither bears on these values.

**Alternatives.** The four parameters and the assumption that only Dh changes with field are not tested against other choices; the n used in ΔDh = Δσxx/(ne²) is not specified.

**Standard practice.** P-2, P-10.

**Strongest reading.** With units corrected, the parameters match the σxx(0) plotted in Fig. 3(f).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 3(f)
- **Would settle it:** Refit the corrected tensor and quote units and uncertainties.
- **Summary:** Values miss σ(0) by 10^4 even with the exponent sign fixed, and rest on inconsistent data.

### F-09: Hall nonlinearity is due to WAL

**Claim (verbatim).** "implying that the non-linearity of Hall resistivity at low field is due to the WAL correction" (p. 6)

**Internal evidence.** The fit builds the field dependence of Dh from the measured Δσxx and assigns all of it to WAL, so the agreement in Fig. 3(h) does not test the assignment. The fitted data do not match Fig. 3(e) (F-01).

**Literature.** Vu et al. [C-008] (abstract) apply such a model to Bi1-xSbx where a MR dip and Hall nonlinearity occur together.

**Alternatives.** Two bands with unequal, field-independent mobilities give nonlinear ρyx(B) without any interference; temperature-dependent densities and mobilities can make it appear only at low temperature. No fit without WAL is shown.

**Standard practice.** P-3, P-10: compare with a constant-mobility two- or three-band fit.

**Strongest reading.** A two-carrier model can describe nonlinear Hall data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5-6, Fig. 3(e),(h)
- **Would settle it:** Show the conventional two-carrier fit to corrected data and its residuals.
- **Summary:** The ordinary multiband explanation is not excluded.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-08
- Registry changes made in this phase: none
