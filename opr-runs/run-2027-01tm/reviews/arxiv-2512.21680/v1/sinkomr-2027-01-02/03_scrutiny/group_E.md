# Group E: oscillations, anomalous Hall effect, Weyl character

### E-01: SdH oscillations in the FM state

**Check.** Fig. 7a shows oscillations above about 8 T in all eleven samples. The window holds only about two to three periods (Source Data [C-001]).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Oscillations are visible.

### E-02: F_S falls with density on both sides

**Claim (verbatim).** "FS decreases as carrier density declines on both electron and hole-doped sides." (p. 10)

**Internal evidence.** Electrons (11 points, Fig. 7c): F rises with |n| (r = 0.88). Holes (6 points): 45, 52, 38, 56, 57, 51 T at n = 1.21, 1.17, 1.62, 1.8, 1.92, 2.68×10^19, no trend (r = 0.28). The FFT spectra in the Source Data [C-001] are sampled every 16-37 T, and at n = 16.2×10^18 the spectrum peaks at 27 T while Fig. 7c has 38 T.

**Standard practice.** Padded FFT or LK fits with uncertainties (P-22).

**Strongest reading.** F rises with density on the electron side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; C-001
- **Would settle it:** Higher-field oscillations with uncertainties on F.
- **Summary:** The hole-side data show no trend.

### E-03: Fermi-surface anisotropy shows a type-II cone

**Claim (verbatim).** "This pronounced difference in Fermi surface anisotropy between conduction and valence bands is fully consistent with the characteristic tilted Weyl cone dispersion of a type-Ⅱ Weyl semimetal." (p. 10)

**Internal evidence.** Eqs. 3-5 with ka = kb = 0.107 kc for holes. At n = 2.68×10^19 cm^-3: kc = (3π²n/γ²)^(1/3) = 0.41 Å^-1. The zone boundary along Γ-Z is 3π/c = 0.23 Å^-1 (c = 40.93 Å, Supplementary Fig. 6 [C-001]). The pocket would not fit in the zone. With two such pockets kc is 0.33 Å^-1, still outside; at n = 1.2×10^19, 0.31 Å^-1. The electron fit (kc = 0.13 Å^-1 at 10^19) does fit. The hole data have no n^(2/3) trend (E-02). Spin degeneracy 2 is also assumed for a spin-split FM band; with degeneracy 1 and one pocket kc grows further.

**Alternatives.** Several pockets, a non-ellipsoidal or open surface, or n from single-band Hall analysis being wrong. Ellipsoid elongation is also not the same thing as cone tilt. A real difference in anisotropy between the bands, which the paper also takes from earlier high-field work, is not excluded by this failure.

**Strongest reading.** A one-parameter description of the electron pocket; no valid hole-pocket shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 3-5, Fig. 7c; C-001
- **Would settle it:** Angle-dependent oscillations giving the hole-pocket dimensions.
- **Summary:** The fitted hole ellipsoid is longer than the Brillouin zone, so the fit cannot show a tilted cone.

### E-04: m* = 0.06 m0

**Check.** Refitting the inset amplitudes (Source Data [C-001]) with B ≈ 9.5-10 T gives 0.067-0.07 m0, close to 0.06. No uncertainty; other samples give 0.09-0.15 m0 (Supplementary Note 12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The value is about reproduced for that sample.

### E-05: AHE of opposite sign for n and p

**Claim (verbatim).** "a pronounced anomalous Hall effect near charge neutrality, with opposite signs for n- and p-type samples" (Abstract)

**Internal evidence.** Fig. 7e, g: ρAHE and ΘAHE negative for four electron samples and positive for four hole samples, with |Θ| up to 0.23-0.34 at 1.6-3.9×10^18. Fig. 7f shows the opposite signs to 7e although σAHE is defined as ρAHE/(ρxx² + ρyx²), which preserves sign; the convention or the definition needs correcting.

**Literature.** Ref. 7 reports the same sign change in this system [C-005].

**Alternatives.** Residual two-band curvature in the subtraction affects size more than sign for the dilute samples. The weak sample at −2.1×10^18 is treated in E-06.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sign difference is in the data and agrees with earlier work.

### E-06: |ΘAHE| grows towards neutrality and flips abruptly

**Claim (verbatim).** "the absolute value of ΘAHE increases with decreasing carrier density for both electrons and holes within a moderate doping range, and abruptly reverses its sign as the Fermi level crosses the CNP." (p. 11)

**Internal evidence.** Fig. 7g shows eight points and a smooth guide line through zero. The Source Data for Fig. 7e and f [C-001] contain a ninth sample, n = −2.1×10^18 cm^-3, the electron sample closest to neutrality. It is not in Fig. 7e, f or g. Its ρAHE at 10 T is −0.09 mΩ·cm (−0.04 to −0.12 between 2 and 12 T), against −0.67 at −3.18×10^18 and +0.73 at +1.63×10^18; its σAHE is 7 S/cm against 61 and 25 in magnitude. With it, |AHE| falls sharply on the electron side as neutrality is approached. The paper gives no reason for leaving it out. The same crystal density is used for Fig. 7d.

**Alternatives.** The paper says "within a moderate doping range", and an AHE that changes sign must weaken close to the crossing, as the heartbeat-shaped curve of ref. 7 does [C-005]. But this sample (|n| = 2.1×10^18) lies inside the plotted range, between −3.2×10^18 and +1.6×10^18, and the paper states no range or exclusion rule. It could also be inhomogeneous or its subtraction could fail. It is the sample used for Fig. 7d. The "33.6 %" value is at −3.18×10^18, not the closest sample to neutrality.

**Standard practice.** All measured samples shown, or exclusion rules stated (P-16).

**Strongest reading.** The AHE has opposite signs on the two sides and is larger at a few 10^18 than at 10-20×10^18; the behaviour closer to neutrality is not a monotonic rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 7g
- **Would settle it:** Fig. 7g with all samples, each with ρxx, ρyx and a stated reason for any exclusion.
- **Summary:** A measured near-neutrality sample with a weak AHE is absent from the figure and breaks the trend.

### E-07: Sign reversal as the type-II criterion

**Claim (verbatim).** "The sign reversal of the Berry-curvature-induced term in σAHE … serves as the key criterion distinguishing type-Ⅱ from type-Ⅰ Weyl semimetals" (p. 11)

**Literature.** Burkov: for untilted nodes near E_F the intrinsic AHE is set by node separation alone [C-003]. Zyuzin and Tiwari: for tilted cones the conductivity is not universal and can change sign with the tilt parameters [C-004]. Ref. 7 takes a rapid, singular change with doping as the type-II signature, states that an untilted type-I cone gives no E_F dependence, and names skew scattering as a contribution [C-005]. None makes sign reversal of a measured total σAHE a sufficient test.

**Alternatives.** Extrinsic skew scattering, and trivial bands, can reverse sign with carrier type. No σAHE-σxx scaling separates them (P-23).

**Strongest reading.** Strong dependence of the AHE on E_F is expected for tilted cones and not for ideal untilted ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005
- **Would settle it:** Separation of intrinsic and extrinsic terms compared with a calculated σAHE(E_F).
- **Summary:** E_F dependence is expected, but a measured sign change alone does not identify type II.

### E-08: SdH and AHE confirm type-II Weyl

**Claim (verbatim).** "The emergence of strong Shubnikov-de Haas oscillations … and a pronounced anomalous Hall effect near charge neutrality, with opposite signs for n- and p-type samples, confirms the type-Ⅱ Weyl semimetal nature." (Abstract)

**Internal evidence.** Oscillations (E-01) and opposite AHE signs (E-05) are shown. Neither is specific to a Weyl node: oscillations occur in any clean metal, and the two supporting analyses fail in part (E-03, E-06). No node, Fermi arc or chiral response is observed.

**Literature.** Ref. 7 already identified type-II Weyl behaviour in this system from oscillations, two-carrier Hall data and AHE [C-005]; ref. 8 reports FM Weyl transport signatures [C-006].

**Alternatives.** Extrinsic AHE with carrier-type-dependent sign (E-07). The two-carrier Hall signal at x = 0.20 would fit coexisting type-II pockets [C-005], but the paper analyses it above TN, not in the FM state.

**Strongest reading.** The data are consistent with the type-II Weyl state established in earlier work and calculations; they do not by themselves confirm it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Fig. 7; C-005; C-006
- **Would settle it:** Angle-dependent high-field oscillations and intrinsic AHE compared with calculation.
- **Summary:** Consistent with, not confirmation of, a type-II Weyl state.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: none
