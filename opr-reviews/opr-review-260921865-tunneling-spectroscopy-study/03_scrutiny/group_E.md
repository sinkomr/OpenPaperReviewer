# Group E: Connections between PCT and RF performance

Re-read for this group: Discussion pp. 12–14, Tables I–II, Figs. 1, 13 and 14 (rendered pages 3, 13, 14). References [17], [27], [29] were read in full and [28] at abstract level; [30] and [31] could not be opened (04_references).

### E-01: PCT and RF gaps agree for the two-step bake

**Claim (verbatim).** "For the two-step baked samples, the mean superconducting gap extracted from the PCT distributions is Δ = 1.51 meV, in excellent agreement with Δ = 1.49(3) meV obtained independently from the temperature dependence of the surface resistance, Rs(1/T)." (p. 12)

**Internal evidence.** The numbers match Tables I and II. The RF value comes from Eq. (5), which omits the 1/T (and logarithmic) prefactor of the BCS surface resistance; the fitted slope is then lower than the true gap by roughly 0.8 kBT, about 0.15–0.25 meV over the 2–4.3 K fit range (A-02). Fitted with the standard form, the RF gap would be expected near 1.65–1.75 meV, so the 0.02 meV agreement depends on the fit form. The uncertainty quoted for the RF value (0.03 meV) does not include this model dependence.

**Literature.** BCS form with 1/T prefactor: [C-001, Eq. (85)].

**Alternatives.** Coincidental agreement from the fit form.

**Standard practice.** Fit Rs(T) with the full BCS expression (P-43).

**Strongest reading.** Both methods give gaps near 1.5 meV for the two-step-baked surface, agreeing within the ~0.2 meV model dependence of the RF value.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Tables I–II; C-001
- **Would settle it:** Refit Fig. 1b with the full BCS form and compare the resulting gap with PCT.

### E-02: The EP RF gap reflects a heterogeneous surface

**Claim (verbatim).** "Importantly, the range Δ̄ = 1.24–1.45 meV encompasses the value Δ = 1.33 meV extracted from the RF measurements, indicating that the effective superconducting gap probed by the cavity RF response is consistent with a heterogeneous surface containing locally suppressed superconducting regions" (p. 12)

**Internal evidence.** The range comes from two coupons with different EP removal (200 and 100 µm); which, if either, matches the EP cavity is not known (A-01). The comparison uses the arithmetic mean gap Δ̄, but a thermally activated Rs from a mixture of regions is ∝ Σ fᵢ exp(−Δᵢ/kBT), dominated at low temperature by the smallest gaps; its Arrhenius slope is not the arithmetic mean. For EP 200 µm, with about 9% of junctions at Δ ≈ 0 (Fig. 3a), such a mixture would not give an exponential Rs at all. So "encompasses" is not a test of the heterogeneity picture. The RF value also carries the fit-form bias of A-02.

**Literature.** [C-001] shows that a proximity-coupled N layer produces an Rs(T) with an Arrhenius slope set by the minigap at low temperature, i.e. a weighted, not arithmetic, effect.

**Alternatives.** Lower gap of the whole EP surface (e.g. via mean free path), or the fit-form bias.

**Standard practice.** Compute the Rs(T) predicted by the measured gap distribution and compare it with Fig. 1b.

**Strongest reading.** The EP cavity's lower Arrhenius gap and the presence of low-gap junctions on EP coupons point the same way; the quantitative consistency claimed is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables I–II, Fig. 3a, p. 12; C-001
- **Would settle it:** The Rs(T) curve predicted from each coupon's measured gap distribution, fitted with Eq. (5) in the same way as the cavity data.

### E-03: Q-disease scaling gives d ≈ 12 nm for EP cavities

**Claim (verbatim).** "Such cavities typically exhibit breakdown fields HB ≈ 10 mT associated with hydrides approximately 100 nm thick [28–29], corresponding to the empirical scaling HB×𝑑 ≈ 1000 mT nm. Applying this scaling to EP cavities with HB ≈ 106 mT gives 𝑑 ≈ 12 nm." (p. 13)

**Internal evidence.** Recomputed: 1000 mT nm / 106 mT = 9.4 nm, not 12 nm. The 106 mT is 4.26 × 25 MV/m, correct for a TESLA shape. The paper also prints the breakdown formula HB ~ Φ0/(6λd) with λ "its effective penetration depth" and later uses λ ≈ 40 nm; with λ = 40 nm this gives HB × d ≈ 8600 mT nm, not 1000, and d ≈ 81 nm for 106 mT. The formula and the empirical scaling used are therefore not consistent as written.

**Literature.** The formula is Fauchère–Blatter's Hb(T=0) ≈ Φ0/(6λN d), where λN is the penetration depth of the normal layer, valid for the first-order regime λN ≪ d [C-002]. [C-003] applies it to hydrides and states exactly the scaling used: Q-disease "with Hb = 10 mT is d ≳ 100 nm. Then … the hydrides with average breakdown field of ∼100 mT corresponding to the HFQS onset should have smallest dimension of d ≳ 10 nm." The source gives lower bounds (≳), which the paper turns into estimates. The 100 nm thickness is supported by [C-004, abstract].

**Alternatives.** Not applicable.

**Standard practice.** Arithmetic and units consistent with the formula used (P-4).

**Strongest reading.** Following [29], HFQS-relevant hydrides at ~106 mT would be at least about 10 nm thick (9.4 nm by the stated scaling).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13, Eq. "(5)" p. 12; C-002; C-003
- **Would settle it:** Correct the arithmetic and state which λ enters HB ~ Φ0/(6λd) and whether the λN ≪ d condition holds for d ~ 10 nm.

### E-04: Agreement of the two thickness estimates supports nanohydrides causing HFQS onset

**Claim (verbatim).** "Remarkably, this estimate is comparable to the upper range of thicknesses derived independently from the Usadel analysis. The agreement supports a picture in which nanoscale normal regions, consistent with hydride precipitates, induce proximity-coupled regions of weakened superconductivity that can facilitate premature flux penetration and contribute to the onset of the HFQS." (p. 13)

**Internal evidence.** The Usadel thickness is uncertain by a factor of two or more (C-04: λ used in place of ξS, NN/NS assumed 1, α not shown). The scaling value should be 9.4 nm and is a lower bound in its source (E-03). An agreement at the "upper range" of 1–10 nm between two estimates each uncertain by a factor of several is consistency within an order of magnitude. The Fauchère–Blatter regime condition λN ≪ d is not checked for d ~ 10 nm [C-002].

**Literature.** The same ~6–10 nm hydride size for HFQS was proposed by [C-003] from breakdown-field and diffusion estimates; the present Usadel result is consistent with it, not an independent test of the flux-penetration mechanism.

**Alternatives.** A metallic suboxide layer of a few nanometres would give a similar α-derived thickness (D-01).

**Standard practice.** Uncertainties carried into both estimates (P-21).

**Strongest reading.** The PCT-derived normal-layer thickness, a few nanometres, is of the same order as the ≳10 nm hydride size proposed by [29] for HFQS; this is consistent with, but does not test, a hydride flux-penetration mechanism.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 12–13; C-002; C-003
- **Would settle it:** Usadel-fit thickness distributions with uncertainties, and a field-dependent RF or magnetometry measurement on the same treated material showing breakdown at the predicted field.

### E-05: Linear relation between minigap fraction and HFQS onset field

**Claim (verbatim).** "Comparison with RF cavity data further reveals a linear relationship between the fraction of minigap regions and the onset field, Eonset, of the high-field Q-slope (HFQS): treatments producing fewer minigap regions systematically yield higher E onset." (Conclusion, p. 15; Fig. 13)

**Internal evidence.** Fig. 13 has four points: two-step (1%, ~50 MV/m), mild bake (~6%, ~39.5), EP (14%, 25) and "Q-disease" (29%, ~2), with a straight-line fit; a fit to the read-off points gives r ≈ −0.998. Three problems:
- The "Q-disease" point takes its x value, 29%, from the EP 200 µm coupon, which is not a Q-disease sample, and its y value from literature Q-disease cavities (p. 13); the pairing is a choice, not a measurement. Without it, three points remain.
- For the two-step and mild-bake points, Table I gives no Eonset ("–"); the plotted values are EMAX (quench), which are lower bounds on any onset (P-44). The y axis therefore mixes two quantities.
- The x values are single coupons of ~100 junctions with no horizontal error bars (binomial ±1–3.5 points), measured after an 85 K hold that the cavities did not necessarily undergo (A-01), and the PCT and RF values come from different objects ("PCT measurements on coupons and RF measurements from different cavities", p. 13).

**Literature.** RF values from [5], [21]–[23], [28], [29] are not assigned to points individually; [28] gives Q-disease hydride sizes, not the plotted field (C-004).

**Alternatives.** Any two quantities that both improve monotonically with bake treatment (e.g. oxide changes, mean free path in the RF layer) would correlate across three treatments.

**Standard practice.** For a tier-3 quantitative relation: more than three independent treatment points, x and y measured on matched objects, uncertainties on both axes, and a consistent definition of Eonset (P-10, P-17, P-21, P-37).

**Strongest reading.** Across three treatments measured in this work, the ordering of minigap fraction (14% > 6% > 1%) is the reverse of the ordering of the cavities' limiting fields (25 < 40 < 50 MV/m). Linearity, and a relation to the HFQS onset as such, are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 13, Table I, Table II, p. 13
- **Would settle it:** PCT on coupons cut from (or co-processed with) several cavities spanning a range of measured HFQS onsets, with the same cooldown, and Eonset defined by one criterion.

### E-06: Locally suppressed superconductivity as a precursor of the HFQS, and a direct link

**Claim (verbatim).** "This correlation identifies locally suppressed superconductivity as a potential microscopic precursor to the HFQS and provides a direct link between local surface properties and macroscopic RF performance." (Conclusion, p. 15)

**Internal evidence.** Rests on the correlation of E-05, a three-treatment ordering between coupons and different cavities. "Potential precursor" is hedged and is consistent with the data; "provides a direct link" is not, because the link is a correlation across treatments on separate objects, with no measurement connecting a minigap region to field-dependent loss.

**Literature.** Hydride proximity breakdown as an HFQS mechanism was proposed by [C-003]; the present data are consistent with it.

**Alternatives.** As E-05.

**Standard practice.** As E-05.

**Strongest reading.** The correlation is consistent with locally suppressed superconductivity being a potential precursor of the HFQS.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, p. 13; C-003
- **Would settle it:** As E-05.

### E-07: Rres 5.2–7.2 nΩ corresponds to Γ/Δ ≈ 4–5%

**Check.** Recomputed with µ0, ω = 2π × 1.3 GHz, λ = 40 nm, ρN = 1 nΩ m: µ0²ω²λ³/2ρN = 3.37 µΩ, and solving Eq. (6) gives Γ/Δ = 4.1% for 5.2 nΩ and 4.8% for 7.2 nΩ, as stated. The source the paper cites for Eq. (6), [30], was not opened; the closely related Eq. (86) of [C-001] has (Γ/Δ)²/(1 + (Γ/Δ)²) where the paper has (1 + Γ/Δ)², which gives 3.9–4.6% instead, the same to within rounding.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-08: PCT Γ/Δ agrees with the RF value

**Claim (verbatim).** "The mean Γ/Δ values obtained independently from PCT lie between approximately 5% and 8%, depending on the averaging procedure. Although slightly larger, these values are in good agreement with those inferred from the RF measurements." (p. 14)

**Internal evidence.** Table II gives Γ/Δ from 5 to 8% for EP 100 µm, EP 100 µm + two-step and EP 100 µm + 120 °C (and 2% for the 800 °C sample). Turned the other way, with the same parameters, Eq. (6) predicts Rres ≈ 7.6 nΩ for 5% and 18.5 nΩ for 8%, against measured 5.2–7.2 nΩ; at the upper end that is a factor of about 2.6, not "slightly larger". The spread within each sample (± 2 to ± 15% in Table II) is as large as the means. Among the three cavities there is no sample-wise trend: the two-step cavity has the lowest Rres (5.2 nΩ) with Γ/Δ ≈ 7%, and the 120 °C cavity the highest (7.2 nΩ) with Γ/Δ 5–8%.

**Literature.** The Dynes-broadening residual resistance has the form used [C-001, Eq. (86)]; [30] not opened.

**Alternatives.** Rres from trapped flux or other mechanisms, not bounded (P-38, P-39).

**Standard practice.** Compare per sample with uncertainties; bound other Rres contributions.

**Strongest reading.** PCT broadening (5–8%) and the broadening implied by Rres under clean-limit parameters (4–5%) are of the same order, within a factor of 1.5 in Γ/Δ (up to ~2.6 in Rres).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Eq. (6), p. 14; C-001
- **Would settle it:** Rres measured with trapped flux quantified (field-cooling or flux-expulsion data) on cavities whose coupons have measured Γ/Δ, compared sample by sample.

### E-09: Fit of Eq. (6) gives λ³/2ρN close to the clean-limit value

**Claim (verbatim).** "The fit using Eq. (6) gives a ratio λ³⁄2ρN = 2 10-5 ± 1.6 10-6 m2Ω-1 close to the value of 3.2 10-5 obtained from the clean limit values ρN ≈ 1 nΩ m and λ = 40 nm" (p. 14)

**Internal evidence.** (40 nm)³/(2 × 1 nΩ m) = 3.2 × 10⁻¹⁴ m²Ω⁻¹, not 3.2 × 10⁻⁵, so the exponent or unit is misprinted; the ratio fit/clean ≈ 0.63 agrees with the curves in Fig. 14. The fit points, as read from Fig. 14, are about six: one at the origin (its origin is not stated), four at Γ/Δ ≈ 2–8% with Rres 2.7–7.2 nΩ, and a "Q-disease" point at Γ/Δ ≈ 15%, Rres ≈ 40 ± 10 nΩ. The Q-disease point's Rres comes from [31] (not opened) for a cavity held near 100 K, and its Γ/Δ appears to be the EP 200 µm value (15 ± 23% in Table II), whose spread exceeds its mean. That point dominates the curvature, so the fitted value and its ±8% uncertainty depend on it and on the forced origin; no x uncertainties enter the fit. The Γ/Δ plotted for different samples appears to mix histogram-fit and data-average values (e.g. 8% for the 120 °C sample is the data average, 5.3% for EP 100 µm the histogram fit), which is not explained.

**Literature.** [C-011] could not be opened.

**Alternatives.** A fit without the Q-disease point and the origin would be set by four points spanning 2–8% and would be poorly constrained.

**Standard practice.** Fit with x and y uncertainties, state each point's source, and show sensitivity to individual points (P-21, P-33).

**Strongest reading.** The fitted prefactor is within a factor of two of the clean-limit estimate; the fit is driven by one literature-sourced point and an origin point.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 14, Table II, p. 14
- **Would settle it:** A table of the Fig. 14 points with their sources and uncertainties, and the fit repeated without the Q-disease and origin points.

### E-10: Inelastic scattering contributes to residual losses

**Claim (verbatim).** "At the same time, the agreement between Γ/Δ inferred from PCT and RF measurements suggests that inelastic scattering contributes to low-field, temperature independent residual losses." (p. 14)

**Internal evidence.** Rests on E-08 and E-09, an order-of-magnitude consistency. Other residual-loss contributions, chiefly trapped flux, are named by the paper itself ([18]–[20], p. 4) but not bounded: no magnetic shielding, ambient field or cooldown flux expulsion data are given (P-38, P-39).

**Literature.** That Dynes-type subgap states produce a residual resistance is established in theory [C-001]; that they do in these cavities is not shown.

**Alternatives.** Trapped flux; losses in the oxide.

**Standard practice.** Rres decomposition with flux-sensitivity data (P-39).

**Strongest reading.** PCT broadening is of a magnitude that could account for a substantial part of Rres; whether it does is open.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 14, Fig. 14; C-001
- **Would settle it:** Residual resistance of the cavities with trapped flux measured and subtracted.

## Group E summary

- Verdicts: 1 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05 (E-06, F-02, F-03, F-04)
- Registry changes made in this phase: none
