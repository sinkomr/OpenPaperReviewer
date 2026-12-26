# Phase 3: Group E, magnetization and critical field

### E-01: Bulk superconductivity confirmed

**Claim (verbatim).** "Magnetization and AC susceptibility measurements from a tunnel diode resonator confirm the bulk nature of superconductivity" (Abstract, p.1)

**Internal evidence.** Fig. 8 (480 h sample, ZFC, 1 mT) departs from zero only near 9.2 ± 0.3 K and is still falling at 1.8 K. From 10 K to 14 K, where transport samples are superconducting, there is no visible diamagnetism (|4πχ| below about 0.02). The TDR crystal onsets at about 12 K (Fig. 9a) and its signal is normalized, so it gives no volume fraction. Both methods measure screening, which a continuous superconducting skin or network can produce around non-superconducting material; the sample also contains an LiNbO3 core. The methods name FC measurements but none are shown.

**Literature.** Nb superconducts at 9.25 K, and interstitial O lowers its Tc by about 0.9 K per atomic per cent [C-013], which would give a broad transition starting near 9 K. Li0.68NbO2 bulk superconductivity was supported by a specific-heat jump at 5 K [C-003].

**Alternatives.** (i) Shielding by a surface layer of impure Nb (B-02, A-07): matches the onset and is not excluded; hypothesis. (ii) LiNbO2 with a spread of Tc, where the 14 K part is filamentary and the bulk part is below 9 K. (iii) The Fig. 8 sample differs from the transport samples (its orientation is not stated; in Fig. 7c the 480 h samples reach zero resistance at 12.0-12.2 K and Z-cut samples have lower Tc). The TDR crystal's 12 K onset and persistence to 8 T argue that not all of its response is Nb.

**Standard practice.** Bulk superconductivity is usually shown by a heat-capacity anomaly or a sizeable field-cooled Meissner fraction with magnetic and resistive onsets that agree (P-8).

**Strongest reading.** The reduced samples screen magnetic field strongly at low temperature and superconduct somewhere up to 12-14 K. How much of the volume superconducts, and at what temperature, is not established. Rated Critical: screening alone does not give a narrower form of "bulk".

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 7, Fig. 9a
- **Would settle it:** Specific heat jump, or field-cooled Meissner fraction plus magnetization of ground powder, on the same sample whose resistance is measured, including a test that removes the surface layer.
- **Summary:** Only shielding is shown, and it starts near 9 K although resistance vanishes at 13 K.

### E-02: Volume fraction 77 %

**Claim (verbatim).** "with a superconducting volume fraction of ≈ 77%" (Abstract, p.1; Fig. 8)

**Internal evidence.** 4πχ = -0.77 at 1.8 K after demagnetization correction. N = 4ab/(4ab+3c(a+b)) with a, b, c = 2, 1.5, 0.185 mm gives 0.861, as stated. With N that large geometry matters: taking instead the whole 0.5 mm slab (N = 0.82) gives about 0.71-0.73, depending on how the correction is applied, which the paper does not state. The curve has not saturated.

**Literature.** The cuboid formula is that of Prozorov and Kogan [C-011].

**Alternatives.** Screening of non-superconducting interior by a superconducting shell would raise the number above the true fraction.

**Standard practice.** ZFC magnitude is conventionally called shielding fraction and is an upper bound on the superconducting fraction (standard practice, stated as judgement).

**Strongest reading.** The screening at 1.8 K equals about 70-77 % of ideal for the assumed geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Sec. 2.2; C-011
- **Would settle it:** FC Meissner fraction and specific heat; state uncertainties on N and volume.
- **Summary:** 0.77 is the zero-field-cooled shielding at 1.8 K, not a measured superconducting volume.

### E-03: Robust bulk Meissner effect

**Claim (verbatim).** "The SQUID measurements show the presence of a robust bulk Meissner effect in the superconducting samples." (Sec. 2.2, p.9)

**Internal evidence.** Fig. 8 and its caption say ZFC. The Meissner effect is flux expulsion on field cooling. Sec. 5.3 says FC measurements were taken, but none appear.

**Literature.** Not needed.

**Alternatives.** Screening currents in a shell.

**Standard practice.** P-8.

**Strongest reading.** A large diamagnetic screening signal below 9 K is observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Sec. 5.3
- **Would settle it:** Publish the FC curve named in the methods.
- **Summary:** Only a zero-field-cooled curve is shown; it measures screening, not flux expulsion.

### E-04: Proximity effect in non-reduced layers

**Claim (verbatim).** "Such behavior in χ suggests the presence of a proximity effect in the neighboring non-reduced layers." (Sec. 2.2, p.10, Fig. 9a)

**Internal evidence.** The zero-field curve turns down below about 3 K. The "neighboring non-reduced layers" are LiNbO3, which the paper calls insulating.

**Literature.** Prozorov et al. [C-010] attribute a similar downturn in MgB2 wires to proximity coupling to a surface Mg metal layer: a normal metal.

**Alternatives.** A second superconducting phase with low Tc, or weak links between grains becoming coherent.

**Standard practice.** P-5.

**Strongest reading.** There is extra screening below about 3 K whose origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a; C-010
- **Would settle it:** TDR on a crystal with the unreduced core removed.
- **Summary:** The non-reduced LiNbO3 is an insulator, unlike the normal metal in the cited case.

### E-05: Hc2(0) = 25.92 T

**Claim (verbatim).** "The solid orange line in is the fitted field response according to an approximate Helfand-Werthamer equation, yielding a Hc2(0) of 25.92 T." (Sec. 2.2, p.9; Fig. 9b; abstract "approaching 26 T")

**Internal evidence.** Data reach 9 T at t = 0.74; the value at t = 0 is nearly three times higher. The formula reproduces WHH-like slope scaling: Hc2(0) = 0.71 Tc |dHc2/dT|. No uncertainty or Tc criterion is given.

**Literature.** Prozorov and Kogan's interpolation is for the orbital field of an isotropic superconductor without magnetic pair breaking [C-009]. Werthamer et al. include Pauli paramagnetism, which limits Hc2, and spin-orbit scattering, which counteracts it [C-014, abstract].

**Alternatives.** Calculation (not in the paper): Pauli limit Hp ≈ 1.86 T/K × 14.4 K ≈ 27 T; with the Maki form Hc2 = Horb/√(1+α²), α = √2 Horb/Hp ≈ 1.37, Hc2(0) ≈ 15 T. This assumes weak coupling, g = 2 and no spin-orbit scattering; spin-orbit scattering would move it back toward 26 T.

**Standard practice.** State the model as an extrapolation and check the paramagnetic limit (P-12) [C-014].

**Strongest reading.** Hc2 exceeds 9 T near 0.74 Tc; an orbital estimate of the zero-temperature value is about 26 T, and the true value may be lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b; C-009; C-014
- **Would settle it:** Measurements to high (pulsed) field at low temperature.
- **Summary:** 26 T is an orbital-only extrapolation from fields up to 9 T; paramagnetic limiting is not considered.

### E-06: TDR Hc2 agrees with transport

**Check.** 24.28 and 25.92 T differ by 6 %. This is agreement under one shared model on different samples; it does not test the model (see E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9b
- **Summary:** The same model gives 24.3 and 25.9 T on two data sets.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
