# Phase 3: Group E, magnetotransport

### E-01: AHE onset near 400 K

**Claim (verbatim).** "magnetic field-induced AHE in YbMnBi2 also becomes visible below ~400 K" (Discussion, p. 16)

**Internal evidence.** |ρ_AHE| is about 5 μΩ cm at 400 K, the highest temperature measured, 60% of its maximum of 8.2 at 320 K (Fig. 1f). The AHE is indeed visible below 400 K and falls from 320 to 400 K, but no onset is observed.

**Literature.** None needed.

**Alternatives.** The AHE continues well above 400 K.

**Standard practice.** Measure above the claimed onset (P-3).

**Strongest reading.** A large AHE is present at 400 K and falls between 320 and 400 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, 1f
- **Would settle it:** Hall data from 400 to 450 K or higher.
- **Summary:** No data exist above 400 K, where the AHE is still large, so an onset near 400 K is not shown.

### E-02: CaMnBi2 AHE ten times smaller

**Claim (verbatim).** "the values of AHE in CaMnBi2 determined from our AHE measurements are one order of magnitude smaller than those of YbMnBi2" (Introduction, p. 6)

**Internal evidence.** Resistivity ratios from Fig. 1f are 3.8 (60 K), about 5.5 (320 K) and 3.6 (400 K). Conductivities in Fig. 1g differ by roughly 10 or more.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Name the quantity compared (P-6).

**Strongest reading.** The AHE is 4–6 times smaller in resistivity and about an order of magnitude smaller in conductivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f, 1g
- **Would settle it:** State which quantity is compared.
- **Summary:** True for conductivity, not for resistivity.

### E-03: AHE absent in CaMnBi2

**Claim (verbatim).** "giving rise to AHE and anomalous Nernst effect (ANE) in YbMnBi2 that is absent in CaMnBi2 above 𝑻𝑵" (Abstract (AHE part))

**Internal evidence.** CaMnBi2 has |ρ_AHE| of about 1.4–1.8 μΩ cm between T_N and 400 K (Fig. 1f; Extended Data Fig. 3g,h), by the same extraction as for YbMnBi2. The text itself calls it "small but finite" (p. 17). This block judges the AHE part; the ANE part is E-04.

**Literature.** None needed.

**Alternatives.** A common AHE mechanism in both compounds, scaled by carrier properties.

**Standard practice.** Compare like quantities (P-6).

**Strongest reading.** The AHE above T_N is several times smaller in CaMnBi2, not absent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Extended Data Fig. 3g,h, p. 17
- **Would settle it:** Restate as smaller, with the ratio and its uncertainty.
- **Summary:** CaMnBi2 shows a finite AHE above T_N; it is smaller, not absent.

### E-04: anomalous Nernst effect

**Claim (verbatim).** "Our results, therefore, provide compelling evidence for dynamic SSC-induced AHE and ANE in the paramagnetic phase" (Abstract)

**Internal evidence.** The paper presents no Nernst signal for either compound. This block judges the ANE part of the sentence; the SSC attribution is G-03.

**Literature.** Pan et al. and Guo et al. report an anomalous Nernst effect in YbMnBi2 and attribute it to Berry curvature [C-002] or test Onsager relations [C-008]. Neither addresses SSC, and neither measures CaMnBi2.

**Alternatives.** Berry-curvature ANE as proposed in ref. 40.

**Standard practice.** Data or an explicit statement that ANE is taken from earlier work.

**Strongest reading.** An ANE in YbMnBi2 is known from earlier work.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1–7, no Nernst data; C-002; C-008
- **Would settle it:** Nernst measurements on both compounds above T_N, with a test that separates SSC from Berry curvature.
- **Summary:** No Nernst data and no test linking an ANE to spin chirality.

### E-05: Hall background subtraction

**Claim (verbatim).** "The anomalous Hall resistivity was extracted by subtracting the linear background at higher fields" (Methods, p. 22)

**Internal evidence.** Raw ρ_cb of YbMnBi2 at 260–380 K flattens at about ∓9–12 μΩ cm and stays there to 9 T (Extended Data Fig. 2d). Removing a high-field linear term would leave a saturated anomalous value. Instead Fig. 1c returns to about zero by 7–9 T at every temperature. At 400 K, raw values of about −10 at 2.4 T and −19 at 9 T leave about −5 at 2.4 T and 0 at 9 T only if a line through the origin and the 9 T end point is subtracted. Extended Data Fig. 3 describes yet another step, a low-field extrapolation.

**Literature.** Standard AHE analysis separates R0 B from a saturating anomalous term [C-015].

**Alternatives.** An undisclosed non-linear background. None is described.

**Standard practice.** State one procedure with its field window and show each step (P-4, P-10).

**Strongest reading.** The low-field amplitudes in Fig. 1f are close to the raw step and intercepts; the high-field suppression in Fig. 1c,d is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d, Extended Data Fig. 2d, 3, p. 22
- **Would settle it:** Release ρ_cb(B) and the subtracted background for each temperature.
- **Summary:** Fig. 1c,d do not follow from the raw data by the stated subtraction.

### E-06: upturn is an AHE

**Claim (verbatim).** "a sharp low-field upturn is observed, which cannot be attributed to the ordinary Hall effect or a multi-band effect" (Extended Data Fig. 3 caption)

**Internal evidence.** No multiband fit or carrier analysis is shown. At high temperature the saturating step in YbMnBi2 is hard to produce with ordinary two-carrier behaviour, which is why the reading is plausible.

**Literature.** Ref. 85 excludes an ordinary contribution for SmMnBi2 with B along c, from its low mobility [C-007]; earlier work treats the YbMnBi2 signal as anomalous [C-002, C-008].

**Alternatives.** Two-carrier ordinary Hall effect, especially for the small CaMnBi2 signal and the low-temperature upturn.

**Standard practice.** A two-band fit of ρ_cb and ρ_bb together (P-10).

**Strongest reading.** An anomalous component is likely in YbMnBi2; the exclusion of multiband effects is borrowed, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 2, 3; C-007
- **Would settle it:** Two-band fits, or a Hall mobility estimate for these crystals.
- **Summary:** Plausible for YbMnBi2, but the exclusion rests on another compound.

### E-07: intrinsic regime

**Claim (verbatim).** "AHE in YbMnBi2 is in the middle of the intrinsic regime with a similar magnitude as the cubic MnSi" (Discussion, p. 16)

**Internal evidence.** Fig. 1g plots σ_AHE of about 16–250 against σ_xx of about 1.3–8×10⁴ Ω⁻¹cm⁻¹. The Hall plane is bc, with ρ_cc some 30 times ρ_bb at 300 K, so using the in-plane conductivity places the points higher in σ_xx than a geometric mean (about 3×10³) would.

**Literature.** The regime boundaries are those of Nagaosa et al. [C-015].

**Alternatives.** With a geometric-mean conductivity the 300 K points lie near the boundary of the dirty regime.

**Standard practice.** State which σ_xx is used for an anisotropic crystal (P-2).

**Strongest reading.** Magnitude comparable to MnSi; regime assignment depends on the σ_xx chosen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Extended Data Fig. 2; C-015
- **Would settle it:** Plot against sqrt(σ_bb σ_cc) and say so.
- **Summary:** Regime assignment depends on an unstated choice of conductivity.

### E-08: origin of CaMnBi2 AHE

**Claim (verbatim).** "must have a different origin from that of YbMnBi2, most likely from the T-symmetry-breaking by the applied magnetic field" (Discussion, p. 17)

**Internal evidence.** No analysis separates the two compounds' mechanisms; both follow similar temperature dependence in scale-independent terms up to about 260 K.

**Literature.** Any AHE needs broken time reversal, which the field supplies in both compounds.

**Alternatives.** The same mechanism in both, with different band filling, moment polarization or scattering.

**Standard practice.** A scaling analysis for each (P-3).

**Strongest reading.** The origin of the CaMnBi2 AHE is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Scaling of σ_AHE with σ_xx and with magnetization for both compounds.
- **Summary:** "Different origin" is asserted without a test.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
