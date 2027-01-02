# Phase 3: Group D, Magnetoresistance and Hall effect

### D-01: RhGe magnetoresistance size

**Claim (verbatim).** "RhGe exhibits a large positive MR (~ 600 %) at 2 K, which diminishes rapidly with increasing temperature" (Results, p. 9)

**Internal evidence.** The 2 K curve ends near 5.5 on a ×100 % axis (±0.1). The rapid decrease with temperature is clear.

**Literature.** Nothing needed.

**Alternatives.** None.

**Standard practice.** Quote field and value together (P-2); no symmetrisation is described (P-8).

**Strongest reading.** MR ≈ 550 % at 2 K and 9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** The value at 9 T.
- **Summary:** Fig. 3a reaches about 550 % at 9 T.

### D-02: MR power law

**Check.** The red line in Fig. 3a follows the data over 0-9 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The fit line overlays the 2 K data.

### D-03: Multiband inference

**Claim (verbatim).** "Such nearly parabolic field dependence suggests that there may be multiply bands with different carrier type (electron or hole) near Fermi level EF" (Results, p. 9)

**Internal evidence.** MR ∝ H^1.75 with nearly linear ρ_yx.

**Literature.** Calculations give both electron and hole pockets in RhGe [C-005].

**Alternatives.** Anisotropic scattering or an anisotropic pocket; two electron bands with different mobilities; a distribution of current paths.

**Standard practice.** Two-band fit of σ_xy and σ_xx (P-5).

**Strongest reading.** A single isotropic band is insufficient; calculations make electron-hole coexistence likely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c; C-005
- **Would settle it:** Two-band fit.
- **Summary:** Large MR points to more than a single isotropic band, but the exponent does not show that both carrier signs are present.

### D-04: CoGe magnetoresistance

**Claim (verbatim).** "comparable to those of CoGe polycrystal [42] and CoSi grown via the chemical vapor transport method [44]" (Results, p. 9-10)

**Internal evidence.** Fig. 3b stays at or below about 3 %; the 20 K curve is about 1 % at 5 T (±0.3).

**Literature.** CoSi vapour-transport crystals range from −4 % to 35 % at 9 T [C-004]. CoGe polycrystal MR is 'less than 0.1% at 10 K and 50 kOe' [C-003].

**Alternatives.** "Comparable" may mean only "small".

**Standard practice.** Compare values at the same field and temperature (P-2).

**Strongest reading.** CoGe MR is below 3 %, like that of some CoSi crystals; the reported polycrystal MR is about ten or more times smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003; C-004
- **Would settle it:** Quote both values at the same field and temperature.
- **Summary:** MR below 3 % and the CoSi comparison hold; the cited CoGe polycrystal has MR under 0.1 % at 5 T, about ten times smaller than here.

### D-05: Electron-dominated Hall response

**Check.** Negative R_H means the electron contribution weighted by mobility squared dominates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Summary:** All Hall slopes are negative.

### D-06: Apparent carrier density

**Check.** n = B/(e|ρ_yx|): 9/(1.60×10⁻¹⁹×12.8×10⁻⁸) = 4.4×10²⁶ m⁻³; with 15.7 µΩ cm, 3.6×10²⁶ m⁻³. These are single-band apparent values, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, d
- **Summary:** Recomputed from ρ_yx at 9 T: 4.4 and 3.6 ×10²⁰ cm⁻³.

### D-07: Closeness to CoSi

**Check.** [44] Table I: 1.05-3.02 ×10²⁰ cm⁻³ at 2 K [C-004]; within a factor of 1.2-4. [45] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** CoSi crystals in [44] span 1-3 ×10²⁰ cm⁻³, the same order.

### D-08: Thermally activated holes

**Claim (verbatim).** "It implies that at high temperature there may have more thermal activated hole-type carriers mainly from the band at M point in Brillouin zone, which leads to the decrease of na" (Results, p. 10)

**Internal evidence.** Two-band low-field R_H = (n_h μ_h² − n_e μ_e²)/[e(n_h μ_h + n_e μ_e)²]. While R_H < 0, ∂|R_H|/∂n_h < 0 at fixed mobilities, so n_a = 1/(|R_H|e) increases when holes are added. The text says the paper's n_a decreases above 160 K, which needs |R_H| to rise. The observation sits in Fig. 3e. (The text's 'increases' and 'decrease' refer to the magnitude of n_a.)

**Literature.** Nothing needed.

**Alternatives.** A temperature-dependent mobility ratio between electron and hole pockets, or a shift of the chemical potential that reduces n_e.

**Standard practice.** Two-band analysis (P-5). The high-field R_H used here (4-9 T) is also not the low-field limit for RhGe at low T.

**Strongest reading.** n_a(T) of RhGe is non-monotonic; its cause is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Fig. 3e
- **Would settle it:** Two-band fits versus temperature.
- **Summary:** In the Hall expression, adding holes to an electron-dominated response lowers |R_H| and so raises n_a.

### D-09: Mobilities at 2 K

**Check.** 1/(neρ) with ρ = 5.9 and 49 µΩ cm returns about 2350 and 360. Single-band apparent values; no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, 3f
- **Summary:** Consistent with ρ and n at 2 K.

### D-10: RhGe mobility at 50 K

**Check.** Interpolating Fig. 3f gives about 590; 1/(neρ) with n ≈ 0.8×10²¹ cm⁻³ and ρ ≈ 15 µΩ cm gives about 520. The quoted 350 is the 60 K value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f, 2a, 3e
- **Summary:** Fig. 3f gives about 850 at 40 K and 330 at 60 K, so about 550-600 at 50 K.

### D-11: Mobility explains RhGe MR

**Check.** Orbital MR grows with (μB)²: 2.1 against 0.3 at 9 T. It does not account for the CoGe MR at 2 K being below that at 20 K (B-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, f
- **Summary:** μB is about 2 at 9 T in RhGe and 0.3 in CoGe, and falls quickly with T in RhGe.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
