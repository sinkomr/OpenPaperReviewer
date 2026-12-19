# Group E: Oxide thickness (Table 3, Fig. 5)

### E-01: Thickness expression and parameters

**Claim (verbatim).** "Oxide film thicknesses were calculated from the attenuation of the metallic-Zr 3d signal beneath the growing oxide layer using the expression of Kumar et al. [5], with an inelastic mean free path λ = 18 Å (escape-depth) and a metal-to-ZrO2 density ratio C = 0.63." (Sec. 2.3, pp. 3–4)

**Internal evidence.** The expression is not written out and [5] was not opened (C-007). The standard uniform-overlayer relation, with R = I(oxidized)/I(metal) taken from Table 2, is d = Λ ln(1 + R · N(Zr in metal)/N(Zr in ZrO2)). Calculation, with Λ and the ratio as the free choices: using the ratio 1/0.63 = 1.587 and Λ = 18 Å × sin 60° = 15.59 Å, the six saturation points give 10.0, 14.1, 11.4, 17.3, 13.0, 19.3 Å for (1e-8 Z1, Z2; 1e-7 Z1, Z2; 1e-6 Z1, Z2), against Table 3: 10.1, 14.1, 11.4, 17.4, 13.1, 19.3 Å. That is a match to ≤ 0.1 Å at all six points. With Λ = 18 Å as stated (sin α = 1) the same inputs give 11.6, 16.2, 13.1, 20.0, 15.0, 22.2 Å: 15% larger, with Table 3 equal to 0.868 times that in every case (a constant ratio, 0.868 = sin 60° = 0.866). So the thicknesses were computed with an effective Λ of 15.6 Å, not 18 Å, which the paper does not state; this also matches the finding that the Table 2 fractions equal the 60° points of Fig. 4 (D-01), i.e. the fixed geometry is a 60° take-off, while Sec. 2.2 describes it as sampling to "the order of λ itself (≈ 18 Å)". Other model choices: the sub-oxides are given the ZrO2 density; one λ is used for metal and oxide; the quoted "metal-to-ZrO2 density ratio C = 0.63" is numerically the ratio of Zr atoms per cm³ in ZrO2 to that in the metal (2.78 × 10²² / 4.30 × 10²² = 0.646; recalled densities), so the label may be inverted, or the expression uses it in inverse form; without [5] this cannot be checked. The "± 2 Å" is not explained.

**Literature.** [5] not opened (C-007). Jablonski and Powell (C-009, abstract): attenuation lengths differ from IMFPs by angle-dependent amounts.

**Alternatives.** Not applicable.

**Standard practice.** Write the expression, give each parameter with its source and propagate the uncertainty of λ and of the density ratio (P-2, P-4, P-9, P-17).

**Strongest reading.** Table 3 is reproduced from Table 2 by a uniform-overlayer model with Λ = 15.6 Å and a Zr density ratio of 1.59. The stated λ = 18 Å with sin α = 1 would give values 15% larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Table 3, Sec. 2.2 (p. 3), Sec. 2.3 (pp. 3–4), Fig. 4 (60° points); reviewer calculation above
- **Would settle it:** the printed expression, the take-off angle of the fixed geometry, and the origin of ±2 Å.
- **Summary:** Table 3 follows from Table 2 only with an unstated sin 60° factor; the stated λ and geometry give values 15% larger.

### E-02: Thickness ranges 10–13 Å (Z1) and 14–19 Å (Z2)

**Claim (verbatim).** "Oxide thicknesses, calculated from the attenuation of the metallic Zr 3d signal, ranged from 10 to 13 Å for Z1 and from 14 to 19 Å for Z2 depending on the oxidation pressure" (Abstract, p. 1)

**Internal evidence.** The numbers are those of Table 3 and are reproducible from Table 2 (E-01). What they rest on: (1) a uniform continuous overlayer model, which the paper's own angle-resolved data do not fit at low α: the model at α = 20° predicts 7–28% metal against 29–47% measured (D-03). A film that is thinner in places or islanded would give a different mean thickness than the model value. (2) Both the fit decomposition (C-01) and the density assigned to the sub-oxides. (3) Parameters λ and the density ratio, whose uncertainty is not propagated: d scales linearly with Λ, so a 10–20% uncertainty in λ (assumed; not stated by the paper) is ± 1–3 Å. The stated ± 2 Å is identical for all values and unexplained, which suggests a single estimate, not a propagated one. (4) The numbers are end values, not limits: Z2 thickness is still rising at 1e-7 and 1e-6 torr (≈ 16.5 → ≈ 19.5 Å between 10 and 70–100 L at 1e-6, Fig. 5), and the thickness of the Z2 start state is 3.3 and 2.3 Å at 1e-8 and 1e-7 torr (A-02). (5) "Depending on the oxidation pressure": see E-04.

**Literature.** [3] (C-004, abstract) gives a limiting thickness of 1.5–2 nm for polycrystalline Zr, so the scale is consistent with earlier work.

**Alternatives.** The thickness is the thickness of an equivalent uniform ZrO2-density layer. Island growth, a rough surface or an oxide with a density different from bulk ZrO2 change it.

**Standard practice.** A second thickness measure (O 1s/Zr 3d ratio; ARXPS fit), with a propagated uncertainty (P-4, P-27).

**Strongest reading.** At the last exposure of each series the equivalent uniform-overlayer thickness is about 10–13 Å for Z1 and 14–19 Å for Z2 (± at least 2 Å), within the model assumptions above. It is not a limit and not independent of the fit of C-01.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2, Table 3, Fig. 4 (20° points), Fig. 5; reviewer calculations in E-01 and D-03; C-004
- **Would settle it:** a second, model-independent thickness (for example sputter depth profile or ellipsometry) and a propagated uncertainty.
- **Summary:** The values follow from Table 2 under a uniform-film model that the 20° data do not fit, and they are end values with an unexplained ±2 Å.

### E-03: Z2 thicker than Z1 at every pressure

**Claim (verbatim).** "at every pressure, was larger for Z2 than for Z1" (Sec. 3.4, p. 8)

**Check.** Table 3 and Fig. 5: Z2 exceeds Z1 at every exposure step after 0 L at all three pressures, and at saturation by 4.0, 6.0 and 6.2 Å. Against ±2 Å taken as independent for the two specimens, these are 1.4, 2.1 and 2.2 standard deviations (difference ÷ 2.83 Å). Common systematic errors cancel in the difference. At 1e-8 and 1e-7 torr, 3.3 and 2.3 Å of the gap were present at 0 L (Fig. 5), so the gain since the start is 10.1 against 10.8 Å at 1e-8 torr and 11.4 against 15.1 Å at 1e-7 torr (A-02). The ordering stands as printed; its size at 1e-8 torr is within the uncertainty once the starting offset is removed.

- **Headline:** no (the thickness side of B-05)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3, Fig. 5
- **Would settle it:** a stated uncertainty on the difference and a clean 0 L state for Z2.
- **Summary:** Z2 is thicker at all points, but at 1e-8 torr the gain since the start is equal within the ±2 Å.

### E-04: Limiting thickness increases with pressure

**Claim (verbatim).** "this limiting thickness increased with oxidation pressure" (Sec. 3.4, p. 8)

**Internal evidence.** Table 3 gives 10.1, 11.4, 13.1 Å (Z1) and 14.1, 17.4, 19.3 Å (Z2) at 1e-8, 1e-7, 1e-6 torr. The series end at different exposures (10, 30, 100 L; Fig. 1, 5), and the thickness rises with exposure at fixed pressure. Compared at equal exposure, 10 L, read from Fig. 5 (± 0.3 Å): Z1 10.1, ≈ 10.9, ≈ 11.0 Å; Z2 14.1, ≈ 16.3, ≈ 16.5 Å at 1e-8, 1e-7, 1e-6 torr: a change of 0.9 Å (Z1) and 2.4 Å (Z2) over two decades of pressure, at the ± 2 Å level. The per-decade growth in exposure at fixed pressure is about 1.7–2.8 Å (Z1: 11.0 → 13.1 Å between 10 and 100 L at 1e-6 torr), and the extra half-decade and one decade of exposure in the 1e-7 and 1e-6 series account for the Table 3 differences (calculation: 10.1 + 0.5 × 2 ≈ 11.1 and 10.1 + 2 × 1.5 ≈ 13.1 Å against 11.4 and 13.1 Å). The data therefore do not separate a pressure effect from an exposure effect; the latter is sufficient. Also, "limiting" does not describe Z2 at 1e-6 torr, still rising at 100 L.

**Literature.** [3] (C-004): oxidation is described as a function of exposure.

**Alternatives.** Exposure, not pressure, controls the thickness (an exposure-controlled regime).

**Standard practice.** Compare series at equal exposure, or extend each series to the same exposure (P-16, P-18).

**Strongest reading.** The thickness at the last exposure of each series increases with the final exposure; whether pressure has an independent effect is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 and Fig. 5 (final exposures 10, 30, 100 L), Table 3; reviewer comparison at 10 L
- **Would settle it:** the three series compared at a common exposure, with uncertainty, or extended to 100 L at all pressures.
- **Summary:** The final exposures differ by 10×, which explains the thickness differences; a pressure effect is not separated.

### E-05: Z2 thicknesses agree with polycrystalline Zr of [4]

**Claim (verbatim).** "The thicknesses obtained for Z2 agree closely with values previously reported for polycrystalline Zr oxidized under comparable conditions in the same laboratory [4]" (Sec. 3.4, p. 8)

**Check.** Table 3: polycrystalline Zr 15 ± 2 Å at 1e-8 torr and 19 ± 2 Å at 1e-6 torr (none at 1e-7), against Z2 14.1 and 19.3 Å: agreement within the ± 2 Å at two pressures. Z1 (10.1, 13.1 Å) lies about 5–6 Å below the polycrystal values. The paper does not say how [4] obtained its thicknesses (the same Kumar expression? the same λ and geometry?), whether the instrument and the sputter procedure were the same, or what the exposures were. [4] could not be opened (C-006), so the values and the method cannot be compared.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table 3; C-006
- **Would settle it:** the thickness values and method of [4], with the exposure at each point.
- **Summary:** Two numerical agreements are printed, but the source and its method were not reached.

### E-06: Agreement attributed to prismatic texture

**Claim (verbatim).** "this can be attributed to the fact that cold-rolled Zr tubes of the kind typically used in these earlier studies develop a strong crystallographic texture in which most grains present a prismatic, rather than basal, plane at the surface" (Sec. 3.4, p. 8)

**Internal evidence.** The evidence is two numerical coincidences (E-05) within ±2 Å, and a statement that the texture "was described qualitatively in [4]". The paper gives no texture, grain-size, surface-preparation or purity data for the polycrystal, and does not say that the polycrystal was a cold-rolled tube. A polycrystal with a prismatic majority also has other orientations, so a thickness equal to Z2's is not predicted without a model. The paper itself says that a quantitative, texture-resolved comparison "remains a valuable direction for future work" (p. 9), which concedes that this comparison has not been made.

**Literature.** [24] (C-011; record matches, abstract read; its abstract concerns the corrosion behaviour of cladding tubes in service and intergranular oxygen diffusion, not room-temperature XPS films) is cited for a texture–growth correlation. [20] (C-002) states that texture effects on oxidation are contested.

**Alternatives.** Different sputter and cleaning history, different instrument and geometry, different thickness model, a different impurity content (99.99% crystal against technical-grade Zr), grain boundaries and island nucleation in the polycrystal. None is excluded.

**Standard practice.** Measure the texture of the polycrystal, or compare with several oriented single crystals (P-8, P-13).

**Strongest reading.** Z2's computed thicknesses coincide with the values the authors report for a polycrystal at two pressures. That Z2's orientation is the reason is a hypothesis.

- **Headline:** no. The abstract and conclusions assert the numerical agreement (E-05) and describe the polycrystal's texture as context; the causal attribution is a body-text interpretation in Sec. 3.4, and the paper's own conclusion about texture is judged in F-03, where it is headline. Registry and block both say no.
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3; Sec. 3.4 (pp. 8–9, "remains a valuable direction for future work")
- **Would settle it:** the texture of the polycrystalline sample of [4], or oxidation of a polycrystal of measured texture in the same instrument and geometry.
- **Summary:** The attribution rests on two numerical coincidences with no texture data.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
