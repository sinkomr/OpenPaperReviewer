# Phase 3: Group D, Anomalous Hall analysis

### D-01: Hole carriers and changing carrier density

**Claim (verbatim).** "The value of RO shows a considerable rise with increasing temperature which shows that the carrier density strength in this sample is sensitive to temperature." (p. 12, Fig. 5b)

**Internal evidence.** R0 rises from about 1.6 to 9×10⁻¹⁰ m³/C between 2 and 170 K, where the high-field part of ρxy is curved (Fig. 5a). The anomalous term follows M(H), which keeps rising at high field (Fig. 2b), and that slope is assigned to R0.

**Literature.** [C-001] finds R0 behaving differently in Fe1/3CrTe2.

**Alternatives.** Multiband transport, and the anomalous contribution from the paramagnetic-like slope of M near TC, would change R0 without a change in carrier density.

**Standard practice.** Subtract RS·dM/dH before extracting R0, with uncertainties.

**Strongest reading.** The high-field Hall slope is positive and grows with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b; C-001
- **Would settle it:** Extract R0 with the measured M(H) included in the fit.
- **Summary:** R0 is positive, but its sixfold rise is a single-band reading of a slope that also contains any high-field change of M.

### D-02: RS and R0 magnitudes

**Claim (verbatim).** "Notably, the magnitude of RS is approximately two orders of magnitude larger than RO." (p. 12, Fig. 5b)

**Internal evidence.** From Fig. 5b: 3.06×10⁻⁸ / 1.6×10⁻¹⁰ ≈ 190 at 2 K; 3.37×10⁻⁸ / 9.0×10⁻¹⁰ ≈ 37 at 170 K.

**Literature.** None needed.

**Alternatives.** The plotted RS does not reproduce from the paper's ρAHE and MS (see D-03). With RS computed in SI the ratio would be about 490 at 2 K and 97 at 170 K, and "two orders of magnitude" would hold at all temperatures. The verdict follows the paper's plotted values.

**Standard practice.** None.

**Strongest reading.** RS far exceeds R0; by two orders only at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** State the ratio with its temperature.
- **Summary:** The ratio is about 200 at 2 K but about 37 at 170 K.

### D-03: Values of RS

**Claim (verbatim).** "As shown in the Fig. 5(b), RS (T) is also positive and increases with increasing temperature." (p. 12, Fig. 5b)

**Internal evidence.** Density from Fe0.6Cr3Te6 (955 g/mol) and three cells of a = 3.87, c = 6.01 Å is 6.78 g/cm³, so 43.5 emu/g is μ0M = 0.372 T. With ρAHE = 2.93 μΩ cm, RS = 7.9×10⁻⁸ m³/C at 2 K (8.7×10⁻⁸ at 170 K), against 3.07 and 3.37×10⁻⁸ plotted. Eq. 4 writes 4πRS MS, a Gaussian-units form used with SI values.

**Literature.** None needed.

**Alternatives.** A different M normalisation or an unstated convention; the paper gives none that reproduces the numbers.

**Standard practice.** State units and the density used.

**Strongest reading.** The claim as written concerns sign and trend only, and both hold in Fig. 5b and in the SI recomputation (7.9 to 8.7×10⁻⁸ m³/C). The plotted magnitude is a separate matter: a note, not part of this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Fig. 5c, Eq. 4
- **Summary:** RS is positive and rises overall with temperature; its plotted magnitude is about 2.6 times smaller than an SI recomputation from the paper's own values (a note).

### D-04: Skew scattering dominates

**Claim (verbatim).** "A thorough analysis of the anomalous Hall effect (AHE) shows that extrinsic skew-scattering contribution ... dominates the anomalous Hall response." (abstract)

**Internal evidence.** Reading Fig. 5d and refitting reproduces the paper: a ≈ 3.5×10⁻⁴ g/emu from the points up to 110 K, skew ≈ 46 and intrinsic ≈ -20 (Ω cm)⁻¹ at 2 K against a total of 26. The a value is an intercept at ρxx = 0 extrapolated from data between 336 and 381 μΩ cm. The line misses the 130-170 K points by up to 11 %. A form with a separate residual-resistivity term, ρAHE/M = c0 + c2ρxx², fitted to all ten points (r² = 0.93) gives an intrinsic part of only +2 to +4 and an extrinsic rest of 22-23 (Ω cm)⁻¹.

Over 2-90, 2-110 and 2-170 K this second form fits ρAHE/M on the same points at least as closely as the two-term form (rms residual 9 %, 18 % and 37 % smaller; over 2-70 K the two-term form is closer).

**Literature.** σxx = 1/ρxx ≈ 3×10³ (Ω cm)⁻¹ lies in the bad-metal range (below 10⁴) of [C-003], where σAH falls faster than linearly with σxx; skew scattering linear in σxx is identified there with σxx above about 10⁶. The form of [C-002] is the one used here; [C-012] shows that using total ρxx(T) in the linear term is unsound when phonons change ρxx.

**Alternatives.** Side jump and intrinsic parts in a dirty metal, or a scaling σAH ∝ σxx^1.6, are not tested. In both two-parameter forms the residual extrinsic term is large, which supports "extrinsic" more than "skew".

**Standard practice.** Vary ρxx0 across samples, or fit the forms of [C-012] and compare (P-18).

**Strongest reading.** Within either tested form a scattering-related term is the larger part at low T; that it is skew scattering is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, 5e, Fig. 3; C-002; C-003; C-012
- **Would settle it:** Samples or films with different residual resistivity, analysed with a scaling that separates ρxx0.
- **Summary:** A small AHC in a poorly conducting metal points to a scattering-affected response, but the split, and the "skew" label, depend on the assumed form.

### D-05: Fe disorder as the source

**Claim (verbatim).** "extrinsic skew-scattering contribution, which is associated to Fe-related disorder" (abstract)

**Internal evidence.** ρ0 ≈ 340 μΩ cm and RRR ≈ 1.5 show strong disorder. No sample with different Fe order or content is measured.

**Literature.** [C-001] says its extrinsic part "probably" comes from Fe-site disorder.

**Alternatives.** Cr vacancies, Te defects, stacking faults or contact effects also raise ρ0. The conclusion says "probably", the abstract does not.

**Standard practice.** A composition or disorder series.

**Strongest reading.** Fe-site disorder is a plausible source of scattering.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13, p. 15; C-001
- **Would settle it:** Transport across crystals with different Fe content or order.
- **Summary:** Disorder is large, but nothing varies or measures the Fe disorder to tie the term to it.

### D-06: Intrinsic AHC linear in MS

**Claim (verbatim).** "The systematic separation of intrinsic and extrinsic components reveals that, over a wide temperature range, the intrinsic anomalous Hall conductivity scales linearly with the saturation magnetization" (abstract)

**Internal evidence.** σint is computed as σAHE - aMS/ρxx. Where Fig. 5d is on its line, y = a + bρxx, this is identically bMS, so linearity there restates the fit of Fig. 5d. Recomputing with other values of a: R² of σint against MS is 0.95 for a = 0, 0.92 for 1×10⁻⁴, 0.56 for 2×10⁻⁴ (where the remainder is nearly zero and flat), 0.97 for a = 3×10⁻⁴, 0.997 for the paper-like 3.5×10⁻⁴ and 0.999 for 4×10⁻⁴, while σint at 2 K moves from +26 to -26 (Ω cm)⁻¹. A high R² therefore does not select the decomposition. The paper-like line has an intercept of about +2.5 (Ω cm)⁻¹, and the derived term is opposite in sign to the total. With ρAHE/M = c0 + c2ρxx² the intrinsic part is +1 to +4 (Ω cm)⁻¹ instead (+1 to +2 for windows up to 90 or 110 K, +2 to +4 for all ten points), and that form fits ρAHE/M at least as closely over 2-90, 2-110 and 2-170 K (see D-04).

**Literature.** [C-002] used this method for Mn5Ge3, where the line held to 0.8 TC, the corrected result passed through the origin and first-principles Berry curvature agreed; it also says the separation cannot be unique. Here the line fails above about 110 K (0.6 TC) and no calculation is given. [C-012] shows the form is improper when ρxx varies with temperature.

**Alternatives.** The linearity can come from MS, ρxx and ρAHE all changing smoothly and monotonically with T. No measurement excludes this.

**Standard practice.** Fit uncertainties on a and b, a fit-window test, an alternative scaling and an independent calculation (P-18).

**Strongest reading.** Under the assumed two-term form, with a fixed from the lower-temperature points, the residual term is close to linear in MS. That is a property of the model as fitted; it does not establish how the intrinsic conductivity behaves.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Fig. 5d, 5f; C-002; C-012
- **Would settle it:** Independent separation by changing ρxx0, compared with a Berry-curvature calculation.
- **Summary:** The plotted quantity is what remains after subtracting an assumed term; its straight line against MS follows largely from that construction and does not survive as a test of intrinsic behaviour.

### D-07: Spin-fluctuation framework

**Claim (verbatim).** "The linear behaviour of intrinsic anomalous Hall conductivity with magnetization is in line with a long wavelength spin-fluctuation framework, where thermal spin disorder lowers net magnetization without significantly altering the underlying electronic structure." (abstract)

**Internal evidence.** It rests on D-06 and B-10.

**Literature.** [C-002] supported the same statement with first-principles calculations for Mn5Ge3; that support does not transfer to this compound.

**Alternatives.** Any M-linear scattering term, or a model artefact, gives the same line.

**Standard practice.** A calculation of the AHC for this structure with rotated spins, as in [C-002].

**Strongest reading.** The data do not exclude the spin-fluctuation picture.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 5f, Fig. 2b; C-002
- **Would settle it:** First-principles AHC for Fe1/5CrTe2 with spin disorder.
- **Summary:** The argument needs an established intrinsic term proportional to M; D-06 does not provide it and no calculation or independent probe is added.

### D-08: Well-defined intrinsic Berry contribution

**Claim (verbatim).** "spin fluctuations and disorder coexist with a well-defined intrinsic Berry-curvature contribution to the Hall response." (abstract)

**Internal evidence.** The paper-like decomposition gives -20 (Ω cm)⁻¹ at 2 K relative to a total of +26; the residual-resistivity form gives +1 to +4; Fig. 5e plots +20 with the total negative.

**Literature.** No calculation for this compound is cited.

**Alternatives.** Side jump also scales as ρxx² and cannot be told apart from intrinsic by this method; the paper notes the ρ² term can be either (p. 12) and then calls it intrinsic.

**Standard practice.** Independent variation of ρxx0, and a band calculation.

**Strongest reading.** An intrinsic part may exist; its value is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 5; C-012
- **Would settle it:** As D-06.
- **Summary:** The size and even the sign of the intrinsic term depend on the fitting form, so it is not well defined by these data.

### D-09: SH constant and in the usual range

**Claim (verbatim).** "SH remains almost constant with temperature below TC and weakly depends on magnetic field [64]. These SH values corroborate the validity of the scaling analysis because they fall within the usual range of 0.01-0.14" (p. 13, Fig. 5e inset)

**Internal evidence.** The inset reads 0.043 V⁻¹ at 2 K and 0.028 at 170 K. SH = σAHE/M: 2600 S/m / 2.96×10⁵ A/m = 0.0088 V⁻¹ at 2 K and 1040 / 1.80×10⁵ = 0.0058 at 170 K (density from D-03). Even a value inside a broad range would not test the split between mechanisms.

**Literature.** [C-007] finds SH independent of T in MnSi. The range 0.01-0.14 was not found by text search of the arXiv version of [25] [C-003].

**Alternatives.** An unstated unit convention.

**Standard practice.** State units and conversion.

**Strongest reading.** SH varies smoothly and moderately with T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e inset, Fig. 5c, Fig. 5f
- **Would settle it:** Recompute SH in SI and drop it as a validation.
- **Summary:** The paper's own inset falls by about 35 % from 2 to 170 K, and SI conversion of its data gives 0.009 to 0.006 V⁻¹, below the quoted range.

### D-10: Decomposition plotted in Fig. 5e

**Claim (verbatim).** "the skew scattering contribution and intrinsic contribution to anomalous Hall conductivity along with the total anomalous Hall conductivity has been depicted in Fig. 5(e)." (p. 13, Fig. 5e)

**Internal evidence.** Fig. 5c inset shows total σ = +26 → +10; Fig. 5e shows total -26 → -10 and skew -46 → -22, intrinsic +20 → +11; Fig. 5f shows intrinsic -20 → -11. With total positive, skew must be +46 and intrinsic -20. The text never says the two have opposite signs.

**Literature.** None.

**Alternatives.** A sign convention applied to two of the three series.

**Standard practice.** One convention throughout.

**Strongest reading.** The magnitudes are consistent: |skew| - |intrinsic| = |total|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c, 5e, 5f
- **Would settle it:** Replot with consistent signs and state that the terms oppose.
- **Summary:** Signs in Fig. 5e disagree with Figs. 5c and 5f.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
