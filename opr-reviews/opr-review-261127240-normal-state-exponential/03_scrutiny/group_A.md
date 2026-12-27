# Group A: Samples and superconducting boundary

Re-read before this group: Sec. II, Sec. III.A, Fig. 2 (viewed at 100 dpi), Table I, Figs. 3-4.

### A-01: Tc of samples A-C from ac susceptibility

**Check.** The three values appear consistently in Sec. II, Table I, the Fig. 3 panels and Sec. V, and the zero-field ac-susceptibility points in Fig. 2 sit at 1.51, 1.48 and 1.40 K. The criterion (peak of χ'') is stated (P-28). The ac-susceptibility curves themselves are in the missing SI, so transition widths cannot be seen; the ±0.01 K uncertainties are not explained (P-21). This does not affect the values at the level the argument needs (a 0.3-0.4 K gap to TΛ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Tc of sample D taken from Ref. [16]

**Claim (verbatim).** "For sample D, the superconducting transition temperature was determined from specific-heat measurements and reported to be Tc =1.35(2) K [16]." (Sec. II, p. 3)

**Internal evidence.** No measurement of sample D's Tc is shown; it is imported. Sample D is labelled by the rod name C140.

**Literature.** The main text of Ref. [16] [C-003] reports specific heat on pieces cut from both ends of rods C140 and C171 and gives "an average T c of 1.30(6) K", with per-piece data in its Supplementary Fig. 1. That supplementary file could not be reached (the publisher's static-content host was blocked by this session's network). The specific value 1.35(2) K for C140 could therefore not be confirmed or refuted. Ref. [30] v1 [C-001] describes the same C140/C171 material and gives Tc values of 1.24-1.30 K from TF-µSR for related pieces; these concern a combined or different piece and do not settle the C140 value.

**Alternatives.** If the relevant Tc of the piece used as sample D were nearer 1.25-1.30 K, the TΛ = 1.13(5) K gap would shrink from ~0.2 K to ~0.1-0.15 K; the qualitative statement TΛ < Tc would survive only marginally for D.

**Standard practice.** Tc should be measured on the specimen used or on material shown to be equivalent (P-39). Here it is taken from a different piece of the same rod in earlier work.

**Strongest reading.** Sample D comes from a rod whose pieces had heat-capacity Tc around 1.3 K; the exact 1.35(2) K could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-003
- **Would settle it:** the per-piece heat-capacity Tc of the C140 pieces in Ref. [16] Supplementary Fig. 1, or a Tc measured on sample D itself.

### A-03: "High quality" samples

**Claim (verbatim).** "The samples used in the present study are of high quality, as confirmed by their sharp superconducting transitions and by the small amount of impurity phases detected in dc-magnetization measurements performed at 10 mT and 1 T" (Sec. II, pp. 2-3)

**Internal evidence.** The evidence (ac-susceptibility transitions, dc magnetization, Laue images) is all in the missing SI. In the main text the only indications are Tc values of 1.40-1.51 K (near the clean limit of ~1.5 K) and the impurity estimates quoted in Sec. IV.B.3 (600 ppm SrRuO3 and 1.3% Sr3Ru2O7 for sample A), the second of which is not obviously "small" for a claim about a dilute magnetic background.

**Literature.** Ref. [31] (crystal growth) was not opened.

**Alternatives.** Not applicable to a characterization statement.

**Standard practice.** P-37, P-38 and P-41 ask for homogeneity, single-grain and detection-limit evidence on the measured specimens; none can be checked here.

**Strongest reading.** Tc values indicate clean crystals for A and B; the rest cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. IV.B.3
- **Would settle it:** the SI ac-susceptibility and dc-magnetization data, with transition widths and impurity fractions per µSR specimen.

### A-04: Hc2∥c(0) values

**Claim (verbatim).** "The fits yield µ0 Hc2∥c(0) values of 74.0(1), 71.7(1), and 66.5(1) mT for samples A, B, and C, respectively" (Sec. III.A, p. 3)

**Internal evidence.** Fig. 2 shows TF-µSR (ZFC and FC) and ac-susceptibility Tc(H) points from ~0.3 K to Tc, lying on WHH curves. For sample A the lowest measured point is 65 mT at about 0.35 K; the 74.0 mT value at T = 0 is an extrapolation. The values match Table I. The quoted ±0.1 mT is the statistical fit error of a constrained WHH form (the fits also impose the Tc-scaling of Ref. [30]); it does not include the extrapolation or the model choice (P-22, P-55). A realistic uncertainty is probably of order 1-2 mT, which still leaves 80 mT above Hc2∥c(0) for all three samples (margins 6, 8 and 13.5 mT).

**Literature.** Kittaka et al. [C-008] use µ0Hc2∥c = 0.075 T for a Tc ≈ 1.5 K crystal, matching sample A's 74 mT. Ref. [30] v1 [C-001] shows Hc2/Tc0 curves of different samples collapsing onto a WHH curve, supporting the scaling used.

**Alternatives.** A misalignment of the field from c changes Hc2 only slowly near θ = 90° from the planes (Kittaka [C-008] finds orbital-limited behaviour for |θ| ≥ 5° from the ab plane), so small misalignment cannot push Hc2 above 80 mT.

**Standard practice.** CL-SUPERCONDUCTIVITY item 5 (P-29) asks for the criterion: stated (onset of σTF and Bint shift). Uncertainties of extrapolated quantities should include the extrapolation.

**Strongest reading.** Hc2∥c(0) ≈ 74, 72 and 67 mT, each with an uncertainty that is understated but small compared with the 6-13 mT margin to 80 mT.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Table I; C-008; C-001
- **Would settle it:** Tc(H) points measured down to 50 mK at 70-80 mT, or an uncertainty that includes the extrapolation.

### A-05: TF-µSR transitions are the bulk transition

**Check.** The zero-field ac-susceptibility Tc's coincide with the H → 0 end of each TF-µSR Tc(H) curve in Fig. 2, and the curves follow the shape of Kittaka's data [C-008]. The TF-µSR Tc(H) measures the bulk vortex lattice (σTF), so the identification is standard. The σTF and Bint data are in the SI, but Fig. 2 itself carries the comparison.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: 80 mT suppresses bulk superconductivity

**Claim (verbatim).** "Thus, for H ∥ c, fields exceeding approximately 75 mT suppress bulk superconductivity in the present crystals down to the lowest temperatures." (Sec. III.A, p. 3; Abstract)

**Internal evidence.** Follows from A-04. Independently, Fig. 4 shows that every field below Hc2∥c(0) produces a large low-temperature rise in ΛTF beginning at the Tc(H) arrow, and the 80 mT curve shows no such rise; for sample A the 60 mT curve rises to about 0.065 µs^-1 at the lowest temperature against about 0.035 µs^-1 at 80 mT, while the 65 mT curve, closest to Hc2, stays near the 80 mT curve (as expected when the vortex density contrast vanishes at Hc2). This is internal evidence that the vortex contribution is absent at 80 mT.

**Literature.** Kittaka [C-008]: µ0Hc2∥c ≈ 75 mT for a 1.5 K crystal.

**Alternatives.** (i) Minority regions with higher Tc and Hc2 (Ru-metal inclusions and the "3-K phase", strained regions near dislocations) would still superconduct locally at 80 mT; this is not bulk superconductivity, and is addressed under F-05. (ii) Superconducting fluctuations just above Hc2: they would grow towards the lowest temperatures as H approaches Hc2(T), and would be strongest for sample A (smallest margin); Fig. 3 shows no ordering of the 80 mT rise with the margin (C, the largest margin, has the largest rise). (iii) Surface superconductivity (Hc3 ≈ 1.7 Hc2) involves a thin layer only.

**Standard practice.** P-29 and P-30: the criterion is stated; whether minority phases superconduct is not quantified in the main text.

**Strongest reading.** As stated, for the bulk.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4, Table I; C-008

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04, A-06
- Registry changes made in this phase: none
