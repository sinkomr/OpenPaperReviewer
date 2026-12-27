# Group D: Anisotropy constant and magnetostriction

### D-01: Positive magnetostriction coefficient

**Claim (verbatim).** "While the films exhibit a conventional positive magnetostriction coefficient, consistent with standard in-plane easy-axis rotation under stress" (Abstract; p. 3)

**Internal evidence.** The paper gives E_ME = (3/2) λ σ sin²θ (p. 3). For λ > 0, tensile stress favours the stress axis and compressive stress the perpendicular. Fig. 2 and Fig. 3a (B-01) show exactly that: easy axis along ε under tension and perpendicular under compression. This independent route to the sign stands on the MOKE data. The route the paper actually names, Ku ∝ λσ from Fig. 4, does not (D-02, D-03). A size check (calculation, assumptions stated): axis reversal is seen already at −0.03% (Fig. 3a: parallel 0.22, perpendicular 0.96). With E_f = 234 GPa and ν = 0.3 (SM S2, S8) the stress is 77 MPa. For the reversal, 1.5 |λ| σ must exceed the in-plane anisotropy that held the axis, which Fig. 2c puts at Ku0 ≈ ½ Ms µ0Hk ≈ 5–10 × 10^3 J/m³ (Hk ≈ 10–20 mT). That requires |λ| ≳ 4–9 × 10^-5, about 9–18 times the quoted 4.8 × 10^-6 and 3–6 times the value of Gueye et al. (C-001, 14 × 10^-6). So the sign is supported and the magnitude implied by the easy-axis switching does not match the quoted λ.

**Literature.** Positive λ for Co2FeAl films: C-001 (14 × 10^-6, positive sign stated, full text). C-002 gives calculated Co2XAl magnetostriction and compares it with the value of C-001; its sign for Co2FeAl was not checked here.

**Alternatives.** Initial anisotropy from residual stress or substrate anisotropy (as in C-001) can shift the field at which a reversal occurs; these do not change the sign inference from a reversal that follows the sign of bending.

**Standard practice.** Sign from the direction of strain-induced easy axis, magnitude from the change of anisotropy with a stated stress (P-27).

**Strongest reading.** The sign of the effective magnetostriction is positive, as for Co2FeAl in the literature. The abstract claims nothing about size.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 3a; C-001
- **Summary:** Easy-axis behaviour under tension and compression gives a positive sign; the size is addressed in D-03.

### D-02: Ku against strain

**Claim (verbatim).** "As shown in Fig. 4 (b), Ku decreases monotonically with tensile strain, whereas under compressive strain it exhibits a non-monotonic variation." (p. 3; Ku "extracted from the hard-axis saturation field")

**Internal evidence.** Fig. 4b (± 0.01 × 10^6 J/m³): 0.88 at 0%; tensile 0.715, 0.65, 0.50; compressive 0.81, 0.77, 0.96. The plotted values do show the trend as stated. SM S7 says Ku was "estimated from the SQUID data" as Ku = ½ µ0 Ms Hs, with Hs "the saturation field along the hard axis" taken "from the high-field region of the hysteresis loops"; the only SQUID loops shown are in-plane and out-of-plane (SM Fig. S8), so the hard axis in this estimate can only be the out-of-plane direction. Recomputed:
1. The implied Hs is µ0Hs = 2Ku/Ms = 1.72, 1.40, 1.37, 1.25 T (0, +0.03, +0.12, +0.25%) and 1.61, 1.48, 1.65 T (−0.03, −0.12, −0.25%).
2. Ku/(µ0Ms²/2), with µ0Ms²/2 the shape anisotropy density of the plotted Ms, is 1.34, 1.10, 1.16, 1.25, 1.28, 1.14, 1.13 for the seven points. An out-of-plane saturation field of an in-plane film is close to µ0Ms, so this ratio is what a Ku from the out-of-plane loop gives. The plotted Ku is then a shape-dominated out-of-plane quantity that follows Ms²: at +0.25% the fall of µ0Ms²/2 (6.56 to 4.00 × 10^5 J/m³) is two thirds of the fall of Ku (0.88 to 0.50 × 10^6 J/m³).
3. As labelled, the out-of-plane loops of SM Fig. S8 saturate at ≈ 13, 8 and 15 mT, which would give Ku = 6.6 × 10^3, 3.2 × 10^3 and 8.7 × 10^3 J/m³, about 100 times below Fig. 4b. With the field axis read in units of 100 mT (the label-error reading of C-01, check 3) they give 6.6, 3.2 and 8.7 × 10^5 J/m³, within 10–36% of the plotted 0.88, 0.50 and 0.96 × 10^6 (saturation read by eye, ± 2 units). So Fig. 4b and SM Fig. S8 agree in size if the S8 axis is mislabelled and disagree by a factor of 100 as printed.
4. The in-plane hard-axis fields the paper does show (Fig. 2c, 0% ≈ 15 ± 5 mT; ±0.25% unsaturated at 30 mT, extrapolated 60–75 mT) give Ku = ½ Ms µ0Hs ≈ 5–10 × 10^3 J/m³ at 0% and ≈ 2–6 × 10^4 J/m³ at ±0.25%, 15–170 times below Fig. 4b. Those are MOKE loops and Ku was said to come from SQUID, so this is not a contradiction; it shows that the plotted Ku is not the in-plane constant that governs the easy-axis switching.

**Literature.** For Co2FeAl on Kapton, Kperp = 5.3 × 10^4 J/m³ and the whole in-plane anisotropy is of the order of 10^3–10^4 J/m³ (C-001, full text).

**Alternatives.** The strongest reply of the authors is that Ku was taken from the out-of-plane (SQUID) saturation field and that the S8 axis label is a slip. SM S7 supports the first part (SQUID data, hard axis, high-field region) and the factor of 100 in item 3 and the ratio of item 2 are consistent with the second; nothing in the paper states either. If it holds, the plotted Ku is a demagnetising-dominated out-of-plane constant, not an in-plane magnetoelastic constant, and cannot be put in E_ME. If it does not hold, Fig. 4b cannot be reproduced from the loops as printed.

**Standard practice.** Hs read from the loop along the in-plane hard axis, with Ku and its uncertainty; the shape contribution removed before a magnetoelastic constant is derived (P-9, P-10, P-17, P-26).

**Strongest reading.** Fig. 4b shows the stated trend in a quantity of the size of the shape anisotropy of the plotted Ms (1.1–1.3 times µ0Ms²/2). That this quantity measures an in-plane magnetoelastic anisotropy is not shown, and the field axis of the loops it comes from is mislabelled or the values are not reproducible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Would settle it:** Ku from the in-plane hard-axis loop of each film, with the demagnetising contribution separated; the corrected field axis of SM Fig. S8 and the loops from which Hs was read.
- **Basis:** paper: Fig. 4a, 4b; Fig. 2c; SM S7, S8, Fig. S8; C-001
- **Summary:** Fig. 4b shows the stated trend, but Ku is 1.1–1.3 times µ0Ms²/2 and follows Ms²; it is not shown to be an in-plane magnetoelastic constant.

### D-03: λ = 4.8 × 10^-6 and "consistent with previous reports"

**Claim (verbatim).** "Within the magnetoelastic framework, Ku ∝ λσ, yielding a positive magnetostriction coefficient for the film. The extracted value λ = 4.8 × 10−6 , is consistent with previous reports" (p. 3; Fig. 4c)

**Internal evidence.** Fig. 4c: Ku 0.71, 0.65, 0.50 × 10^6 J/m³ against stress 6.4, 25.7, 53.6 (no unit); fitted line from (6.5, 0.72) to (53.5, 0.507). Recomputed:
1. Stress. SM S2/S8: σ = E ε/(1−ν²), E = 234 GPa, ν = 0.33 (S2) or 0.3 (S8). At ε = 0.03, 0.12, 0.25% this gives 0.077, 0.309, 0.643 GPa (ν = 0.3). The plotted values are reproduced to within 1% by E ε[%] (1−ν²) = 6.39, 25.6, 53.2 (GPa), i.e. with ε entered in percent and (1−ν²) multiplied: they are about 83 times the stated formula's stress. I take this to be what was plotted (an inference); the unit is not given.
2. λ. The fitted slope is −4.5 × 10^3 J/m³ per plotted unit. If the unit is GPa, 4.5 × 10^-6 (without the 3/2) or 3.0 × 10^-6 (with it) results, near the quoted 4.8 × 10^-6; with the true stress the slope is −3.7 × 10^-4 J/m³/Pa and |λ| ≈ 2.5 × 10^-4 (with Ku = 3/2 λσ), about 50 times larger.
3. Sign. Ku falls with tensile stress, so the slope is negative; "Ku ∝ λσ" with a falling Ku does not yield a positive λ. The fit also has a large intercept (Ku = 0.88 × 10^6 at σ = 0), so Ku is not proportional to σ; the strain-induced part is the change from the zero-strain value.
4. Ku itself is a shape-dominated out-of-plane quantity, not an in-plane magnetoelastic constant (D-02).
5. The three points are the tensile states of Fig. 4b, from separate films.
The number 4.8 × 10^-6 is therefore not a result that follows from the paper's data.

**Literature.** [47] Gueye et al. (C-001, full text): ≈ 14 × 10^-6 for 20 nm stoichiometric Co2FeAl on Kapton, a factor 2.9 larger; Supports in part. [48] Mahfouzi et al. (C-002, full text): calculated ppm-scale Co2XAl magnetostriction, compared with [47]'s value; Supports in part. Neither concerns an amorphous Al-rich film.

**Alternatives.** The authors could reply that the plotted stress is in a unit other than GPa. No unit reconciles it: the true stresses are 77, 309 and 643 MPa (0.077, 0.309, 0.643 GPa), the plotted values are 83 times the GPa figures and 12 times smaller than the MPa figures, and they match E ε[%] (1−ν²) to within 1–2%, which is an arithmetic route, not a unit. Mislabelled units of Ku (J/m³) are not in question. If the plotted values were correct stresses, the strains would be about 2.5%, 10% and 21%, not 0.03–0.25%.

**Standard practice.** λ from the slope of the strain-induced change of anisotropy against a stated stress, with E, ν and units, and an uncertainty (P-4, P-17, P-26, P-27).

**Strongest reading.** The paper's data show a positive sign by easy-axis behaviour (D-01) but give no usable value of λ; the quoted value comes from a plot whose stress axis is mis-scaled by the paper's own formula and whose y-axis is not shown to be an in-plane anisotropy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Would settle it:** the stress axis recomputed with units, Ku from in-plane hard-axis loops (D-02), and λ from the slope of ΔKu against σ with a fit uncertainty.
- **Basis:** paper: Fig. 4c; SM S2, S8; C-001; C-002
- **Summary:** Fig. 4c stress is ≈ 83 times the stated formula; slope gives ≈ 2.5 × 10^-4 with negative sign, not 4.8 × 10^-6.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-03 depends on it)
- Registry changes made in this phase: none
