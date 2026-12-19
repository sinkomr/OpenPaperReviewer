# Group D: Dielectric constant and dead-layer model (Fig. 3)

### D-01: Dirac-point slope gives ε_eff

**Check.** Along the charge-neutrality line n = 0 in both channels, so C_TG V_TG + C_BG V_BG = const and dV_TG/dV_BG = −C_SiO2/C_LaOBr. Graphene's quantum capacitance does not enter at n = 0. This is Eq. (1) and is the same method as in Söll et al., who obtain ε ≈ 9 ± 0.4 from two flakes [C-001]. Rearranged: ε_eff = ε_SiO2 t_LaOBr / (s · t_SiO2), with s the slope. For ε_eff = 6 at 18 nm, s = 3.9·18/(6·285) = 0.041; for 10.6 at 83 nm, s = 0.107; both give a Dirac-line shift of 1.6–4.3 V over the 40 V V_BG window of Fig. 3b, a measurable size. Uncertainty: ε_eff ∝ t_LaOBr, so an AFM thickness uncertainty of 1–2 nm (not stated) is 6–11 % (0.4–0.7 in ε) at 18 nm; the quoted bars in Fig. 3c (0.1–0.4) have no stated origin and may exclude it. A common 285 nm SiO2 thickness tolerance scales all points together. The method is standard and the equation is right; the uncertainty analysis is missing (P-4, P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard, correctly stated method; the stated error bars have no described origin.

### D-02: ε_eff rises with t from 5.9 to 10.6

**Internal evidence.** Fig. 3c (300 dpi crop; ±0.1 in ε, ±3 nm in t): 8 points between 18 and 35 nm span 5.9–7.6 (mean 6.8, s.d. 0.7); 3 points at 63–83 nm span 8.8–10.6 (mean 9.6, s.d. 0.9). The difference, 2.8, is ≈ 4.9 standard errors by my estimate (±0.6), so the rise is clear in this sample. Within 18–35 nm the scatter (≈ 1.7) is comparable with the trend over that range, and there is no device between 35 and 63 nm. The two 83 nm devices differ by 1.2 (9.4 and 10.6) while their quoted bars are ≈ 0.1, so device-to-device spread is about ten times the plotted error (P-22). The numerical range 5.9–10.6 matches the text; the abstract says "6 to 11". Only 11 of 18 devices appear (Q-1). The earlier measurement of ε ≈ 9 at 46–56 nm [C-001] lies on this curve (≈ 8.5 at 50 nm; its two flakes gave 8.6 at 56 nm and 9.4 at 46 nm, against 9.0 and 8.5 on the curve: the pair is in the opposite order to the trend but inside the device spread of ≈ 1.2), a room-temperature consistency check that the paper does not mention. **Strongest reading.** ε_eff, from the Dirac-slope method, increases from ≈ 6–7.5 at 18–35 nm to ≈ 9–10.6 at 63–83 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 5; C-001
- **Summary:** ε_eff rises clearly from thin to thick devices, with device-to-device scatter much larger than the plotted error bars.

### D-03: The thickness dependence is a direct consequence of dead layers

**Internal evidence.** Eq. (3) is linear in t: t/ε_eff = t/ε_bulk + D. From the plotted blue curve D ≈ 1.6–1.9 nm (t/ε_eff − t/12.2 at 18, 20, 100 and 300 nm gives 1.6, 1.6, 1.7, 1.9 nm; a straight-line fit of t/ε_eff against t through the curve gives ε_bulk = 12.1 and D = 1.6 nm); my own fit of the digitised points gives 1.6 nm. (Phase 7 correction: the Phase 3 reading of 2.0 ± 0.3 nm was too high at 18–20 nm.) D is never stated in the paper. **The model does not discriminate.** Any series capacitance that does not depend on t gives the same line, whatever its origin. If the extra layers have ε_i = 1 (a vacuum or void gap), D = 1.6–1.9 nm needs a total of D/(1 − 1/12.2) = 1.7–2.1 nm; for ε_i = 5 it needs 13.6–16 nm. So the fit requires nanometre-scale layers of very low permittivity, larger than the ≈ 0.3 nm van der Waals gap at each interface. **Alternatives (what rules them out: nothing in the paper).** (a) Polymer residue, adsorbates, bubbles or a gap at the graphene/LaOBr interface from the PPC/PDMS transfer, or damage at the evaporated Ti/Pd/Au top contact, all extrinsic and t-independent; (b) a systematic AFM thickness offset, which acts as a t-independent D (a 1 nm offset on 18 nm is 5.6 %); (c) device-to-device ε variation (see D-02). **Literature.** Majdoub et al. derive an intrinsic dead layer for cubic centrosymmetric dielectrics between identical metal electrodes and test it on a 2.7 nm SrRuO3/SrTiO3/SrRuO3 capacitor [C-003]. LaOBr is tetragonal and layered, one electrode is graphene, and the films are 11–83 nm. Stengel and Spaldin (C-006) and Huang et al. (C-007) could not be opened, so the claim that [28, 30] support a "direct consequence" rests on [C-003] alone. **Reply the authors could make (Phase 7 defence pass).** The paper defines the dead layer phenomenologically, as "a thin region of reduced permittivity" at each electrode–dielectric interface with thicknesses "independent of the total flake thickness" (p. 5, before Eq. 3), so an extrinsic interface layer is still an "interfacial dead-layer" in the paper's own sense, and the data do show such a layer. This answers the alternatives (a) above as far as the abstract's words go, but not the identification with the intrinsic effect of [28, 30] that the sentence "direct consequence of the dead-layer effect" and Eq. (4) (flexoelectric length l = 4.5 nm) imply, and not (b) and (c), which are not interfacial. The verdict stays Partially Supported, and Major by the headline rule. **Strongest reading.** ε_eff(t) is described by a t-independent series contribution equivalent to ≈ 1.7–2.1 nm of vacuum. Whether it is an intrinsic dead layer or an extrinsic interface layer is not shown, and "direct consequence" is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eq. (3), Fig. 3c–d, p. 5; C-003
- **Would settle it:** ε_eff for devices with a deliberately varied interface (second transfer method, an hBN spacer of known thickness, or cross-section TEM of the interfaces) to show whether D changes.
- **Summary:** The data fit a t-independent series layer of ≈ 1.6–1.9 nm; its intrinsic origin is assumed, not tested.

### D-04: ε_bulk = 12.2, in agreement with theory

**Internal evidence.** The value is the t → ∞ limit of Eq. (3). My reconstruction from the 11 digitised points (unweighted linear fit of t/ε_eff against t): ε_bulk = 12.1, D = 1.6 nm, which reproduces the paper's 12.2. Its 1σ interval from the slope uncertainty is 11.4–12.9 (slope 0.0828 ± 0.0053 nm⁻¹); a bootstrap over the points gives a 95 % interval of 9.8–13.9. If only the 8 points below 50 nm are fitted, ε_bulk = 8.7 and D = 0.8 nm (slope 0.115 ± 0.022 nm⁻¹, so ε_bulk 7.3–10.7 at 1σ: the thin points alone do not constrain the limit). Weighting by the plotted error bars (my reading of their sizes, 0.1–0.45) gives 13.2, with a formal 1σ of ±0.2 that the scatter between devices (D-02) shows to be far too small; dropping the 10.6 point gives 11.0 and dropping the 9.4 point 12.6. The curve drawn in Fig. 3c itself, fitted as a straight line in t/ε_eff against t, gives ε_bulk = 12.1. So the extrapolation rests on three devices at 63–83 nm, where ε_eff is 82 % of the limit, and relies on D being the same at all thicknesses. The paper gives no uncertainty, weighting or D (P-3, P-25). The DFT value 12.5 [C-002] is a zero-temperature calculation for defect-free bulk; [C-001] itself notes that calculations of this kind carry a 25 % margin. "In agreement" is therefore supported at about the ±10 % level my estimate gives, which is not a stringent test. The independent measurement at 46–56 nm [C-001] agrees with the curve. **Alternatives.** If D varies with t, or the 83 nm points are high (see D-02), the limit changes. **Reply the authors could make, and the re-rating (Phase 7).** The slope of Eq. (3) gives ε_bulk whatever the origin of D, provided D does not depend on t, which the paper states as its assumption (p. 5); so D-04 does not depend on the open question in D-03. The reproduced value (12.1) is within 1 % of the stated 12.2 and within 3 % of 12.5, and the independent measurement at 46–56 nm [C-001] lies on the curve. What the finding asks for is a fit uncertainty, a weighting statement and the fit range, which the rubric counts as a missing uncertainty (Minor: every conclusion stands as written once it is added); the extrapolation from three thick devices is a limit on the stringency of the test of the DFT value, not a reason to doubt "in agreement". The severity of Major given in Phase 3 does not pass the rubric's tests, and the claim as written is established within the uncertainty, so the verdict is changed to Supported. **Strongest reading.** ε_bulk ≈ 12 ± 1.5 (my estimate; bootstrap 95 % interval 9.8–13.9; statistical only) as an extrapolation of a t-independent series model from t ≤ 83 nm, consistent with the predicted 12.5; the test of the DFT value is at the ±10–15 % level. The reported three significant figures carry no stated uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 5; C-002; C-001
- **Would settle it:** the fit uncertainty of ε_bulk and D, with weighting, and the fit repeated for t < 50 nm and for the thickest points alone; ideally devices between 45 and 62 nm and above 100 nm.
- **Summary:** ε_bulk ≈ 12 is reproduced and agrees with 12.5 within a wide, unstated uncertainty (about ±1.5).

### D-05: Eq. (3) follows from series capacitors

**Check.** For series capacitors of equal area A, 1/C_eff = (t − t_i1 − t_i2)/(ε_bulk ε0 A) + t_i1/(ε_i1 ε0 A) + t_i2/(ε_i2 ε0 A). With C_eff = ε_eff ε0 A/t, multiplying by t gives t/ε_eff = t/ε_bulk + Σ t_i(1/ε_i − 1/ε_bulk), which is Eq. (3), and D is the sum as defined. The assumption that t_i is independent of t is stated. The source [31] could not be opened (C-007); the algebra stands alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (3) re-derived from series capacitors; assumption stated.

### D-06: k = 0.35 and l = 4.5 nm

**Check.** Majdoub et al., Eq. (13) [C-003], gives C_d = ε0(1+η)/(2L) · [1 + (kηl/L) tanh(L/l)] / [1 + (ηl/L) tanh(L/l)], where 2L is the film thickness. Eq. (4) of the paper has t where [C-003] has L, so if t is the total thickness its l is twice the source's (l = 4.5 nm here would be 2.25 nm in the source's convention), or Eq. (4) is mistyped; the convention is not stated (Q-7). [C-003] derives the model for a cubic centrosymmetric dielectric (SrTiO3) between identical electrodes and finds l = 0.15 nm and k = 0.3 for SrTiO3/SrRuO3; the paper's l is 15–30 times larger, with no argument for that size, and its k = 0.35 is close to the source's 0.3 for a different electrode. Fig. 3d shows the black (Eq. 4, two parameters) and blue (Eq. 3, one parameter) curves almost on top of each other through the same 11 points, so the second fit adds no evidence for a flexoelectric origin. No uncertainties on k and l. The values are what the curve gives, not measured flexoelectric properties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (4), Fig. 3d, p. 6; C-003
- **Would settle it:** parameter uncertainties, the convention for t and l, and a statement of whether l = 4.5 nm is physically expected for LaOBr.
- **Summary:** k and l are two-parameter fit values to the same data; convention and physical meaning are not established.

### D-07: ε_eff stays above ε_hBN

**Check.** The smallest ε_eff in Fig. 3c is 5.9, against hBN 3.3–3.8 (static out-of-plane, calculated [C-005]) or the paper's 2–4. The ratio is 1.5 against 4, 1.6 against 3.76 and 1.8 against 3.29. The statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All 11 ε_eff values lie at or above 5.9, above any quoted hBN value.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (D-04 changed from Partially Supported/Major in Phase 7)
- Claims that other groups depend on: D-02, D-03, D-05
- Registry changes made in this phase: none
