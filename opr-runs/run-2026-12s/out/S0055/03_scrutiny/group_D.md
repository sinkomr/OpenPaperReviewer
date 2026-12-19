# Group D: Pulsed-current measurements, gap and derived parameters

### D-01: "record-high pulsed current of 380 mA"

**Check.** Ic(10 K) ≈ 0.385 A is shown (Fig. 3c). No comparison with other hydride critical-current measurements is given, and no reference. I did not look up the literature on critical currents in hydrides, so the superlative can be neither confirmed nor refuted here.

- **Headline:** no (descriptive; the gap values rest on the data, not on the label)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** a cited comparison with other critical-current measurements on high-pressure hydrides.
- **Summary:** a superlative with no comparison.

### D-02: the current-limiting phase is hexagonal XH9

**Claim (verbatim).** "in the hexagonal (La,Th)H9 bridges with Tc(offset) = 175 ± 2 K at 173 GPa" (Sec. 2.3, p. 6; abstract: "critical phenomena in P63/mmc-(La,Th)H9 at 173 GPa")

**Internal evidence.** XRD of DAC S3 at 173 GPa shows XH10 + XH9 + XH6 with unassigned peaks (Fig. 1c, Table S1). R(T) at 0.1 mA falls from ≈ 0.46 Ω near 230 K through a step at 190 K to zero at 175 K (Fig. 3b, S21a). The step at 190 K is attributed to XH9 ("hexagonal XH9 phase", Fig. 3b caption); points labelled "XH9 (onset)" appear in Fig. 5b. The picture of XH10 grains linked by XH9 bridges (Fig. 3d inset) is a drawing "proposed", with no image of the current path. The bridge is "2×7 µm2" or "less than 1.5×7 µm2" (p. 6, S3), cross-section "determined from the geometrical parameters".

**Literature.** None.

**Authors' best reply, from the paper.** On p. 3 XH9 forms "on edges of laser heated spots" and XH10 "in the center", so a current path from the electrodes to the central XH10 must cross XH9; XH9 has the lower Tc of the two phases. This makes XH9 a plausible limiter of the offset, as stated in the Strongest reading below, but it does not tie the measured Ic(T) to XH9: XH6 and unassigned phases are present in the same XRD (Fig. 1c), and grain boundaries are named by the paper itself as limiting Jc (p. 6).

**Alternatives.** The zero-resistance onset at 175–190 K could belong to XH6 or to an unassigned phase, or to granular weak links of XH10 grains; Tc(XH9) from Table S3 (onset 190 K) differs from XH10 (225 K), consistent with the idea that XH9 sets the offset, but this is consistent with other assignments too. The paper's own remark that "the experimental critical current in polycrystalline samples is always underestimated due to intergranular barriers" suggests grain boundaries, not a phase, may set Ic.

**Standard practice.** Link the transport signal to a phase by a measurement (a sample made predominantly of one phase, or spatially resolved XRD and transport on the same bridge) (P-8, P-13).

**Strongest reading.** The sample's zero-resistance state sets in at 190 K and is complete at 175 K; the phase that sets it is probably XH9 (it has the lowest Tc among the main phases), but the pulsed-current data are from a mixed-phase bridge of unmeasured geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 3b, 3d inset, 5b, S3, Table S1, S3
- **Would settle it:** pulsed-current data on a sample that XRD maps as XH9 only, or XRD mapping on the same bridge.
- **Summary:** XH9 is the most plausible limiter but nothing ties the critical current to it.

### D-03: Δ(0) = 37 ± 4.5 meV, 2Δ(0)/kTc = 4.9 ± 0.6

**Claim (verbatim).** "Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6" (Abstract, p. 1; p. 6; Conclusions, p. 11)

**Internal evidence.** The values are fit parameters of Jc(T) (Fig. 3d) with a self-field model (Eq. S1–S4), where "Tc, 2Δ(0)/kBTc and a are fitting parameters" (S4). The ratio 4.9 gives Δ = 37 meV only for Tc = 175 K (2×37 meV/(k×175 K) = 4.9; with Tc = 190 K, Table S3 onset, the same Δ gives 4.5, calc/checks.py). The origin of ±4.5 meV and ±0.6 is not given. The Jc(T) data come from one sample, taken in sequence from 178 K down to 10 K; R(T) changes irreversibly during the series (normal-state R at 240 K falls from 0.47 to 0.30 Ω, Fig. S24d). The V–I curves jump to 10–60 mV at Ic (Fig. 3c); whether this is a thermal quench of a heated contact or a depairing limit is not examined. The paper states that Jc is "underestimated due to intergranular barriers" (p. 6) and that the two-gap model fits better (p. 7). The amplitude uses a cross-section that differs between places (D-05). Reading Fig. 3d (reading ±0.05×10^10 A/m2), the single-gap curve lies above the data between 70 and 110 K by about 0.05–0.08×10^10 A/m2.

**Literature.** The method was validated on "high-quality, weak-link-free thin films"; where Jc is lowered by "impurities, weak links or misalignment", the inferred length differs from the measured one [C-008]. The paper's own sample is the second case.

**Alternatives.** The T-dependence of a weak-link-limited or thermally limited Ic (Josephson-type, heating of a contact) is smooth and gap-like but is not a measure of the intragrain gap; with three free parameters and noisy normalisation a range of ratios fits equally well.

**Standard practice.** An independent spectroscopic gap (tunnelling), or the same method on a sample shown to be weak-link free, with fit uncertainties and a stated Tc (P-3, P-26, P-27).

**Strongest reading.** The narrower statement that is established: an isotropic-s-wave fit of the Jc(T) of one mixed-phase, partly degraded sample returns 2Δ(0)/kTc ≈ 4.9 (Tc = 175 K), a value in the range expected for strong coupling. It is a model parameter, not a measured gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. 3c–d, S3–S4, S20; C-008
- **Would settle it:** a tunnelling or another spectroscopic gap on the same phase, or the Jc(T) analysis on a sample shown weak-link free with uncertainties from the fit.
- **Summary:** established only as a fit parameter, outside the weak-link-free conditions for which the cited method was validated and which the paper says its sample does not meet.

### D-04: "a single superconducting gap"

**Claim (verbatim).** "the experimental determination of a single superconducting gap within s-wave model" (Abstract, p. 1)

**Internal evidence.** Fig. 3d shows a single-gap curve (2Δ/kTc = 4.9) and a two-gap curve (2ΔL/kTc = 4.6, 2ΔS/kTc = 1.3, α = 0.9 ± 0.2). The text says the two-gap model "fits the measured Jc(T) data somewhat better" and that deviation "can also be caused by partial degradation of the sample" (p. 7). Fig. S24d documents degradation. The two-gap fit has more free parameters, so a better fit is expected; with the noise and systematic effects in D-03 the data cannot decide. The abstract says "a single gap" was determined.

**Strongest reading.** A single-gap model reproduces Jc(T) within about 0.1×10^10 A/m2, and so does a two-gap model, which fits a little better; whether the sample has one or two gaps is not determined.

- **Headline:** no (the descriptor "single" of the gap result, which D-03 carries as the headline; settled here, see the registry)
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3d, S20
- **Would settle it:** a gap measurement with energy resolution (tunnelling) or a quantitative model comparison with uncertainties.
- **Summary:** the paper's own better fit is two-gap, and the data cannot separate the two.

### D-05: ΔC/C, λL(0) and κ

**Claim (verbatim).** "the heat capacity jump ΔC/C = 0.8 ± 0.1, and the London penetration depth λL(0) ≤ 220 ± 20 nm (upper estimate, Figure 3d)" (p. 6)

**Internal evidence.** With the form of Eq. S1 I read (Φ0(ln κ + 0.5)/(4πμ0λ³) times [(λ/a)tanh(a/λ) + (λ/b)tanh(b/λ)], a = 3.5 µm, b = 1 µm, ξ = 2.73 nm) the plotted Jc = 1.95×10^10 A/m2 gives λ = 204 nm, in line with 220 ± 20 nm (calc/lam_area.py). The plotted Jc corresponds to a cross-section of 18.2–18.5 µm2 (Ic/Jc at 20 and 90 K), while the paper states 14 µm2 (2×7) and, in the SI, less than 10.5 µm2 (1.5×7). With 14 µm2, Jc(10 K) = 2.75×10^10 A/m2 and λ = 168 nm; with 10.5 µm2 and b = 0.75 µm, λ = 163 nm, both outside 220 ± 20 nm. The ± has no stated origin. The stated limit "≤ 220 nm" survives (a smaller λ satisfies it). ΔC/C = 0.8 is a fit parameter; for a gap ratio of 4.9 a thermodynamically consistent strong-coupling superconductor has ΔC/γTc well above the weak-coupling value 1.43 (scaling as ratio² gives about 2.7), so 0.8 is inconsistent with 4.9, which points to a Jc(T) shape not set by the intragrain gap (calculation, assumption: gap-ratio scaling).

**Strongest reading.** λL(0) ≤ 220 nm is an upper bound that holds, and the uncertainty is understated; ΔC/C = 0.8 is not consistent with the stated gap ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3c–d, S3; calc/lam_area.py
- **Summary:** the bound holds; the ± and ΔC/C are not credible as stated.

### D-06: Fermi velocity

**Check.** vF = πΔ(0)ξ(0)/ħ = π × 37 meV × 2.73 nm/ħ = 4.82×10^5 m/s (calc/checks.py), as stated. It combines a Jc-fit gap with an extrapolated GL coherence length; I did not open [33] and cannot confirm that this value is typical for superhydrides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** arithmetic reproduces; "typical" is not checked.

### D-07: agreement with Eq. 1, H3S and theory

**Check.** Eq. 1 with Tc = 175 K and ωlog = 707–1075 K gives 40.9 and 36.5 meV, as stated (calc/checks.py). For H3S the cited experiment gives 2Δ ≈ 60 meV, Δ ≈ 30 meV [C-009], against 41 meV from Eq. 1: 37% higher, not obviously "acceptable agreement". With H3S at Tc ≈ 200 K (abstract of [C-010]; the Tc of the measured sample is not in [C-009]), the measured ratio is 2Δ/kTc = 60/17.2 ≈ 3.5, smaller than 4.9. The paper's DFT (Fig. S29) gives Tc = 185 K for LaThH20 and 157 K for LaThH18, below the measured 225 K and 175–190 K onsets, and the "agreement" in the conclusions is for λ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. S29; C-009; C-010
- **Summary:** Eq. 1 reproduces; the H3S comparison is 41 against 30 meV.

### D-08: Bc1(0) = 166 G > Bp(0)

**Claim (verbatim).** "which gives the lower estimate of Bc1(0) = 166 Gauss > Bp(0)" (Sec. 2.3, p. 7)

**Internal evidence.** Eq. 2 with λL = 220 nm and ξ = 2.73 nm gives 166 G (calc/checks.py; 0.0166 T). On p. 9 the paper gives "Bp(0) ≈ 0.18 ‒ 0.25 Tesla", i.e. 1800–2500 G; recomputing Bmax × Tc/(2ΔT) with the stated inputs (200–400 G, 203–214 K, 14–17 K) gives 0.12–0.29 T. The inequality fails by a factor of 7 to 15 on the paper's own numbers; with λL smaller (168 nm) Bc1 is 269 G (284 G at 163 nm), still below Bp.

**Alternatives.** A units error in Bp or a different Bp meant (for example in G, not T) would be needed; none is indicated.

**Strongest reading.** Bc1(0) ≈ 166 G is smaller than the stated Bp(0).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7 (Bc1), p. 9 (Bp), Eq. 2
- **Summary:** 166 G is below the paper's own Bp of 1800–2500 G.

### D-09: Bloch–Grüneisen, ωlog and λ

**Claim (verbatim).** "Using the Bloch-Grüneisen formula, we can estimate the Debye temperature TD = 1300 K" (Sec. 2.3, p. 5)

**Internal evidence.** The fit in Fig. S22a covers 240–300 K, where R rises from 0.47 to 0.54 Ω almost linearly; at T/TD ≈ 0.2 the BG function is only slightly curved, so TD is weakly constrained and no uncertainty is given. ωlog = 0.827 TD is not sourced. The Allen–Dynes inversion with λ = 2.45, ωlog = 1075 K, μ* = 0.1 gives 175 K in the plain formula and 205–223 K with the strong-coupling corrections f1 f2 (formulas recalled, source not opened [C-012]) (for ωrms/ωlog = 1.0–1.3; calculation), to be compared with the onset of 225 K; the paper does not say which was used. The DFT λ of 2.17 (H10) and 2.55 (H9) (Fig. S29) are for ordered half-substituted cells.

**Strongest reading.** An estimate of TD ≈ 1300 K, λ ≈ 2.45 with unquantified uncertainty and an unspecified Allen–Dynes variant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S22a, S29, p. 5
- **Summary:** an estimate from a 60 K window with no uncertainty.

### D-10: field penetrates the whole sample (no Meissner effect expected)

**Claim (verbatim).** "This excludes the possibility of complete displacement of the magnetic field from the volume of a microscopic hydride sample (the Meissner effect)." (Sec. 2.3, p. 7)

**Internal evidence.** The argument takes grains "smaller than 20‒30 nm [36]" against λL ≤ 220 nm. No grain size is measured for these samples; the Williamson–Hall and Scherrer analysis is for XH4 only. Fig. 1a peaks have widths of order 0.1–0.2° (reading ±0.05°) at λ = 0.486 Å, which by the Scherrer relation would correspond to domains of order 100 nm or more (speculation; instrument broadening not removed). The same paper treats the current-carrying path as continuous 2×7 µm XH9 "bridges" with λL ≤ 220 nm; a continuous region of that size ≫ λL would shield. [36] could not be matched to a record.

**Strongest reading.** If grains were smaller than λL, field would penetrate; that they are is not measured here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. 1a, Fig. 3d inset
- **Would settle it:** grain size of the superconducting phase from TEM or peak-width analysis, and a magnetisation measurement.
- **Summary:** asserted from an uncited, unmatched reference; the paper's own bridge picture points the other way.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (for D-04, D-05, D-06, D-07)
- Registry changes made in this phase: D-04 changed from headline to non-headline (the abstract's headline result is the gap value, D-03; "single" is its descriptor)
