# Group E: Hall effect

Re-read: Sec. II (Eq. 1, four-segment protocol), Sec. III.C pp. 8–9, Fig. 6 (rendered at 250 dpi), Fig. 7(c), Table III.

Reading of Fig. 6(a–c), ρyx (I ∥ a, B ∥ c): at 100, 200 and 300 K the slope is negative in all three crystals. At 1.8 and 10 K, Sb flux (a) and CVT (c) have a negative slope at low field and a positive slope above about 3–5 T, ending positive (CVT, +0.45 µΩ cm at 9 T) or near zero (Sb flux) at 9 T. In Bi flux (b, the FIB device), the 1.8 K and 10 K curves have a positive slope over the whole field range (about +0.45 µΩ cm at 9 T), and the 50 K curve is close to zero. Fig. 6(d–f), ρxz (I ∥ c, B ∥ b): positive slope at all temperatures in all three.

### E-01: Pronounced nonlinear ρyx below ~200 K in all three

**Claim (verbatim).** "For all three growth methods, ρyx exhibits a pronounced nonlinear field dependence below approximately 200 K, consistent with multicarrier transport." (Sec. III.C, p. 8)

**Internal evidence.** Sb flux and CVT: strongly nonlinear at 1.8–50 K, with slope sign changes (Fig. 6(a, c)). Bi flux: the 1.8 and 10 K curves are close to linear with slight curvature; 50 K is nearly flat; 100–200 K show mild curvature (Fig. 6(b)). The paper itself says Bi flux shows "the weakest" nonlinearity (E-03).

**Literature.** Nonlinear ρyx at low temperature from multiple carriers is reported in [29] (slope sign change at 10 K) and [31] [C-003, C-001].

**Alternatives.** An anomalous Hall contribution is excluded by symmetry for moments along c, as argued in [29] and [31] [C-003, C-001]; the paper does not discuss it.

**Standard practice.** Quantifying nonlinearity (e.g. low- and high-field slopes) would make the comparison testable (P-14); optional.

**Strongest reading.** ρyx is pronouncedly nonlinear below ~100 K in the Sb-flux and CVT crystals; in the Bi-flux device it is only weakly nonlinear.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a–c); paper: Sec. III.C p. 8 ("Bi-flux-grown samples showing the weakest")
- **Would settle it:** Low- and high-field Hall slopes, or multicarrier fits, for each crystal and temperature.

### E-02: ρxz predominantly linear and positive

**Check.** Fig. 6(d–f): positive slope at all temperatures; mostly linear, with visible sublinear curvature for Bi flux at 1.8–50 K. Table III gives positive n_H for ρxz in all three. "Predominantly linear" is fair for these crystals. The second Sb-flux crystal (Fig. 7(c)) has a strongly nonlinear ρxz at 1.8 K with a flat, near-zero low-field region, so the statement holds for the main crystals only. [29] also finds positive ρxz [C-003].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Nonlinearity ranking

**Check.** Visually, the CVT curves at 1.8–10 K show the largest relative departure from linearity (a full sign change of ρyx at high field), Sb flux a similar but noisier one, and Bi flux the smallest. The ranking is qualitative and not quantified (P-14); as a visual description it matches Fig. 6.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Effective Hall densities at 300 K

**Check.** Recomputed from Fig. 6 at 300 K using n = B/(e ρ) at 9 T: Sb flux ρyx ≈ −0.42 µΩ cm → |n| = 9 / (1.602e-19 × 0.42e-8) m^-3 = 1.34 × 10^22 cm^-3 (Table III 1.330); CVT ρyx ≈ −0.32 → 1.76 × 10^22 (1.783); Sb flux ρxz ≈ +0.40 → 1.40 × 10^22 (1.344); Bi flux ρxz ≈ +0.55 → 1.02 × 10^22 (1.032). Agreement within reading accuracy. The paper correctly calls these effective single-band values (P-30). No uncertainty or fit range is given (P-12, P-16); thickness errors enter n_H directly, so the CVT ρyx value (−1.783) is not shown to differ significantly from the others.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: Configuration-dependent Hall response with opposite polarities

**Claim (verbatim).** "Hall measurements reveal a pronounced dependence on the field-current configuration, including nonlinear field dependence and opposite Hall polarities for different crystallographic orientations." (Abstract)

**Internal evidence.** Fig. 6 and Table III: at 100–300 K ρyx is negative-sloped and ρxz positive-sloped in every crystal; at low temperature ρyx is nonlinear in at least the Sb-flux and CVT crystals while ρxz stays nearly linear. The abstract sentence does not say "at all temperatures" or "in every crystal", and as written it is shown.

**Literature.** Agrees with [31], which reports holes dominating along c and electrons in the ab plane in CVT crystals [C-001], and with [29] [C-003].

**Alternatives.** Contact misalignment: removed by antisymmetrization (Eq. 1), with four sweep segments. An anomalous Hall contribution: excluded by symmetry in [29], [31].

**Standard practice.** Raw transverse signals are not shown (P-29); optional given antisymmetrization.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, Table III; C-001; C-003

### E-06: Directional Hall response reproduced across all three growth methods

**Claim (verbatim).** "Nevertheless, the characteristic directional Hall response is reproduced across all three growth methods, despite differences in residual resistivity and magnetoresistance magnitude." (Sec. III.C, p. 9)

**Internal evidence.** At 100, 200 and 300 K, opposite polarities are reproduced in all three crystals (Fig. 6, Table III). The Conclusion extends this to "opposite Hall polarities for different field-current configurations and nonlinear field dependence at low temperatures". At 1.8 and 10 K that holds for the Sb-flux and CVT crystals in the low-field limit, but not for the Bi-flux device: its ρyx has a positive slope at all fields at 1.8 and 10 K (Fig. 6(b)), the same sign as ρxz (Fig. 6(e)), so the two configurations do not have opposite polarities there, and its nonlinearity is weak (E-01). The text does not mention this sign change of the Bi-flux in-plane Hall response.

**Literature.** In CVT crystals of [31] the low-field in-plane Hall coefficient stays negative at all temperatures, and 2 % hole doping removes the direction-dependent polarity [C-001]; so a sign change in one crystal is what a small change in carrier balance would produce.

**Alternatives.** The Bi-flux in-plane data come from the only FIB device (Ga implantation, Pt contacts), so a device-related effect cannot be separated from a growth effect. A single crystal per method is shown.

**Standard practice.** P-36: more than one crystal or device per method; a bulk in-plane Hall measurement on a Bi-flux crystal would separate device from growth.

**Strongest reading.** Opposite Hall polarities for the two configurations are reproduced in all three crystals at 100–300 K and in the Sb-flux and CVT crystals at all temperatures (low-field slope); in the Bi-flux device the in-plane low-temperature Hall response is hole-like.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(b, e), Table III; C-001
- **Would settle it:** Low-field Hall coefficients R_yxz and R_xzy versus temperature for every crystal, plus a bulk (non-FIB) Bi-flux in-plane Hall bar.

### E-07: Electron-like in plane, hole-like out of plane, as in [31]

**Check.** [31] states "Conduction is dominated by holes along the c-axis and by electrons in the ab-plane" [C-001], matching the paper's assignment and its 300 K data (Table III). The sign assignment is correctly attributed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-08: Hall polarity set by intrinsic electronic structure

**Claim (verbatim).** "This reproducibility suggests that the direction-dependent Hall polarity is primarily associated with the intrinsic anisotropic electronic structure of CrSb, whereas growth-dependent scattering influences the magnitude and detailed field dependence of the transport response." (Sec. III.C, p. 9)

**Internal evidence.** At 100–300 K the same polarity pattern appears in three crystals from three routes, with RRR from 2.6 to 6.7 (E-06, Table III), which favours an intrinsic origin at those temperatures. At 1.8–10 K the Bi-flux in-plane sign differs (E-06), so whatever distinguishes that crystal or device changes the sign, not only "the magnitude and detailed field dependence".

**Literature.** [31] reproduces the pattern in independently grown CVT crystals and explains it with DFT as a multicarrier effect of the band structure [C-001]; [29] sees the same signs in Sn-flux crystals [C-003]. These support an intrinsic origin. [31] also shows that small doping removes it [C-001].

**Alternatives.** For the high-temperature pattern, extrinsic causes are unlikely given five crystals from four routes in three laboratories (this paper, [29], [31]). For the low-temperature Bi-flux sign, a device effect or a defect-induced shift of the carrier balance; not tested.

**Standard practice.** P-8, P-9.

**Strongest reading.** At and above 100 K the direction-dependent Hall polarity is a robust, intrinsic property; at low temperature, sample-dependent scattering or doping can reverse the in-plane polarity.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b), Table III; C-001; C-003
- **Would settle it:** As for E-06, together with composition of the Bi-flux crystal.

### E-09: Hall more linear at higher temperature

**Check.** Fig. 6(a–c): curves at 200–300 K are close to linear, those at 1.8–50 K are not (except the weakly nonlinear Bi-flux device). As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-10: Mechanism attributed to goniopolar Fermi-surface topology

**Claim (verbatim).** "This behavior has been associated with the goniopolar topology of its Fermi surface, which gives rise to anisotropic, mobility-weighted contributions from electron- and hole-like carriers." (Sec. III.C, p. 9)

**Internal evidence.** The paper presents no calculation of its own; the sentence reports [31].

**Literature.** [31] distinguishes "goniopolarity" (direction-dependent polarity from a single carrier type, as in NaSn2As2) from a multicarrier mechanism, and concludes that in CrSb "DDCP in CrSb arises from a multicarrier mechanism" [C-001]. The second half of the paper's sentence (mobility-weighted electron and hole contributions) matches [31]; the label "goniopolar" does not.

**Alternatives.** Not applicable.

**Standard practice.** Cite the mechanism as the source states it.

**Strongest reading.** [31] associates the behaviour with the Fermi surface through a multicarrier mechanism, not with goniopolarity.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Replace "goniopolar topology" with "multicarrier mechanism", as in [31].

## Group E summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-08 (F-01)
- Registry changes made in this phase: E-10 added (the mechanism sentence attached to E-07 was registered separately so the sign assignment and the mechanism label can be judged apart).
