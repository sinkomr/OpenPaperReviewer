# Scrutiny: group B, Transport and its analysis

### B-01: Sublinear power law above 100 K

**Claim (verbatim).** "exhibiting a pronounced sublinear temperature dependence at high temperatures, following the scaling of 𝜌xx ∝ 𝑇 0.53 ." (Sec. II.A, p. 4; Fig. 2c)

**Internal evidence.** Digitized from the 400 dpi crop: ρ(100 K) = 38.8, ρ(200 K) = 95, ρ(295 K) = 137 µΩ cm. ρ(300)/ρ(100) ≈ 138.5/38.8 = 3.57, whereas T^0.53 gives 3^0.53 = 1.79. Least squares over 98–298 K: ρ = ρ0 + A·T^0.53 fits (rms 0.13 µΩ cm) only with ρ0 = −87 µΩ cm, A = 11.0; ρ = A·T^0.53 misses by rms about 13–14 µΩ cm; the best pure power law has exponent about 1.1. The local d ln ρ/d ln T falls from about 1.6 (110 K) to about 0.8 (290 K).

**Literature.** McGuire et al. show a similarly concave ρ(T) for Co3In2S2, about twice as large at 300 K [C-003].

**Alternatives.** Phonon scattering with a saturation (parallel-resistor) form, or s–d scattering into a peaked DOS, also bends ρ(T); neither is tested.

**Standard practice.** State the fit function with ρ0, A, range and uncertainties (P-12). (P-9, P-11, P-12)

**Strongest reading.** ρ(T) is concave above about 100 K and fits ρ0 + A·T^0.53 with a large negative ρ0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-003
- **Would settle it:** A published table of ρ0, A, n and their dependence on fit range, compared with a parallel-resistor fit.
- **Summary:** The curve is concave, but ρ is not proportional to T^0.53.

### B-02: Fermi-liquid exponent at zero field

**Check.** Fig. 2e shows n ≈ 1.96 at 0 T against 1.93 in the text and caption; the fit ranges are not stated. Either value supports a near-T² law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, p. 4; Fig. 2c,e
- **Summary:** Exponent near 2 is shown, though Fig. 2e plots about 1.96.

### B-03: Exponent falls with field

**Check.** Fig. 2e shows n from 1.96 to about 1.5 at 9–16 T; Fig. 2d is linear in T^1.5 up to about 75 K^1.5. One sample is shown; the fit window is that of the inset (to 20 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A, p. 4; Fig. 2d,e
- **Summary:** For sample S1 the fitted exponent of total ρxx falls to 1.5.

### B-04: Field-induced non-Fermi liquid

**Claim (verbatim).** "Most notably, at B = 16 T, the resistivity deviates significantly from FL predictions, obeying the scaling of 𝜌xx ∝ 𝑇 1.5 (Fig. 2(d)), a hallmark signature of non-Fermi liquid (NFL) behavior." (Sec. II.A, p. 4; abstract)

**Internal evidence.** Inset values: at 2 K ρ rises from about 0.24 (0 T) to 0.57 µΩ cm (16 T), about +140%; at 20 K from about 1.02 to 1.74, about +70%. A field term of this size that depends on T changes the exponent of the total ρxx with no change in the scattering law between carriers. The text calls Fig. 2d evidence of NFL behaviour without this separation. The Kohler analysis said to show three regimes is in the supplement.

**Literature.** McGuire et al. measured large, linear, non-saturating positive MR in Co3In2S2 (about 120% at 2 K, 80 kOe), origin not clear to them [C-003]. High mobility (B-06) makes orbital MR expected.

**Alternatives.** Orbital (multiband or linear) MR; field-induced magnetism in the sense of [C-004]. Neither is excluded in the main text.

**Standard practice.** Kohler plot or MR subtraction, longitudinal-field data, and a second sample (P-13). (P-5, P-13)

**Strongest reading.** Under fields of 9–16 T, ρxx of S1 varies roughly as T^1.5 between 2 and about 18 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; C-003
- **Would settle it:** Longitudinal-MR or Kohler-corrected ρ(T,B), and specific heat in field, showing whether the quasiparticles depart from Fermi-liquid behaviour.
- **Summary:** The apparent exponent changes; ordinary magnetoresistance is not separated.

### B-05: Residual resistivity

**Claim (verbatim).** "values spanning 𝜌0 ~ 0.2 − 0.5 μΩ cm (Fig. 2(d)), 2–3 orders of magnitude smaller than those of NFL frustrated metal of Ni3In [22] and CuV2S4 [26]." (Sec. II.D, p. 8)

**Internal evidence.** The Fig. 2d intercept at 16 T is about 0.54 µΩ cm and the 0 T value about 0.2, so the range is slightly narrow.

**Literature.** McGuire et al. report 0.7 µΩ cm at 2 K for their crystals [C-003]. The ρ0 values of Ni3In and CuV2S4 are not stated in the text of the versions read [C-005, C-006].

**Alternatives.** Not applicable.

**Standard practice.** Give the fitted ρ0 per field and the comparator values. (P-8)

**Strongest reading.** ρ0 is below 1 µΩ cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Tabulated ρ0(B) and the comparator values with their sources.
- **Summary:** ρ0 at 16 T is about 0.54; comparator values were not verified.

### B-06: Two-band mobilities

**Claim (verbatim).** "At T = 2 K, the best fit yields two distinct carrier populations: a high-mobility pocket with 𝜇1 = 8.4 × 103 cm2 V-1 s-1" (Sec. II.D, p. 8)

**Internal evidence.** Neither ρxy, the fit, the densities nor the signs of the two carriers appear in the main text. The number underpins the high-mobility half of the duality.

**Literature.** Lv et al. report mobility reaching 10⁴ cm² V⁻¹ s⁻¹ in Co3In2S2 [C-004], which makes the size plausible. McGuire et al. found Hall resistance linear to 80 kOe with positive R_H (hole-dominated) [C-003].

**Alternatives.** Two-band fits with four parameters can be degenerate when ρxy is nearly linear.

**Standard practice.** Show σxx and σxy with the fit, parameters and uncertainties, for each sample. (P-1, P-3)

**Strongest reading.** A mobility of order 10³–10⁴ is plausible from prior work; this paper's value cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-003; C-004
- **Would settle it:** The Hall and conductivity data with the fit and its parameter uncertainties.
- **Summary:** No Hall data or fit is shown, not even carrier signs.

### B-07: Kadowaki–Woods value

**Check.** From the Fig. 2d inset (S1, 0 T), A ≈ (1.02 − 0.24)/(20² − 2²) = 0.0020 µΩ cm K⁻²; A/γ² = 0.0020/42² = 1.1×10⁻⁶, within about 25% of the quoted 1.4×10⁻⁶ (the paper's fit is in the supplement). The conventional reference values (about 0.4×10⁻⁶ and 10⁻⁵) are recalled, not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D, p. 8
- **Summary:** The inset and γ give about 1.1×10⁻⁶, the same range as quoted.

### B-08: Meaning of small A

**Claim (verbatim).** "the relatively small A coefficient, combined with the large γ, directly reflects the coexistence of light, conduction carriers that dominate transport and heavy, renormalized flat-band quasiparticles" (Sec. II.D, p. 8)

**Internal evidence.** A/γ² is one number formed from two sample averages. An intermediate value also arises from multiband degeneracy, carrier-density effects or moderate correlation.

**Literature.** No source was checked for using R_KW to diagnose two carrier species.

**Alternatives.** Moderately correlated single-fluid metal with several sheets.

**Standard practice.** A band-resolved argument using carrier densities. (P-5)

**Strongest reading.** A/γ² is consistent with, but does not show, the two-carrier picture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** A KW analysis with carrier densities and degeneracies for each sheet.
- **Summary:** A single ratio of bulk averages cannot show two carrier types.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-06
- Registry changes made in this phase: none
