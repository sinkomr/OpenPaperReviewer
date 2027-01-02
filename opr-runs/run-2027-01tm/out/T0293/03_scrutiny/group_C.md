# Phase 3: Group C, Polarized neutron reflectometry

### C-01: No in-plane remanence

**Claim (verbatim).** "both Ta (2 nm) and Mo (1 nm) buffers yield multilayers with zero in-plane remanance, demonstrated by a vanishing spin-asymmetry under a 10 mT field" (Sec. IV.B, p. 6, Fig. 7e,f,i)

**Internal evidence.** Fig. 7i shows the buffered spin asymmetries scattered about zero (within about ±0.03 at low Q) while the unbuffered one reaches ±0.15-0.2. The measurement is at 10 mT, not zero field.

**Literature.** None.

**Alternatives.** Small in-plane components below the noise, and depth-alternating ones, cannot be excluded.

**Standard practice.** The unbuffered film serves as a positive control (P-2).

**Strongest reading.** No resolvable in-plane magnetization at 10 mT in the buffered films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.B, p. 6, Fig. 7e,f,i
- **Summary:** Buffered spin asymmetry vanishes at 10 mT while the unbuffered control does not.

### C-02: Uniform anisotropy

**Claim (verbatim).** "We can conclude that magnetic anisotropy is uniform throughout the multilayer stack, which possesses full PMA." (Sec. IV.B, p. 6; Abstract; Conclusions)

**Internal evidence.** S Fig. 7 posteriors (an: larger means easier to magnetize in plane): Ta a1-a6 = 20.0, 11.8, 14.7, 11.4, 15.0, 12.2; Mo = 3.3, 3.9, 10.2, 9.9, 8.0, 14.3. For Mo the two bottom layers reach L(an × 0.7 T) ≈ 0.58-0.64 at 0.7 T against 0.82-0.90 for the others, a factor 4 spread in an. Fig. 7h nevertheless plots Mo HK,n nearly flat (0.65-1.0 T), and no rule converting an to HK,n is given that reproduces this. The top layer also loses a fitted fraction 0.48 (Ta). Data with magnetic contrast reach Q ≈ 0.11 Å⁻¹ (Fig. 7; noisier to about 0.2), while the 1.9 nm period has its Bragg peak at 0.33 Å⁻¹, so layer-by-layer values rest on the model's periodic structure. The supplement says the fit is 'weakly sensitive' to this scale and layers are likely 'not fully resolvable'; the main text does not carry this over.

**Literature.** None needed.

**Alternatives.** A stack-average model fits the buffered data with χ² ≈ 4 against about 3 for six layers (S Fig. 6). A graded or non-uniform profile is not excluded, and for Mo is preferred by the fit itself.

**Standard practice.** Layer values with posterior and model dependence, compared with the resolution (P-4, P-5).

**Strongest reading.** All layers of the buffered films are out of plane at low field (C-01); for Ta the inner layers are similar within the model. Uniformity is not shown for Mo.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7h; S Figs. 6, 7 and S p. 6, p. 10
- **Would settle it:** Tabulate an → HK,n with uncertainties and reconcile Mo with Fig. 7h; refit with a single common an and report the change in χ².
- **Summary:** The Mo fit itself has bottom layers far harder than the rest, and the data barely resolve individual layers.

### C-03: Buffer required

**Claim (verbatim).** "a buffer layer exceeding a critical thickness is required to obtain the desired uniform, perpendicular magnetic anisotropy in every magnetic layer" (Abstract)

**Internal evidence.** This block judges the necessity of a buffer for perpendicular anisotropy in every layer; uniformity is judged in C-02. Without a buffer the PNR shows a large remanent in-plane signal localized near the bottom (Fig. 7g,i) and magnetometry a reduced PMA fraction and HK (Fig. 5a,b). With buffers both recover.

**Literature.** Direct integration of TIs with perpendicular magnets is described as a challenge in [C-004] (abstract).

**Alternatives.** The no-buffer film has a Pt cap and fewer fields; that does not explain a depth-localized in-plane signal.

**Standard practice.** No-buffer control and thickness series are present (P-2).

**Strongest reading.** For this stack, some buffer is needed for all layers to be perpendicular.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** The unbuffered control has in-plane layers; buffered films do not.

### C-04: Layer Ms in the fit

**Claim (verbatim).** "In fitted ρM distributions at saturation where HK < Hext , all but the top-most layers can be shown to agree with the Ms values of CoB" (Sec. IV.B, p. 6, Fig. 6c)

**Internal evidence.** Fig. 6c shows peak heights near the CoB reference line (about 1.75e-6 Å⁻²). But peak heights of roughness-broadened 0.6 nm layers are not the layer Ms, and the fitted parameter ρM,s in S Fig. 7a is 2.85 (which with α would be 1.23 MA/m) for Ta, while for Mo its posterior is almost flat (1.85 +0.43/-0.62). The paper does not explain either.

**Literature.** The magnetic SLD conversion is about 2.316e-6 Å⁻² per tesla [C-010].

**Alternatives.** A fitted layer thinner than 0.6 nm could reconcile ρM,s with the moment; thicknesses are not tabulated.

**Standard practice.** Table of fitted thickness, ρM,s and integrated moment per layer (P-5).

**Strongest reading.** The integrated Ta moment at 700 mT agrees with SQUID (C-06).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6c; S Fig. 7; C-010
- **Would settle it:** Publish the fitted layer parameters (the repository identifier is 'TBD').
- **Summary:** Peak height is not Ms, and the fitted saturation SLD and thicknesses needed to check this are not given.

### C-05: Top-layer oxidation

**Claim (verbatim).** "Discrepancies in the top-most layer can be discounted as being due to the TI and are more likely the result of slight oxidation due to the thin cap" (Sec. IV.B, p. 6)

**Internal evidence.** The top layer is farthest from Bi2Se3, so a TI cause is implausible. 'Slight' does not match the fit: the Ta posterior gives an oxidation fraction of 0.48 ± 0.04 (labelled 'Ox %'), Mo 9.8 (apparently per cent). S p. 8 itself calls about 50 % 'large'.

**Literature.** None.

**Alternatives.** Cap removal or damage, or model compensation, as the supplement notes the parameter absorbs misfit.

**Standard practice.** Chemical evidence of the oxide.

**Strongest reading.** The top layer, not the bottom, carries the deficit; for Ta it is about half the layer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S Fig. 7a, S p. 8
- **Would settle it:** XPS or XAS depth profile of the Ru-capped films.
- **Summary:** Not a TI effect, but the fitted loss for Ta is about half the layer, not slight.

### C-06: PNR moment against SQUID

**Claim (verbatim).** "Integrated ρM distributions give an estimation for the dipole moment per unit area, which is shown to closely agree with values extracted from SQUID-VSM" (Sec. IV.B, p. 6, Fig. 7c-d)

**Internal evidence.** Read from Fig. 7c,d (axis units as plotted): Ta agrees at all fields within the bars. Mo agrees at 700 mT, but at 200 mT the neutron value is 1.25 ± 0.15 against about 1.55 on the SQUID in-plane curve, at 100 mT 0.75 against about 1.0, and at 50 mT 0.4 against about 0.57: 20-30 % low, outside the bars. This is the signature of bottom layers made too hard in the Mo fit (C-02). The axis is labelled µemu/cm² but values near 2 correspond to mA (1 mA = 100 µemu/cm²), given Fig. 5c.

**Literature.** None.

**Alternatives.** Different pieces of wafer or field history between SQUID and PNR; not stated.

**Standard practice.** An independent check should agree within uncertainty over the field range (P-5).

**Strongest reading.** Agreement for Ta, and for Mo only near saturation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7c-d
- **Would settle it:** Constrain the Mo fit to the SQUID in-plane curve and report the layer parameters.
- **Summary:** Ta agrees; Mo falls 20-30 % below SQUID at intermediate fields.

### C-07: Mean layer anisotropy

**Claim (verbatim).** "Likewise on the Mo (1.0 nm) buffer, this method slightly overestimates HK compared to the SQUID-VSM-derived value" (Sec. IV.B, p. 7)

**Internal evidence.** The mean of the Mo points in Fig. 7h is about 0.85 T against the 0.72 T SQUID value, as stated, with the 0.7 T field limit named as a caveat. The SQUID loops of Fig. 7d give only about 0.25 T by area (B-08), so "slightly" rests on the Fig. 5b value. How HK,n follows from an is not specified (see C-02).

**Literature.** None needed.

**Alternatives.** The two HK values may share a definition other than the stated one, which would keep the comparison like for like; the paper does not say.

**Standard practice.** One stated definition applied to both data sets. (P-5, P-8)

**Strongest reading.** The fitted layer average is close to the HK values the paper reports from SQUID-VSM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** B-09
- **Basis:** paper: Sec. IV.B, p. 7; Fig. 7d,h
- **Would settle it:** State how HK,n is computed from an, and compute the SQUID value the same way from the raw loops.
- **Summary:** The numbers compare as stated, but the SQUID value itself is not borne out by the loops.

### C-08: First layer loses PMA

**Claim (verbatim).** "This PMA is lost for the first magnetic layer if this buffer is omitted" (Conclusions, p. 9; Sec. IV.B, p. 7)

**Internal evidence.** Fig. 7g has its largest remanent peak at the bottom layer, Fig. 7h gives HK,1 ≈ 0, and S Fig. 8 gives a1 = 293, far above the other layers.

**Literature.** None needed.

**Alternatives.** Because layers are barely resolved (C-02), the assignment to exactly the first layer is model-dependent, but the signal is clearly at the bottom.

**Standard practice.** Unbuffered sample with PNR and magnetometry. (P-2, P-4)

**Strongest reading.** The claim as written; it does not say only the first layer (see C-09).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Conclusions, p. 9; Sec. IV.B, p. 7
- **Summary:** PNR places a large in-plane remanence at the bottom layer of the unbuffered film.

### C-09: Only one layer affected

**Claim (verbatim).** "this first interfacial layer acts as sufficient buffer material such that the following 5 layers form above with PMA." (Sec. IV.B, p. 7)

**Internal evidence.** For the unbuffered film Fig. 7h puts layer 3 at µ0HK ≈ 0.2 T (others 0.6-0.9 T), S Fig. 8 gives a3 = 58 ± 5 against 13-15 for layers 2, 4 and 5, and Fig. 7g shows a second large remanent peak at the third layer. HK,3 is still positive, which by the paper's definition (Sec. IV.A, Keff > 0) is an out-of-plane easy axis, so the five upper layers do have PMA, one of them much weakened. The text does not mention layer 3. Layer 6 (a6 = 5.1) also differs.

**Literature.** None needed.

**Alternatives.** The layer-3 softness may be a model artefact of weak depth resolution; if so, the same doubt applies to the single-layer attribution.

**Standard practice.** All fitted layers reported in the interpretation (P-4).

**Strongest reading.** In the fit only the bottom layer loses PMA, but the third is also much softer than its neighbours, so the bottom layer does not fully act as a buffer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7g-h; S Fig. 8
- **Would settle it:** Refit with layers 2-6 tied and compare χ²; if layer 3 is needed, explain it.
- **Summary:** All five upper layers keep positive anisotropy, but the third is strongly weakened and unmentioned.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
