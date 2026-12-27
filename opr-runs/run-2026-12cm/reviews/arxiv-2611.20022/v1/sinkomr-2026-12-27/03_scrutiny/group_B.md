# Scrutiny, group B: Diffraction under hydrogen load

### B-01: Model fits the loaded data

**Claim (verbatim).** "The model happens to be accurate enough to permit proper fits of the ND measurements under increasing loads of molecular hydrogen at 50 K and 77 K" (§1 and §3.2, p.2, p.7)

**Assessment.** Fig. 3 shows the fits follow the main peak, with systematic departures in the shoulder (0.4–0.6 Å⁻¹), largest at 50 K; the paper itself says the fits are less good. Eq. 12 has carbon scattering plus Porod, exponential and constant terms only. Adsorbed H2 has a coherent length of about −7.5 fm per molecule against +6.65 fm per C atom, so interstitial H2 at 1–3 wt% changes the coherent amplitude at the peak by roughly 13–35 % (my calculation, Topic 2). A good-looking fit of a model missing such a term does not validate the parameters it returns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 12, Fig. 3; C-002
- **Would settle it:** Refit with an adsorbate density term, or use D2/H2 contrast, and report residuals.
- **Summary:** Curves follow the data roughly, but the model omits adsorbed H2 and shows systematic misfit.

### B-02: Peak weakening from inelasticity

**Claim (verbatim).** "the strong inelastic effect makes the peak less and less pronounced with increasing load, overcoming the contrast enhancement expected from the negative value of the hydrogen neutron scattering length." (§3.2, p.7)

**Assessment.** Inelastic background certainly grows with hydrogen content. But the expected sign of the coherent effect depends on where the H2 sits. In my calculation on the paper's own bundle geometry, H2 (negative scattering length) at interstitial sites lowers the peak (4.0 to 3.0 at 1 wt% and 2.25 at 2 wt%, arbitrary units, lattice fixed), because the carbon amplitude at the (10) reflection is negative and the interstitial H2 term is positive. So 'contrast enhancement' is not a given, and the reduced contrast may be partly coherent. The attribution needs a caveat only: the paper draws the expansion from model fits (Fig. 4), not from the peak height, and says itself that the inelastic effect hinders reading the expansion from the peak (§3.2, p.7). The effect of the missing term on the fitted gap is rated under B-01 and B-04.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2, Eq. 12; calculation in 05_methods.md
- **Would settle it:** Contrast variation (H2 against D2) at matched loads.
- **Summary:** Coherent H2 between the tubes can itself weaken the peak; the two effects were not separated.

### B-03: Ortho–para conversion

**Claim (verbatim).** "the high of the peak eventually decreases with increasing load. This is evidence of partial conversion from ortho to para H2" (§3.2, p.7)

**Assessment.** No ortho or para fraction is measured, no time dependence is shown, and the 77 K data are not used as a comparison. Coherent interstitial H2 (claim B-02), a changed irradiated composition, or a changed background split can each lower the peak. Ortho–para conversion mainly changes the incoherent and inelastic cross-section, so calling it an overall factor on I(Q) needs a derivation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2, Fig. 3
- **Would settle it:** Time-resolved total cross-section at fixed load, or inelastic rotor-line intensities.
- **Summary:** A lower peak at 50 K does not identify ortho–para conversion.

### B-04: Bundles expand with load

**Claim (verbatim).** "An expansion of the bundle structure with increasing hydrogen load was found." (abstract; §3.2, p.7)

**Assessment.** Fig. 4 shows the fitted g rising smoothly on both ramps: by about 0.2 Å at 77 K and 0.4 Å at 50 K, several error bars at 50 K, with adsorption and desorption agreeing. That is a clear load-dependent change in the fit parameter. Whether it is lattice expansion rests on a model without adsorbed H2. My calculation with the lattice fixed (05_methods.md) finds that a carbon-only fit returns a g that is too small if H2 sits in interstitials or outside the bundle, and too large (+0.2 to +0.4 Å at 1–2 wt%) if it sits inside the tubes. Under the paper's own picture (interstitials) the omission would not create a false expansion, but then the value of g is not reliable; if the tubes are partly open, it could create the whole effect. Argon-isotope work on nanotube bundles found an apparent expansion produced by adsorbate position alone [C-002], and a diffraction study of H2 and other gases on single-wall bundles saw no significant dilation [C-003]; theory predicts that dilation is possible [C-004]. The paper also states that the raw peak position is dominated by the inelastic background (p.7). Narrower statement established: a carbon-only fit needs a larger gap at higher load.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 12, Fig. 4, §3.2; C-002, C-003
- **Would settle it:** D2/H2 contrast measurement or a fit including adsorbate density at interstitial, groove and intratube sites; plus a non-adsorbing pressure control.
- **Summary:** The fitted gap rises with load, but the model omits H2, whose position can shift g by as much as the reported change.

### B-05: Size of the expansion

**Claim (verbatim).** "the structure is flexible enough to expand up to ∼ 7 % at 77 K, and up to ∼ 10 % at 50K." (§3.2, p.7)

**Assessment.** From Fig. 4, Δg ≈ 0.23 Å at 77 K and 0.38 Å at 50 K, that is 7 % and 12 % of g = 3.07 Å. The centre-to-centre spacing is 2(9.65+0.9)+3.07 = 24.17 Å, so the structure expands by about 1.0 % and 1.6 %. The sentence says the structure expands by 7–10 %. The paper's preceding paragraph is about the gap, so read as gap growth the figures follow from Fig. 4 (§3.2, p.7); as an expansion of the structure they do not. The quoted ±0.02–0.12 Å are fit errors only and exclude the omitted-H2 term and the background choice (B-04), so the size is not established. Narrower statement established: in a carbon-only fit the gap grows by about 7 % at 77 K and 11–13 % at 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Table 1, Fig. 4; calculation
- **Would settle it:** Quote Δd/d, and give a systematic uncertainty on g.
- **Summary:** The percentages refer to the gap g; the tube spacing changes by about 1–1.6 %, and g itself has an unquantified model bias.

### B-06: 77 K trend and saturation value

**Claim (verbatim).** "At 77 K the expansion shows initially a linear trend but eventually saturates to ∼ 3.1 Å at ∼ 3 MPa." (§3.2, p.7)

**Assessment.** Read from a 300 dpi crop (±0.01 Å), the 77 K values above 2.7 MPa are 3.23–3.31 Å. 3.1 Å is below every loaded point, and would contradict the 7 % quoted in the same section. With only the zero-load point below 1.3 MPa, the initial shape is not observed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Correct the value; add low-pressure points.
- **Summary:** Fig. 4 saturates near 3.25–3.30 Å, and has no points between 0 and 1.3 MPa to show a linear onset.

### B-07: Saturation means interstitials are full

**Claim (verbatim).** "Saturation in the gap growing is indicative of completion of the adsorption in all the accesible bundle interstitials (at around 3 MPa)." (§3.2, p.7)

**Assessment.** The paper states it could not measure uptake during the diffraction runs (p.2). At 50 K the values from 2.3 to 4.2 MPa carry errors of 0.06–0.12 Å, compatible with a plateau or continued slow rise. A structural plateau can also occur while adsorption continues on outer sites or because inter-tube cohesion stiffens.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, Fig. 4
- **Would settle it:** Uptake isotherm measured on the same sachet together with g.
- **Summary:** No concurrent uptake was measured, and the scatter does not fix a saturation point.

### B-08: Residual hydrogen offsets the 50 K run

**Claim (verbatim).** "probably there were some initial residual H2 load in the 50 K measurements inducing a small vertical offset" (§3.2, p.7)

**Assessment.** The mechanism is plausible given vacuum-only desorption. No zero-load diffraction pattern before the 50 K ramp is shown; the zero points in both panels of Fig. 4 appear identical, so the offset cannot be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §3.2, Fig. 4
- **Would settle it:** Show the pattern measured just before the 50 K ramp.
- **Summary:** Stated as probable, with no measurement of the residual.

### B-09: Structural hysteresis not resolvable

**Check.** Fig. 4 shows the two branches agree within their error bars at both temperatures, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Adsorption and desorption points overlap within errors.

### B-10: Interstitials are the main adsorption regions

**Claim (verbatim).** "An expansion of the bundle with increasing H2 load has been revealed, blatantly showing the interstitials among nanotubes forming a bundle as the main adsorption regions." (§4, p.10)

**Assessment.** The diffraction model contains no H2 positions, so it cannot apportion uptake among interstitials, grooves, outer surface and tube interiors. Gap expansion would indicate that some H2 enters between tubes, not that most does. The authors' earlier abstract reports diffraction and quasielastic data consistent with interstitial confinement [C-001], which is independent support for occupancy of interstitials. Single-wall bundle work assigns first adsorption to grooves and wide channels [C-003].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 12, Fig. 4; C-001, C-003
- **Would settle it:** Site occupancies from contrast-variation diffraction.
- **Summary:** A fitted gap increase is compatible with interstitial uptake but does not show it is the main site.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
