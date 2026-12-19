# Group C: Specific heat and the derived parameters

### C-01: Debye temperatures

**Check.** Eq. (1) with the β3 of Table I (0.031, 0.036, 0.042, 0.040 mJ mol⁻¹K⁻⁴) and n = 1 gives ΘD = (12π⁴R/5β3)^(1/3) = 397, 378, 359, 365 K, against 394, 377, 358, 365 K in the paper (agreement to 0.8 %, within the rounding of β3). The uncertainty on β3 for the V alloy is 0.031(7), i.e. 23 %, which gives ΘD of about ± 30 K (8 %) but no uncertainty is given for ΘD. P-4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ΘD recomputed within 1 %; its uncertainty is not given.

### C-02: Trend of ΘD with atomic mass

**Claim (verbatim).** "The Debye temperature decreases systematically with the substitution of V by Nb and Ta, consistent with the corresponding change in atomic mass and in agreement with theoretical expectations." (p. 4)

**Internal evidence.** ΘD falls from 394 to 377 to 358 K. The mean atomic masses are 153.7 (V alloy), 145.2 (Nb alloy), 184.1 g/mol (Ta alloy) (computed from the compositions). A simple ΘD ∝ M^(−1/2) scaling at fixed stiffness predicts ΘD(Nb alloy) ≈ 405 K from the V alloy (it is lower, 377 K, because the cell is 11 % larger) and ΘD(Ta alloy) ≈ 335 K from the Nb alloy (measured 358 K). The direction is consistent with heavier X; the size is not given by mass alone, and the cell volume changes by 11 % between the V and Nb alloys. "Theoretical expectations" are not cited.

**Alternatives.** Volume (stiffness) changes and the change of Re content (76, 56, 60 %).

**Strongest reading.** ΘD decreases when V is replaced by Nb or Ta, in the direction that a heavier or larger atom suggests; the magnitude is not explained by mass alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I (ΘD, Vcell)
- **Would settle it:** a comparison with a phonon calculation or with ΘD scaling that includes the volume.
- **Summary:** Direction fits mass; the sizes need volume as well.

### C-03: Electron-phonon coupling constants

**Check.** Eq. (2) with the paper's ΘD, Tc and μ* = 0.13 gives λ = 0.574, 0.499, 0.480 and 0.472 for the V, Nb, Ta and MEA samples (paper: 0.57, 0.50, 0.48, 0.47). The assumed μ* matters: for μ* = 0.10 to 0.16 the V alloy gives 0.52–0.64, the Nb alloy 0.44–0.56, the Ta alloy 0.43–0.54, so the stated ± 0.02–0.04 does not include the μ* choice. The formula is the standard inversion of the McMillan expression [34] (record matches; C-006). The value of λ is only as good as the Tc entering it; with Tc = 2.42 K instead of 2.28 K the Nb value would change by ≈ 0.02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** λ recomputed exactly; its uncertainty omits the assumed μ*.

### C-04: Correlation of λ with Tc as evidence of pairing strength

**Claim (verbatim).** "The systematic decrease in λel−ph across the series correlates with the reduction in Tc, suggesting a gradual weakening of the superconducting pairing interaction" (p. 4)

**Internal evidence.** λ is computed from Tc and ΘD by inverting the McMillan formula (Eq. 2), so a lower Tc gives a lower λ by construction; the correlation carries no information beyond Tc itself. The same circularity enters DOS(EF) through Eq. (3).

**Alternatives.** The DOS from γn is independent (γn: 3.70, 2.68, 2.44 mJ mol⁻¹K⁻², which also falls with Tc), which would be the independent evidence; the paper does not make that argument.

**Strongest reading.** Tc, γn and ΘD all decrease from the V to the Ta alloy; an independent λ is not obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, p. 4
- **Would settle it:** a λ obtained independently of Tc, e.g. from band-structure calculations or from the high-temperature resistivity or specific heat.
- **Summary:** λ is derived from Tc, so its correlation with Tc is circular.

### C-05: Density of states

**Check.** DOS(EF) = γn/[2.357 mJ mol⁻¹K⁻² per state eV⁻¹] / (1+λ) gives 1.00, 0.76, 0.70, 0.75 states eV⁻¹ f.u.⁻¹ from Table I (paper: 1.00, 0.76, 0.70, 0.75). It inherits the λ assumptions of C-03 (and per "f.u." = per atom, n = 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** DOS recomputed exactly from γn and λ.

### C-06: Bulk nature from the specific-heat anomaly (V, Nb, Ta alloys)

**Claim (verbatim).** "All three compounds exhibit a pronounced anomaly at the superconducting transition, providing clear evidence for the bulk nature of superconductivity." (p. 5)

**Internal evidence.** A specific-heat anomaly is the standard test of bulk superconductivity, provided its size is compared with the normal-state γnTc. Fig. 3d (V): the Cel step read from the curve is ≈ 25 mJ mol⁻¹K⁻¹ (± 2) over γnTc = 16.5, i.e. ≈ 1.5 (reading ± 0.15), full BCS size. Fig. 3f (Ta): data jump ≈ 4.9 (± 0.4) over γnTc = 4.3, ≈ 1.1 (± 0.1) from the data points. Fig. 3e (Nb): the data peak at ≈ 10.7 (± 0.3) and step from ≈ 9.8 to ≈ 6.9 at 2.4–2.5 K (± 0.3), γnTc = 6.1–6.5, i.e. an apparent step of ≈ 0.45–0.6 of γnTc; the fitted curve in the same panel steps from ≈ 15.2 to ≈ 6.7.

**Alternatives.** A smeared transition from a Tc distribution, or a reduced volume fraction, reduces the apparent step.

**Strongest reading.** The V alloy (and, within the sparse points, the Ta alloy) shows a specific-heat step of order the BCS value, which establishes bulk superconductivity. The Nb alloy shows a clear but rounded anomaly whose size relative to γnTc is smaller than that of an ideal transition; bulk superconductivity of a substantial fraction is likely, the fraction is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d–f
- **Would settle it:** the entropy balance of the measured data (S(Tc) = γnTc) and the superconducting volume fraction from C(T).
- **Summary:** Bulk superconductivity is clear for V and Ta alloys; the Nb alloy's anomaly is rounded.

### C-07: Tc values from heat capacity

**Claim (verbatim).** "The resulting values of Tc are 4.46, 2.28 and 1.76 K for Re0.76 V0.24 , Re0.56 Nb0.44 , and Re0.60 Ta0.40 , respectively, in good agreement with those obtained from magnetization measurements and reported in literature [30]." (p. 5)

**Internal evidence.** The values are those in the abstract-level conclusion (p. 9). Panel labels in Fig. 3d–f read 4.51, 2.42, 1.76 K; the heat-capacity Hc2 fits quote Tc = 4.52(1), 4.44(2) and 1.76(1) K (p. 7: the Nb value 4.44 is presumably a misprint); the Pauli field 4.5 T for the Nb alloy implies Tc = 2.42 K (1.86 × 2.42). Magnetization Tc: 4.46/4.48/4.49 and 2.32/2.31/2.38 K in Fig. 2 panel, caption and text. The Nb alloy value therefore ranges from 2.28 to 2.42 K among places in the paper (± 0.07 K, ≈ 6 %); the V and Ta values agree to ≤ 0.05 K. The Nb data transition is rounded (Fig. 3e), so Tc by equal-entropy construction depends on the model curve used. "Literature [30]" (Roberts) could not be opened (C-011).

**Strongest reading.** Tc ≈ 4.5 K (V), ≈ 2.3–2.4 K (Nb, ± 0.1 K), ≈ 1.76 K (Ta); the agreement with magnetization holds to 0.1 K; the literature agreement is unverified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e label (2.42 K), Fig. 2 panels, p. 7, Table I
- **Would settle it:** one stated Tc and its construction for each sample, with a width.
- **Summary:** Tc is consistent to ≈ 0.1 K, but different Tc values appear for the Nb alloy.

### C-08: Normalized specific-heat jumps

**Claim (verbatim).** "was estimated to be 1.52(1), 1.53(1), and 1.54(2)" (ΔC/γnTc for the V, Nb, Ta alloys; p. 5)

**Internal evidence.** (1) The three values are nearly identical although the three fitted gap ratios differ (1.79, 1.67, 1.67). In the α-model of Eqs. (4)–(5) the jump scales as the square of the gap ratio, ΔC/γnTc = 1.426 (α/1.764)², because the jump at Tc is proportional to d(Δ²)/dT. This gives 1.47 for α = 1.79, 1.28 for α = 1.67 and 0.96 for α = 1.45 (reviewer's numerical evaluation of Eqs. 4–5 with the standard gap interpolation gave 1.44, 1.25 and 0.94; C-002 Table 1 follows the same scaling: 2Δ0/kBTc = 3.49, 3.51, 3.63 give 1.403, 1.417, 1.518). So the fit with α = 1.67 returns a jump below the BCS value, while the paper reports 1.53 (above it) for the same fit; the quoted jumps correspond to α ≈ 1.83, against fitted 1.67(2) (Nb, 8 standard errors) and 1.67(5) (Ta, 3 standard errors). For the V alloy (1.47 vs 1.52; α = 1.82 vs 1.79(2)) and the MEA (0.96 vs 1.05; α = 1.51 vs 1.45(4)) the quoted jump is within about 1.6 standard errors of the model. (2) The jump read from the fitted curves in Fig. 3e, f (re-read from 600 dpi crops: Nb 15.2 → 6.7 over γnTc = 6.1–6.5; Ta 10.25 → 4.45 over 4.29) is ≈ 1.3–1.4 for the Nb alloy and ≈ 1.35 ± 0.1 for the Ta alloy, not 1.53. (3) The data of the Nb alloy do not follow the fitted step (C-06): the data show an apparent step of 0.45–0.6. Table I values should therefore not be read as jumps of the fitted curves. The V alloy value (1.52; reading 1.5) is consistent.

**Literature.** C-002 reports ΔC/γTc between 1.40 and 1.52 in related Re-based alloys fitted with the same model, so values of this size are the norm for single-gap fits there; the issue here is the internal consistency.

**Alternatives.** The jump may have been taken from a different construction (data, not model); not stated.

**Standard practice.** ΔC/γnTc is read from the entropy-conserving construction on the data, with the construction stated (P-27, P-28).

**Strongest reading.** The V alloy has ΔC/γnTc ≈ 1.5; for the Nb and Ta alloys the quoted 1.53–1.54 conflict with the fitted α and with the curves shown, which suggest ≈ 1.3–1.4 (model 1.28), and the Nb data suggest a still smaller step because of the rounding. Phase 7 re-rating: the paper's conclusions use these jumps only for "slightly larger than the weak-coupling BCS prediction … weak to moderate coupling" (p. 5) and for "weakly coupled" (p. 9), which the fitted gap ratios α = 1.67–1.79 (p. 5) support independently; corrected jumps of ≈ 1.3–1.4 leave "weak coupling" standing, so this is a correction to quoted numbers (Minor). The small data step of the Nb alloy is carried by C-06, G-01 and A-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 3e, f; Eqs. 4, 5; C-002
- **Would settle it:** the raw C(T) data and the stated construction for ΔC and Tc.
- **Summary:** Quoted jumps for the Nb and Ta alloys exceed those implied by the paper's own α-model fits.

### C-09: Jump above 1.43 as weak-to-moderate coupling

**Claim (verbatim).** "These values are slightly larger than the weak-coupling BCS prediction of 1.43 [35], suggesting weak to moderate coupling" (p. 5)

**Check.** If the Table I jumps are right, 1.52–1.54 is 6–8 % above 1.43, a small excess within what the Debye-subtraction and construction can give; the statement is hedged. For the Nb and Ta alloys the values are not consistent with the fitted α (C-08), so the sentence rests on a number that the paper's own fits do not give. It also sits with the abstract's "weak-coupling" and with the next sentence (gap ratios below 1.74, i.e. weaker than BCS).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Table I; C-08 block
- **Would settle it:** the same as C-08.
- **Summary:** Holds for the V alloy; for Nb and Ta it rests on the inconsistent jumps.

### C-10: Gap ratios consistent with weak coupling

**Claim (verbatim).** "These values are close to the weak-coupling BCS limit of 1.74 [37], indicating that all three compounds are consistent with weak-coupling superconductivity." (p. 5)

**Internal evidence.** α = 1.79(2), 1.67(2), 1.67(5) are within 4 % of 1.74 (Fig. 3d–f). The fit for the V alloy has no data below 1.8 K (T/Tc ≈ 0.4); the exponential regime that fixes Δ(0) is not reached, so α there is constrained by the jump and the region 0.4–1 Tc. For the Ta alloy the data reach T/Tc ≈ 0.2. For the Nb alloy the fit overshoots the data between 1.6 and 2.4 K by up to ≈ 4.5 mJ mol⁻¹K⁻¹ (Fig. 3e), so the fit quality that fixes α is partial. Eq. (5) as printed, Δ(t) = tanh[1.82((1.018(1/t)) − 1)^0.51], gives Δ(1) = 0.23 (not zero) at t = 1; the standard form has the factor on (1/t − 1), so this is probably a typographical error. Weak-coupling conclusion also depends on μ* only through λ, not here.

**Strongest reading.** For the Ta alloy, and within the data range for the V and Nb alloys, a single s-wave gap with α ≈ 1.7–1.8 describes Cel(T); α ≈ 1.67–1.79 is consistent with the weak-coupling value within the reading uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d–f; Eq. 5, p. 5
- **Would settle it:** Cel data of the V alloy to T/Tc ≈ 0.1–0.2 with a residual γ stated.
- **Summary:** α near 1.74 fits the data used; coverage of low T/Tc and the Nb transition are limited.

### C-11: Fully gapped, weak-coupling BCS state

**Claim (verbatim).** "Analysis of the electronic heat capacity is consistent with a fully gapped, weak-coupling BCS superconducting state." (Abstract)

**Internal evidence.** The single-gap α-model fits describe the data of the V and Ta alloys and the low-temperature data of the Nb alloy (Fig. 3d–f). For the MEA the fit gives α = 1.45(4) and ΔC/γnTc = 1.05(2), both clearly below BCS, which the paper itself reads as possibly "deviations from conventional single-gap behavior" (p. 8); the data lie below the fit near Tc (Fig. 6a). The abstract applies the statement to the whole family. "Fully gapped" is a statement of absence of nodes and residual states; no residual γ, no exponential analysis and no comparison with two-gap or anisotropic models are shown, and the paper says that "a definitive determination of the gap symmetry would require additional microscopic probes such as µSR" (p. 5). C-08 shows the jump and α values are not consistent with one another for Nb and Ta (quoted jumps correspond to α ≈ 1.83).

**Literature.** C-001 reports "fully-gapped" Re–Mo alloys on the same footing (specific heat only) with gap ratios above BCS; C-002 uses the same single-gap α fit. The method is standard for this literature.

**Alternatives.** Anisotropic gaps with small anisotropy and a Tc distribution (inhomogeneity) both give reduced jumps and rounded steps; both look like "α below BCS" for the Nb and MEA data.

**Standard practice.** A "fully gapped" statement is supported by Cel(T) to T/Tc ≲ 0.2 with the exponential form and absence of a residual γ, or by a second probe (P-27, P-28).

**Strongest reading.** A single isotropic s-wave gap with α ≈ 1.7–1.8 describes the specific heat of the V and Ta alloys in the T range measured; the Nb alloy is described at low T but not near Tc, and the MEA deviates from the weak-coupling value; absence of nodes is not tested beyond this. Phase 7 defence check: the paper itself writes that "a definitive determination of the gap symmetry would require additional microscopic probes such as µSR" (p. 5) and that the MEA gap ratio "may suggest deviations from conventional single-gap behavior" (p. 8); the abstract sentence is worded "consistent with", and the Nb and Ta data reach T/Tc ≈ 0.17 with no visible residual γ (Fig. 3e, f). These passages answer the gap-symmetry and MEA objections in the body, but the abstract applies the statement to the whole family without them, so what is established is the narrowed form above; as a headline claim that survives only narrowed it is Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d–f; Fig. 6a; Table I; p. 5, p. 8
- **Would settle it:** low-temperature Cel(T) of all samples to T/Tc ≈ 0.1–0.2 with residual γ, plus a microscopic probe such as µSR or penetration-depth measurements.
- **Summary:** The single-gap fit works for V and Ta alloys; Nb near Tc and the MEA deviate.

## Group C summary

- Verdicts: 3 Supported (C-01, C-03, C-05), 7 Partially Supported (C-02, C-06, C-07, C-08, C-09, C-10, C-11), 1 Unsupported (C-04), 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07 (G-03, G-07, G-08), C-08, C-11 (G-05, G-09)
- Registry changes made in this phase: none
