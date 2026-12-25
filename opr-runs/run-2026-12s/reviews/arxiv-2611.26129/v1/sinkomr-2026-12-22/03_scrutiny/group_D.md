# Group D: Frequency-domain thermoreflectance

### D-01: Au/sapphire reference value

**Check.** 27.2 MW/m2/K lies between literature values such as 20.8 [C-010]. The fit and its repeatability are in S16. The stated range up to 65 is too wide for agreement with it to test the set-up.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, p. 15
- **Summary:** Value is of the expected order for Au on sapphire; the fit itself is in S16.

### D-02: Single-parameter model and its sensitivity

**Claim (verbatim).** "to minimise uncertainty in the fitted Geff, 𝑘out_1 and 𝑘out_2were c onstrained u sing r eported r eference values for the Au transducer and sapphire substrate" (Sec. 2.4, p. 13; Fig. 4c,d)

**Internal evidence.** Sec. 2.4 fixes kout_1 and kout_2 and fits Geff alone, and Fig. 4d labels 'fit ranges' for kout_2 and kout_1; the text explains these as regions of sensitivity, with Geff taken from the middle range (p. 13). Fig. 4c shows sensitivities to three parameters only. A reviewer estimate (isotropic Au/interface/sapphire model, assumed Au k = 200 W/m/K, C = 2.49 MJ/m3/K, sapphire k = 35, C = 3.07, spot 1/e2 radius 3 um, G = 14.5) gives at 10 MHz a phase sensitivity d(phase)/dln p of about +13 deg to G, -17 to Au thickness and -24 to Au heat capacity. Fig. 4c also shows kout_1 sensitivity above that of Geff at high frequency; the estimate gives a smaller one (about 7 vs 14 at 20 MHz). Spot sizes are not given in the main text.

**Literature.** Schmidt et al. describe sensitivity analysis as part of FDTR [C-015]; their abstract does not fix which parameters must be shown.

**Alternatives.** Errors in Au thickness, Au heat capacity or spot size move Geff; 2% in thickness alone would move it by about 2.6%, 5% in heat capacity by about 9%.

**Standard practice.** All fixed inputs should be listed with uncertainties and propagated (P-19, P-20). S14 may give the values.

**Authors' reply.** The full set of fixed parameters, including thickness and heat capacity, is said to be in Table S14 (Sec. 2.4, p. 13). Listing them does not propagate their uncertainty, and Fig. 4c shows no sensitivity to them.

**Strongest reading.** Geff has appreciable sensitivity in the 1-20 MHz range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; Fig. 4c,d; C-015
- **Would settle it:** S13-S14 with spot sizes, and Monte Carlo propagation including Au thickness and heat capacity.
- **Summary:** The sensitivity analysis omits Au thickness and heat capacity, which a model estimate finds as large as or larger than the Geff sensitivity.

### D-03: Monolayer cross-plane resistance negligible

**Claim (verbatim).** "Their inverse values corresponding to the thermal resistance are at least two magnitudes larger than the thermal conduction contribution." (Sec. 2.4, p. 13; Eq. 6)

**Internal evidence.** t/k = (0.6 to 0.8 nm)/(1 to 2 W/m/K) = 3e-10 to 8e-10 m2K/W; the text calls it 1e-10. Interface resistances for G = 1e6 to 5e7 are 2e-8 to 1e-6 m2K/W. The ratio is then 25 to 3300. The unit is printed as K m-2 W-1 instead of m2 K W-1.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** The monolayer term is at most a few per cent of the total.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Eq. 6
- **Would settle it:** State t and k with the ratio they give, and correct the unit.
- **Summary:** With the stated t and k the ratio is 25 to 3300, not at least 100; the term stays small.

### D-04: Raw phase shows same material trend

**Check.** At 20 MHz Fig. 4b reads MoS2 138.6, WS2 133.4, MoSe2 131.3, WSe2 131.2 degrees (+/-0.7), in the order of the fitted Geff; the two selenides are not separated. The size of the separations is taken up in D-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 13
- **Summary:** Phase ordering MoS2 > WS2 > WSe2 and MoSe2 matches the ordering of the fitted values.

### D-05: FDTR effective TBC values

**Claim (verbatim).** "14.5 ± 1.1 MW m⁻² K⁻¹ for MoS₂, 12.7 ± 0.3 MW m⁻² K⁻¹ for WS₂, 11.5 ± 1.3 MW m⁻² K⁻¹ for WSe₂, and 9.8 ± 1.3 MW m⁻² K⁻¹ for MoSe₂" (Sec. 3.3, p. 16; Fig. 5)

**Internal evidence.** Fig. 5 bars, read at 600 dpi (+/-1%), are 15.0 (MoS2), 12.9 (WS2), 11.9 (WSe2), 10.25 (MoSe2), about 3-4% above the p. 16 values; p. 13 gives 14.4 and 10.8. The error bars are stated only as repeated-measurement averages; WS2 +/-0.3 is smaller than the reference's +/-0.9. Reviewer consistency test (Medium to Low confidence): inverting the Fig. 4b phase differences from the Au/sapphire reference with the model of D-02 (reference 27.2, spot radius 2 to 5 um, Au k 120-300) gives values that change with frequency: WS2 falls from 12-15 at 10 MHz to 7-10 at 40 MHz, and the selenides from 11-15 to 2-5. One frequency-independent Geff per sample with common other parameters does not reproduce these curves; a per-sample difference (Au thickness, spot, pad) or poor fits could. The test is weak evidence: with the reference G of 27.2 the model does not reproduce the bare Au/sapphire phase itself (about 149, 137 and 122 deg against 154, 144 and 131.5 at 10, 20 and 40 MHz), so only differences from the reference could be used. The MoS2 curve in Fig. 4d also lies about 3-5 deg above that in Fig. 4b at 20-40 MHz.

**Literature.** Wu et al. report Au/1L MoS2 conductance work [C-008]; the 19.89 value and its substrate could not be checked.

**Alternatives.** Pad-to-pad Au thickness or roughness differences, spot changes, Au-induced damage of the monolayer [C-006].

**Standard practice.** Fit overlays and residuals for every sample, and propagated uncertainties (P-20, P-21); they may be in S15-S16.

**Authors' reply.** The values are averages of repeated measurements (Sec. 3.3, p. 16), fits are in S15-S16, and the material ranking is to be read with caution (p. 17). Repeats do not include fixed-input uncertainty (D-02).

**Strongest reading.** Au/TMD/sapphire stacks conduct roughly half as well as the bare Au/sapphire reference, with Geff of order 10 MW/m2/K, MoS2 highest in the raw phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d; Fig. 5; Sec. 3.3; C-006
- **Would settle it:** Overlaid fits and residuals for all four materials and the reference, with Au thickness measured per pad.
- **Summary:** Effective values of order 10 are supported; material differences and error bars are not, and Fig. 5 and p. 13 give other numbers.

### D-06: Carriers from Au raise apparent TBC

**Claim (verbatim).** "These additional charge carriers may provide an extra channel for energy transfer, contributing to the larger apparent TBC values observed in metal/TMD/substrate stacks." (Sec. 3.3, p. 16)

**Internal evidence.** No electronic or interface-chemistry measurement is made.

**Literature.** Velicky et al. report that Au strongly modifies the MoS2 band structure [C-007]; that does not measure heat carried by electrons. Yalon et al. propose instead an internal resistance between optical and acoustic phonons for why direct heating gives lower TBC than metal-top heating [C-005].

**Alternatives.** Better contact from evaporation, damage-assisted coupling, or the phonon non-equilibrium above.

**Standard practice.** A test would vary the metal or insert a transferred transducer.

**Strongest reading.** It is a hypothesis worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, p. 16; C-007
- **Would settle it:** Compare evaporated and transferred transducers.
- **Summary:** No measurement tests carrier transport; the claim is hedged.

### D-07: No visible Au diffusion

**Check.** The images are in S17, which was not supplied. The paper itself says the cross sections sample a small area.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, p. 16
- **Would settle it:** S17 images.
- **Summary:** TEM images are only in S17; the paper notes the limited area.

### D-08: Metal deposition leaves no strain (ref. 73)

**Claim (verbatim).** "On the contrary to previous reports the authors did not observe any strain in the metal covered MoS2." (Sec. 3.3, p. 16)

**Internal evidence.** The paper also says strain does not appear with thicker films; that part was not checked in the source.

**Literature.** Schauble et al.: thin metals do not significantly strain MoS2 (XRD), and Ag, Au and Ni deposition damages it, with E' width rising from below 3 to above 6 cm-1 [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** No significant strain was found in that study, on CVD MoS2 with thin films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3, p. 16; C-006
- **Would settle it:** State the reported Au damage and test for it on the FDTR flakes.
- **Summary:** The source reports no significant strain but also Au-induced damage to MoS2, which is omitted.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
