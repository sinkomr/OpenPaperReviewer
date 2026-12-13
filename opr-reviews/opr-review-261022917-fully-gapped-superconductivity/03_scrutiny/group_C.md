# Group C: Penetration depth and superfluid density

Re-read for this group: Sec. III.C (pp. 4-5) and III.D (pp. 5-7), Figs. 4(b)-(c), 5(a)-(b), Eqs. 8-12, Table I. Two short numerical checks were run (scripts in the run's scratch area, not part of the review):

- **Check 1 (λ(0) sensitivity).** Synthetic ρs(T) was generated from Eqs. 8-9 with 2Δ0/kBTc = 4.02 on 0.26 ≤ t ≤ 0.98 and converted to Δλ(T) with λ(0) = 101.9 nm. The same Δλ was then re-analysed with Eq. 12 and other λ(0) values and refitted with a single gap. λ(0) = 70.7 nm (the self-consistent value from the paper's Hc1 and ξ, B-09) gives 2Δ0/kBTc ≈ 3.46; 80.9 nm gives ≈ 3.65; 130 nm gives ≈ 4.46. All refits had rms deviations of 0.01-0.017 in ρs, below the visible scatter of Fig. 5(b).
- **Check 2 (power law vs exponential).** Synthetic Δλ(t) was generated from Eq. 10 (2Δ0/kBTc = 3.82, λ(0) = 101.9 nm) on 0.27 ≤ t ≤ 0.54, the range of Fig. 5(a), and set to zero at the lowest point. A free power law a·tⁿ + c fits it with n ≈ 3.1 and rms residual ≈ 0.4 Å, below the ≈1 Å scatter visible in Fig. 5(a); a pure T² law leaves ≈1.9 Å rms. Refitting the same synthetic data with λ(0) fixed at 70.7 or 80.9 nm gives 2Δ0/kBTc ≈ 3.33 or 3.52.

### C-01: ρs from Hc1(T), 2Δ0/kBTc = 3.467

**Claim (verbatim).** "Figure 4(c) represents the normalized ρs(T) and solid red line is the single gap s-wave fit. The fitting yields 2∆0/kBTc = 3.467 which is little bit smaller than the weak coupling limit of BCS prediction" (Sec. III.C, p. 5)

**Internal evidence.** Fig. 4(c) shows Hc1(T)/Hc1(0) for 0.3 ≤ t ≤ 1 with an s-wave curve through the points. The normalisation Hc1(0) = 391.83 Oe comes from the parabolic GL fit (Fig. 4(b)), so the ρs points inherit that extrapolation. The relation ρs ∝ Hc1 ignores the slow temperature dependence of ln κ in Eq. 7. With no data below 0.3 Tc, the flat low-T part that distinguishes a gap from nodes is not measured, and the fitted gap is set by the slope at intermediate T. Four significant figures are not justified; no uncertainty.

**Literature.** No source opened in this run addresses Hc1-derived superfluid density; that pinning and surface barriers bias the first-penetration field is this review's judgement, not a cited rule.

**Alternatives.** Any curve with similar curvature above 0.3 Tc (anisotropic gap, two similar gaps) would fit; the data do not discriminate.

**Standard practice.** P-11, P-29: fit range, uncertainties, residuals not given.

**Strongest reading.** Hc1(T) above 0.3 Tc is consistent with an s-wave form with 2Δ0/kBTc near the BCS value; the gap value is uncertain by an unquoted but probably large amount.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)-(c), Eqs. 6-9
- **Would settle it:** Hc1(T) data below 0.3 Tc with fit uncertainties.

### C-02: exponential Δλ fit, 2Δ0/kBTc = 3.82

**Claim (verbatim).** "As shown in Fig.5(b), the BCS model fits the experimental data very well. The fit gives a superconducting gap ratio of 2∆0/kBTc = 3.82, which is higher than the weak-coupling BCS value of 3.53." (Sec. III.D, p. 6)

**Internal evidence.** The fit is in Fig. 5(a), not 5(b) as the text says. It covers 0.27 ≤ t ≤ 0.54. Eq. 10 is a low-temperature asymptote, normally applied below ≈Tc/3 [C-003]; here only 0.27-0.33 lies in that range, and the rest of the window is where the asymptote is no longer accurate. λ(0) in Eq. 10 is the prefactor and is said to come "from the upper critical field analysis" (C-06), presumably the 101.9 nm that does not follow from the paper's own inputs (B-09). Check 2 shows that with λ(0) = 71-81 nm the same data give 3.33-3.52 instead of 3.82. The TDO calibration G is given as "2.27 /Hz" with no length unit and no description of how it was determined for a polycrystalline sample (C-07). No uncertainty.

**Literature.** Prozorov and Kogan [C-003] describe the "commonly accepted 'low-temperature limit' of ≈ Tc/3" for such fits; Prozorov and Giannetta [C-004] give Eq. 10's form as the s-wave low-temperature limit.

**Alternatives.** A power law with n ≈ 3 describes the same window equally well (Check 2).

**Standard practice.** P-31, P-33: fit restricted to T ≲ Tc/3 with data well below it; λ(0) uncertainty propagated. Neither was done.

**Strongest reading.** Δλ over 0.27-0.54 Tc rises steeply and is described by an activated form; the 3.82 value depends on λ(0) and the fit range and could be anywhere from ≈3.3 to ≈3.8 on the paper's own numbers.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Eq. 10, p. 6; B-09; C-003; C-004
- **Would settle it:** Δλ(T) measured to ≈0.1 Tc (e.g., in a ³He or dilution system), fitted below Tc/3 with λ(0) uncertainty propagated.

### C-03: Δλ is exponential and has no power-law dependence

**Claim (verbatim).** "For T < Tc, ∆λ(T) is best described by an s-wave BCS model and does not have any power law dependency with T, which is expected for a nodeless superconducting order parameter." (abstract)

**Internal evidence.** Eq. 11 introduces a general power law, but only a T² curve is shown in Fig. 5(a), and no fitted exponent n, residuals or goodness-of-fit numbers are given. In Fig. 5(a) the T² curve visibly misses the data below t ≈ 0.3 (it goes negative), so T² is worse than the exponential, and a T-linear law (line nodes) is plainly excluded by the strong upward curvature. But a free-exponent power law fits the same window as well as the exponential (Check 2: n ≈ 3.1, residual ≈ 0.4 Å). "Does not have any power law dependency" is therefore not shown. "For T < Tc" overstates the fit window, which ends at 0.54 Tc. The text also says "In contrast, an isotropic s-wave fit with an adjustable gap parameter ... reproduces the experimental data", implying a fixed-gap BCS curve failed; that curve is not shown.

**Literature.** Prozorov and Kogan [C-003] fit "the power-law with free pre-factor C and exponent n" alongside BCS forms and note that fully gapped states with pair-breaking scattering also give power laws approaching T²; they use large n "to designate ∼ exp behavior". The standard comparison is with free n, below Tc/3.

**Alternatives.** (i) Nodeless anisotropic gap or a small second gap: both give activated behaviour at these temperatures with a smaller effective gap, indistinguishable above 0.27 Tc. (ii) Point nodes with scattering (n ≈ 2): disfavoured by the T² misfit. (iii) Line nodes (n ≈ 1): excluded.

**Standard practice.** P-31, P-32 (free-n power law, T ≲ Tc/3): not done.

**Strongest reading.** Over 0.27-0.54 Tc, Δλ(T) is far from T-linear and fits worse to T² than to an exponential; this argues against line nodes and against a dirty point-nodal state, but does not distinguish a full gap from a steeper power law.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Eq. 11, p. 7; C-003
- **Would settle it:** a free-exponent fit with its n and residuals, and Δλ below ≈0.15 Tc where exponential and power laws separate.

### C-04: "strong evidence" for full gap, conventional s-wave

**Claim (verbatim).** "These results provide strong evidence that In2Bi is a fully gapped superconductor with conventional s-wave pairing symmetry." (Sec. III.D, p. 7)

**Internal evidence.** The "results" are the comparison in Fig. 5(a) (C-03). As shown there, the data exclude line nodes and make dirty point nodes unlikely, but do not distinguish a full gap from a steep power law, and a single exponential does not identify the order-parameter symmetry: an s± or anisotropic-s state is also fully gapped. "Conventional s-wave pairing symmetry" is a further inference that Δλ cannot make.

**Literature.** [C-003] (as C-03): fully gapped states with pair breaking also give power laws, so the exponent alone does not fix the pairing state.

**Alternatives.** Anisotropic or multigap nodeless states (see C-03); nothing in Sec. III.D excludes them.

**Standard practice.** P-7, P-8: a symmetry claim normally combines λ(T) to low T with a phase-sensitive or impurity-response test, or several thermodynamic probes to low T.

**Strongest reading.** Δλ above 0.27 Tc is consistent with a nodeless gap and disfavours line nodes. It is not strong evidence for conventional s-wave pairing.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 5(a), p. 7; C-003
- **Would settle it:** low-temperature Δλ (to ≈0.1 Tc) together with an impurity or irradiation series or a phase-sensitive probe.

### C-05: TDO superfluid density, 2Δ0/kBTc = 4.02, fully gapped

**Claim (verbatim).** "The superfluid density ρs(T) reveals a fully gapped superconductivity with a gap 2∆0/kBTc = 4.02." (abstract)

**Internal evidence.** Fig. 5(b) shows ρs(T) = [λ(0)/λ(T)]² from t ≈ 0.26 to 1, with a single-gap s-wave curve following the data closely. Two things limit it. First, ρs depends on λ(0); the paper says λ(0) comes from "the upper critical field analysis" (C-06), but λ cannot be obtained from Hc2, and the only λ(0) given (101.9 nm) does not follow from the paper's own Hc1 and ξ (B-09). Check 1 shows that with λ(0) = 71-81 nm the same Δλ data refit to 2Δ0/kBTc ≈ 3.5-3.65, i.e., close to weak coupling; so "4.02" is not a robust number. Second, the flat part below 0.26 Tc in Fig. 5(b) is the fitted curve, not data; above 0.26 Tc a single gap fits, but so would two gaps of similar size or a moderately anisotropic gap, as is usual for superfluid density above ≈0.3 Tc. The Δλ calibration for a polycrystalline pellet (C-07) is undescribed, and for granular samples [C-004] converts the response to λ with a model of the grain sizes, which the paper does not mention. ρs does not reach zero at Tc (≈0.05 tail in Fig. 5(b)), not discussed.

**Literature.** Prozorov and Giannetta [C-004]: "The determination of λ(0) itself is still a difficult problem"; for powder samples one needs the grain-size distribution.

**Alternatives.** Two-gap or anisotropic nodeless state; an error in λ(0) or G. Nothing in the paper tests these.

**Standard practice.** P-11, P-13, P-33: λ(0) uncertainty propagated, fit range and uncertainties stated, data to low T. Not done.

**Strongest reading.** Above 0.26 Tc, ρs(T) from TDO is consistent with a single nodeless gap whose size, given the uncertainty in λ(0), lies roughly between 3.5 and 4.0 in units of kBTc/2; "fully gapped" is consistent with but not demonstrated by these data alone.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 5(b), Eq. 12, p. 7; B-09; C-004
- **Would settle it:** an independently measured λ(0) (e.g., muSR or TDO with Al-coating) with its uncertainty, and ρs below 0.2 Tc.

### C-06: λ(0) "obtained from the upper critical field analysis"

**Claim (verbatim).** "where λ(T) = λ(0) + ∆λ(T) and λ(0) is the zero-temperature penetration depth obtained from the upper critical field analysis." (Sec. III.D, p. 7)

**Internal evidence.** Hc2 gives ξ, not λ (Eq. 5). The only λ in the paper comes from Hc1 via Eq. 7 (101.9 nm), which itself does not follow from the stated inputs (B-09). The value of λ(0) actually used in Eqs. 10 and 12 is never stated. Also, Δλ is measured relative to 1.6 K, so λ(1.6 K) is set equal to λ(0); for a gapped state the error is small.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-2, P-33: the absolute scale of ρs must be stated.

**Strongest reading.** Some λ(0), probably 101.9 nm from Hc1, was used; the description is wrong.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5 (Hc2 gives ξ), Eq. 7, p. 5, p. 7
- **Would settle it:** the λ(0) value and source used in Eqs. 10 and 12.

### C-07: TDO calibration G = 2.27 /Hz

**Claim (verbatim).** "The measured frequency shift, ∆F(T) was converted to change in the penetration depth as ∆F(T) = G∆λ(T), where G is a geometrical factor ... For our setup G = 2.27 /Hz." (Sec. III.D, pp. 5-6)

**Internal evidence.** The unit is incomplete (presumably Å/Hz, which makes G the inverse of the factor in the stated equation), and the paper gives no resonator frequency, filling factor, sample dimensions, or how G was obtained (calculated from geometry or by removing the sample). For granular samples, [C-004] treats the grains individually and averages over the grain-size distribution; a pellet calibrated as a solid slab would need justification. Δλ's absolute scale feeds ρs (C-05).

**Literature.** [C-004] describes calibration by moving the sample out of the coil in situ, and the geometric models used to convert frequency to λ.

**Alternatives.** An error of tens of percent in G scales all Δλ and shifts the ρs fit like an error in λ(0).

**Standard practice.** P-14: calibration described. Not done.

**Strongest reading.** Δλ is measured with a TDO; its absolute scale is not documented.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; C-004
- **Would settle it:** the calibration procedure and G with its unit and uncertainty.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05 (Table I, E-01); C-03 (E-03)
- Registry changes made in this phase: none
