# Group C: Transport at 10 K (Fig. 3)

Passages re-read: pp. 7–10; Fig. 3 and caption, panels cropped and enlarged.

### C-01: Ohmic contacts

**Check.** The insets of Figs. 3(b) and 3(e) show linear V–I from 0 to 0.16 mA for two contacts each, with no visible curvature at the reading resolution. This covers the currents used (0.05 and 0.1 mA). Whether the measurement is two- or four-terminal is not stated, which does not affect the ohmic claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** V–I curves are linear up to 0.16 mA, above the currents used.

### C-02: Transport exchange-bias shift at 10 K

**Claim (verbatim).** "The field shift indicated by the blue curve corresponds to the exchange bias field determined from transport measurements [22] at a temperature of 10 K." (p. 8)

**Internal evidence.** Read off Fig. 3(b): the two resistance maxima are at −0.19 ± 0.02 and +0.13 ± 0.02 kOe, centred at −31 ± 15 Oe; the blue dashed line is at −68 ± 10 Oe. The SQUID value at 10 K is 62.6 Oe (Fig. 2c). The dashed line therefore matches the SQUID value but not the centre of the transport features it is said to mark, and the text gives no transport value or extraction rule.

**Literature.** Ref. [22] (FMR and spin pumping in exchange-coupled bilayers) is cited for the method; only its record was checked.

**Alternatives.** AMR maxima mark the fields of maximum misalignment during reversal, which need not coincide with the coercive fields; this could explain a difference, but the paper does not discuss it.

**Standard practice.** A stated extraction rule and a value with uncertainty (P-3, P-18).

**Strongest reading.** The R(H) loop at 10 K is shifted to negative fields by a few tens of Oe, qualitatively consistent with the SQUID exchange bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. 2(c)
- **Would settle it:** the transport H_EB with its extraction rule and uncertainty.
- **Summary:** The R(H) features centre at −31 ± 15 Oe while the marked line sits at −68 Oe; the shift is qualitatively but not quantitatively shown.

### C-03: No MSHE-related resistance changes and smooth AMR at 10 K

**Check.** Figs. 3(c) and 3(d) show smooth R(H) to 70 kOe and a smooth cos²-like R(angle) with ΔR ≈ 6.6 Ω; no ripple is visible at the point-to-point scatter (≈ 0.05 Ω in Fig. 3c). The cross-reference to "the inset of Fig. 2(b)" for the maximum current points to a dM/dH inset; the V–I data are in Fig. 3(b). Note that only 0.1 mA was used at 10 K, so "even at the maximum applied DC current" refers to a single current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 3(c) and 3(d) are smooth at 10 K and 0.1 mA; the figure cross-reference is wrong.

### C-04: Strong exchange coupling suppresses self-oscillation at 10 K

**Claim (verbatim).** "At 10 K, the exchange coupling is sufficiently strong that no self-oscillation effects are observed." (p. 8)

**Internal evidence.** The observation (no oscillation at 10 K, C-03) is supported. The causal link to exchange-coupling strength is asserted: no measurement varies the exchange coupling at fixed temperature, and at 10 K only one current was used. H_EB at 10 K is 62.6 Oe, an effective field negligible next to the 4.5–70 kOe fields at which the 300 K ripple appears (Fig. 6), so a direct suppression by the exchange field is not evident from the paper's own numbers.

**Literature.** None cited.

**Alternatives.** The temperature dependence of any instrumental or thermal artefact; a difference between samples or cooldowns. Nothing excludes these.

**Standard practice.** A current series at 10 K, and samples with different exchange coupling (P-8, P-27).

**Strongest reading.** At 10 K and 0.1 mA no ripple is seen; why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c), 3(c), 3(d)
- **Would settle it:** R(H) at 10 K over a range of currents, compared with the 300 K data.
- **Summary:** The absence of oscillation at 10 K is shown; its attribution to strong exchange coupling is asserted.

### C-05: AMR amplitudes of the two samples

**Claim (verbatim).** "Specifically, the AMR amplitude at the IrMn3/Pt interface, ΔRIrMn3/Pt = R(π/2) – R(0) = 6.59 Ω is much smaller than that at the IrMn3/Py interface, ΔRIrMn3/Py = R(π/2) – R(0) = 0.0039 Ω corresponding to an amplitude ratio of approximately 1.69 x 105 %." (p. 9)

**Internal evidence.** Read off Fig. 3(d) (Py): ΔR = 380.6 − 374.0 = 6.6 ± 0.1 Ω. Fig. 3(f) (Pt): ΔR = 319.3895 − 319.3855 ≈ 0.004 ± 0.0005 Ω. The two values are assigned to the wrong samples in the sentence, which as written says 6.59 Ω is "much smaller" than 0.0039 Ω. The ratio is right: 6.59 / 0.0039 = 1.69 × 10³ = 1.69 × 10⁵ %. The intended statement (Pt amplitude much smaller) holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 3(d), 3(f); p. 9
- **Would settle it:** a corrected sentence with the labels exchanged.
- **Summary:** Figs. 3(d) and 3(f) give 6.6 Ω for Py and 0.004 Ω for Pt; the text swaps the labels, the ratio is right.

### C-06: The large ΔR comes from permalloy AMR

**Check.** ΔR/R = 6.6 / 377 ≈ 1.8% for the Py sample, of the size expected for a 6 nm Py film shunted by a 10 nm IrMn₃ layer, and the angular form in Fig. 3(d) is the cos² AMR form with the maximum for field along [010], the current direction implied by Fig. 3(c). The cited Ref. [41] is a review of antiferromagnetic spintronics and was not opened; the attribution rests on established knowledge of Py AMR, not on [41].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A 1.8% cos² angular MR with maximum for H ∥ I is the AMR of the Py layer.

### C-07: AMR of the Pt sample from IrMn₃ surface spins and nearly ferromagnetic Pt

**Claim (verbatim).** "In contrast, the AMR observed in Fig. 3(e) originates from the rotation of antiferromagnetic spins at the surface of IrMn3 [42]. ... The AMR behavior shown in Fig. 3(f) is attributed to magnetic moments at the IrMn3/Pt interface, where platinum behaves as a nearly ferromagnetic material due to the Stoner criterion [43]." (p. 9)

**Internal evidence.** Fig. 3(e) shows R(H) decreasing by 0.09 Ω over 70 kOe, identical for the three field directions, i.e. an isotropic field-dependent MR, not an angle-dependent AMR. Fig. 3(f) shows a 0.004 Ω two-fold angular signal. Neither panel distinguishes rotation of IrMn₃ surface spins from other origins. Two descriptions of the same Pt-sample signal are given (surface AFM spins; proximity-polarized Pt) without a test between them.

**Literature.** Ref. [43] is a study of a wedged permalloy/FeMn bilayer, by its title [C-025, metadata only], so it is unlikely to be about Pt and the Stoner criterion; not opened. That Pt is close to the Stoner criterion is well known, so the statement itself is plausible.

**Alternatives.** Spin Hall magnetoresistance of the IrMn₃/Pt bilayer; AMR of IrMn₃ itself through its small canted moment; ordinary MR of Pt. Nothing in the paper excludes them.

**Standard practice.** Angular scans in three orthogonal rotation planes, which separate AMR from spin Hall MR, and a Pt/Ti reference without IrMn₃ (P-6, P-8).

**Strongest reading.** The IrMn₃/Pt sample has a 0.004 Ω two-fold angular MR at 10 K and a 0.09 Ω isotropic negative MR to 70 kOe; their origin is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(e), 3(f)
- **Would settle it:** angular MR in xy, yz and xz rotation planes for IrMn₃/Pt and for a Pt reference film.
- **Summary:** The small Pt-sample MR is attributed in two different ways, with no measurement separating them from spin Hall MR.

### C-08: The NMSHE contributes to the AMR signal

**Claim (verbatim).** "These results indicate that the NMSHE contributes to the AMR signal but does not induce instability at this temperature." (p. 9)

**Internal evidence.** Nothing in Fig. 3 isolates an NMSHE contribution: a spin Hall contribution to the MR of a heavy-metal bilayer appears as spin Hall magnetoresistance, which would need the angular scans in the yz plane to identify, and these are not shown. "Does not induce instability" restates the smoothness of the curves (C-03).

**Literature.** None cited.

**Alternatives.** As for C-07.

**Standard practice.** As for C-07.

**Strongest reading.** At 10 K the IrMn₃/Pt sample shows a small smooth MR; an NMSHE contribution is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Blocked by:** C-07
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(e), 3(f)
- **Would settle it:** spin Hall MR geometry scans (yz rotation) on IrMn₃/Pt and on reference films.
- **Summary:** No measurement in Fig. 3 isolates an NMSHE contribution to the Pt-sample MR.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (C-04)
- Registry changes made in this phase: none
