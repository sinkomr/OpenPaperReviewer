# Group C: Hall effect and multiband transport

### C-01: Nonlinear Hall resistivity at low temperature

**Check.** Fig. 2(d) and its inset: at 2-8 K ρxy is negative below ≈ 1.5 T with a minimum of ≈ −0.3 mΩ cm near 0.6 T, then positive with slope ≈ 0.45 mΩ cm T⁻¹ between 6 and 9 T (ρxy(9 T) ≈ 4.25 mΩ cm); at 30 and 50 K a shallower minimum remains near 1-1.5 T; at 120 K the curve is linear. The description matches the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ρxy(B) is negative at low field and has a positive high-field slope below about 100 K, as described.

### C-02: Nonlinear Hall response indicates multiband transport with hole and electron pockets

**Internal evidence.** The nonlinearity is shown (C-01). The inference of electron and hole pockets rests on the σxy fits of Fig. S3, and the paper also says (p. 10) that the nonlinearity "clearly shows that both electron- and hole-like carriers participate". The ordinary alternative, a magnetisation-dependent (anomalous or topological) Hall term, is not considered. In this material the minimum of ρxy at 2-8 K (≈ 0.6 T) sits at the 0.8 T metamagnetic field of Fig. 1(c); a similar shallower minimum remains at 30 and 50 K (Fig. 2(d)), far above T_N, where M(B) is still large (Fig. 1(c) shows M ≈ 3 µB at 8 K and 3 T); and the same compound family shows a large anomalous or unconventional Hall signal that persists above T_N (the abstracts of refs. [21] and [25], C-001 and C-002, both read for this purpose). No fit with ρxy = R₀B + R_s M, which the available M(B) data would allow, is attempted. A second check is internal: the three-band parameters at 2 K do not reproduce ρxx(0) or the measured MR (C-03), so the fits do not constrain the carriers beyond the shape of σxy.

**Literature.** The two DyPtBi abstracts [C-001], [C-002] show that an anomalous Hall term is a known ordinary alternative in this family; they do not show it in DyPtSb.

**Alternatives.** An anomalous or topological Hall contribution from the Dy moments; field-dependent scattering; a single-carrier-type response with a nonlinear magnetisation term.

**Standard practice.** A multiband Hall analysis in a magnetic material normally includes the magnetisation term and a simultaneous treatment of ρxx(B) (P-23, P-24); neither is shown.

**Strongest reading.** The Hall response is nonlinear below ≈ 100 K, with a positive high-field slope corresponding to hole-like carriers of order 10¹⁸ cm⁻³; that electron-like pockets also contribute is plausible and consistent with the data, but not established against an anomalous Hall term.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 1(c), Fig. S3; C-001; C-002
- **Would settle it:** fit ρxy(B) at 2-70 K with R₀B + R_s M(B) using the measured M(B), jointly with ρxx(B), and compare with the multiband description; or quantum-oscillation / ARPES evidence for an electron pocket.
- **Summary:** Nonlinear Hall is shown, but the electron-and-hole-pocket reading is not separated from an anomalous Hall term.

### C-03: Three-band description at 2 K

**Internal evidence.** The 2 K fit has six free parameters on one curve (σxy(B), 0-9 T) and no uncertainties. I computed the semiclassical response of the quoted parameters (n_h1 = 1.3 × 10¹⁸, n_h2 = 1.16 × 10¹⁸, n_e = 9.18 × 10¹⁷ cm⁻³; µ_h1 = 691, µ_h2 = 3873, µ_e = 4571 cm² V⁻¹ s⁻¹): σxy(9 T) = 10.1 kS m⁻¹, which matches Fig. S3(a) (≈ 10 ± 0.5), but σxx(0) = e Σ n_i µ_i = 1.54 × 10⁵ S m⁻¹ (ρ(0) = 0.65 mΩ cm), against ρ(2 K) ≈ 4.4 ± 0.1 mΩ cm in Fig. 2(a), a factor 6.8 (the Hall fit does not use σxx); the same parameters give ρxy(9 T) = 2.08 mΩ cm against the measured 4.25 ± 0.1, and a TMR of +520% at 9 T against the measured −2.5% (Fig. 2(b)). With field-dependent magnetic scattering in this material (TMR from +14% to −28% within 4 T) a field-independent-mobility model cannot be expected to fit ρxx, so the parameters are effective fitting numbers and cannot be read as pocket densities and mobilities. The two-band fit at 4 K (C-04) gives n_e ≈ 7.5 × 10¹⁶ cm⁻³, twelve times smaller than at 2 K, and n_h ≈ 1.1 × 10¹⁸ against 2.46 × 10¹⁸ cm⁻³. "Best described" is not supported by a goodness-of-fit comparison (P-25); only the failure of the two-band fit is mentioned.

**Alternatives.** Parameter degeneracy of an eight-parameter-family model on one curve; an anomalous Hall term (C-02).

**Strongest reading.** A three-band expression can be fitted to the 2 K σxy; its parameters are not shown to describe three pockets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a), p. 14; Fig. 2(a),(b),(d)
- **Would settle it:** a joint fit of σxx(B) and σxy(B) (or a mobility-spectrum analysis) with parameter uncertainties, at 2, 3, 4 K.
- **Summary:** The 2 K parameters imply ρ(0) of 0.65 mΩ cm against 4.4 measured and a +520% MR against −2.5% measured.

### C-04: Two-band description at 4-50 K

**Check.** Fig. S3(a)-(e) shows good agreement of the two-band curves with σxy at 2 (three-band), 4, 8, 30 and 50 K; the parameters in Fig. S3(f) are given for four temperatures only (4, 8, 30, 50 K), with n_h ≈ 1.1, 1.25, 8, 4 × 10¹⁸ cm⁻³ and n_e ≈ 7.5, 20, 4, 14 × 10¹⁶ cm⁻³, i.e. non-monotonic, and no uncertainties. The 3, 6 and 70 K Hall curves of Fig. 2(d) are not fitted. At 4 K the parameters give σ(0) ≈ 2.8 × 10² S cm⁻¹ against ≈ 1.7-2.0 × 10² S cm⁻¹ from ρ(4 K) ≈ 5-6 mΩ cm (Figs. 2(a), 5(a), S4(b); read ± 0.5), a 1.4-1.6× discrepancy, much smaller than the 6.8× at 2 K. The fits describe the data, within the limits of a four-parameter model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a)-(f)
- **Would settle it:** the fit at every measured temperature with uncertainties and the resulting σ(0).
- **Summary:** A two-band curve fits σxy, but the parameters are irregular and have no uncertainties.

### C-05: Hall evolution corroborates Fermi-surface reconstruction

**Internal evidence.** The only evidence is that a three-band model is used at 2 K and a two-band model at 4 K and above. T_N = 2.2 K lies between them, so a change of the carrier structure at the AFM transition is physically conceivable (Brillouin-zone folding), but the change of model is a statement about fit quality, not a measurement of the Fermi surface. The change is not tested at intermediate temperature although 3 K data exist (Fig. 2(d)); the 2 K parameters are inconsistent with ρxx (C-03); n_e changes by a factor twelve between 2 and 4 K; and there are no uncertainties. The paper offers no quantum-oscillation, ARPES or de Haas-van Alphen data, and the calculation of Fermi surfaces under field is "beyond the scope of the present work" (p. 9). The claim says "possible" and "corroborates", which overstates what a model switch shows.

**Strongest reading.** The 2 K Hall curve needs a more complex fit than the 4 K curve; whether the Fermi surface changes at T_N is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, p. 14; Fig. 2(d)
- **Would settle it:** Shubnikov-de Haas or de Haas-van Alphen oscillations, or a dense-temperature Hall series (2, 2.5, 3, 4 K) fitted with one model and uncertainties.
- **Summary:** A switch from three to two fit bands between 2 and 4 K does not measure a Fermi-surface change.

### C-06: Carrier densities of order 10¹⁸ cm⁻³ and mobilities of order 10³ cm² V⁻¹ s⁻¹

**Check.** The high-field Hall slope at 2 K (≈ 0.45 mΩ cm T⁻¹) gives an apparent hole density of ≈ 1.4 × 10¹⁸ cm⁻³; the fitted densities range from 7.5 × 10¹⁶ to 8 × 10¹⁸ cm⁻³ (Fig. S3(f)) and mobilities from 150 to 5500 cm² V⁻¹ s⁻¹. The optical plasma frequency (ω_p = 180 meV at 5 K) corresponds to n/m* = 2.3 × 10¹⁹ cm⁻³ per electron mass, i.e. n ≈ 3 × 10¹⁸ cm⁻³ for m* ≈ 0.14 m_e, consistent in order of magnitude. "Apparent" and "of order" make the statement an order-of-magnitude one. It supports "low-carrier", subject to the caveats of C-02 and C-03 on the number of carrier types.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hall slope, fits and optical weight all point to carrier densities of order 10¹⁸ cm⁻³.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (for E-08, G-01), C-03 and C-05 (for D-07), C-06 (for E-09, G-01)
- Registry changes made in this phase: none
