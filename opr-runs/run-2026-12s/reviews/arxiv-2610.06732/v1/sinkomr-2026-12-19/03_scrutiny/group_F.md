# Group F: Hall effect and anomalous Hall analysis

### F-01: Irreversible Hall response at low T

**Check.** Fig. 8a, b (raw ρyx, H ∥ c) shows hysteretic structure of amplitude ≈ 0.6–0.9 µΩ cm below 1.5 T. The same panel has ρyx ≈ −8.6 µΩ cm at +9 T and ≈ −3.6 at −9 T, so the part even in H is ≈ −6.1 and the odd part ≈ −2.5 µΩ cm. The even part is 17% of ρxx (35.3 at +9 T; Fig. 7e). A mirrored effect is visible in ρxx: its values at ±9 T differ by ≈ 0.9 µΩ cm (35.3 and 36.2), an odd part ≈ 0.45 = 0.18 × 2.5, so a mixing fraction of ≈ 0.17–0.18 acts in both channels. In the hysteretic window ρxx itself changes by ≈ 4–6 µΩ cm (Fig. 7e); × 0.17 this puts ≈ 0.7–1.0 µΩ cm of longitudinal signal into ρyx, the size of the hysteretic features. Antisymmetrization cannot remove it there, since ρxx(H) is not even in that range (the paper says so, p. 8). So the structure in Fig. 8a, b is not shown to be Hall signal. The paper's AHC at 2–5 K uses only the reversible range above 2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a, b; Fig. 7e; Sec. III p. 8–9
- **Would settle it:** Hall bars with a symmetric contact geometry, or the leakage coefficient measured in a paramagnetic state and subtracted using ρxx(H) on the same sweep.
- **Summary:** The raw transverse signal is hysteretic, but its size matches a ≈ 17% ρxx admixture, so a Hall origin is not shown.

### F-02: Anomalous Hall contribution of 500 S cm⁻¹

**Claim (verbatim).** "the anomalous Hall contribution of 500 S cm−1 is observed corresponding to the field-induced transitions." (Sec. IV, p. 11)

**Internal evidence.** Fig. 8d: σyx for 2–5 K above 2 T is linear, ≈ 850 S cm⁻¹ at 2 T to ≈ 1520 at 6 T (slope ≈ 168 S cm⁻¹ T⁻¹). Intercept at B = 0: 850 − 2 × 168 = 514 S cm⁻¹, in agreement with Fig. 8g (≈ 495 at 2 K). The ordinary part is cross-checked: the antisymmetrized ρyx of Fig. 8a has ≈ 0.9 µΩ cm at 2 T and ≈ 1.8 µΩ cm at 6 T (slope ≈ 0.22 µΩ cm T⁻¹; Phase 7 re-read), which over ρxx² (≈ 34 µΩ cm)² gives ≈ 0.9/34² × 10⁶ ≈ 780 to 1.8/35² × 10⁶ ≈ 1470 S cm⁻¹, matching the 850 and 1520 S cm⁻¹ of Fig. 8d to within ≈ 10%, the reading precision (ρxx rises with field, so the slope of σyx is lower than slope/ρxx²). At 7 K, ρAyx ≈ 0.5 µΩ cm (Fig. 8f) over ρxx² (34 µΩ cm)² gives ≈ 430 S cm⁻¹, matching Fig. 8g. So the value is internally consistent. Two cautions. (1) The AHC taken from the scaling fit of Fig. 8h is 0.083/(34.4 × 10⁻⁶ Ω cm) − 2036 ≈ 377 S cm⁻¹ at 2 K (Fig. 8i total ≈ 380); the paper's round numbers ≈ 2500 and ≈ 2000 (p. 10) differ by 500, but the fitted values differ by 377, so two values, 380 and 495, appear for the same quantity. (2) No uncertainty is given. σyx ∝ L²/(w² t) from ρyx = V t/I and ρxx = V w t/(I L); with ±10% on each dimension of a 1–2 mm crystal with painted contacts, σyx carries about ±30% (my estimate); the two values differ by 26%, within it.

**Literature.** Methods follow [9] (C-002).

**Alternatives.** Admixture of ρxx is removed in the reversible range, since the even part cancels (F-01); the part of the signal that is an ordinary Hall term is subtracted by the linear fit of σyx.

**Standard practice.** An AHC is quoted with an uncertainty and its geometric factors (P-3, P-4, P-5).

**Strongest reading.** At 2 K the field-polarized state has an anomalous Hall conductivity of 380–500 S cm⁻¹, about ± 30% from the geometry, extracted above 2 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8d, g, h, i; C-002
- **Summary:** An AHC of ≈ 400–500 S cm⁻¹ recomputes from Fig. 8d; two values (380 and 495) and no uncertainty are given.

### F-03: Magnetic origin of the AHE (7 K fit)

**Check.** Fig. 8f: ρyx = R0 H + Rs M with M(H) at 7 K reproduces the step and the linear background with two parameters. A step in ρyx that follows M is a magnetic effect; the fit does not separate an anomalous term from a change in the ordinary Hall coefficient between the AFM and polarized states (F-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The step in ρyx follows M(H), so the Hall step is magnetic in origin.

### F-04: Quadratic term of ≈ 2000 S cm⁻¹

**Claim (verbatim).** "The quadratic contribution reaches a magnitude of ≈ 2000 S cm−1 , indicating a substantial contribution from the intrinsic and side jump mechanism." (p. 10)

**Internal evidence.** B = 2036 ± 41 S cm⁻¹ (Fig. 8h). The eight points are the temperatures 2–25 K of Fig. 8i; ρxx = |A|/σskew read from Fig. 8i runs from 34.4 (2–3 K) through 36.2 (20 K) to 38.0 µΩ cm (25 K). A = −0.083 is an extrapolation to ρxx = 0 from a width of 3.6, 9.5 widths away; the terms nearly cancel (−0.083 against Bρxx = +0.070 at 34.4), and ±41 is a statistical error. (1) The AHC falls from ≈ 495 to ≈ 225 S cm⁻¹ between 2 and 20 K (Fig. 8g) while ρxx rises 5%: a power law needs n ≈ −15 (≈ −9 for the fit's own totals of Fig. 8i, 380 to 149 S cm⁻¹ over 2–25 K, ρxx +10%). (2) The 20 and 25 K points, the latter setting the width of the range, lie at or above TN = 19 K. The Zeng et al. analysis in [9] (C-002) divides ρAH by M(T); Fig. 8h does not, but M(4 T) changes by ≤ 13% (Fig. 4c), about −10% in B (my refit). (3) B scales as 1/s² for a scale error s in ρxx: 20% gives −30%.

**Literature.** [40] and [9] describe the decomposition, not that a fit over a 10% range determines A and B (C-001, C-002).

**Strongest reading.** A large positive quadratic and a large opposite linear coefficient; with ρxx spanning 10% the separation is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8g, h, i; C-001; C-002
- **Would settle it:** scaling over a much wider ρxx (several samples), with ρAH/M against ρxx.
- **Summary:** The fit returns B ≈ 2000 S cm⁻¹ but ρxx spans only 10%, the intercept is a 9× extrapolation and the range crosses TN.

### F-05: Skew scattering ≈ 2500 S cm⁻¹ and net ≈ 500 S cm⁻¹

**Claim (verbatim).** "In contrast, the contribution of skew scattering reaches ≈ 2500 S cm−1 . The skewscattering and quadratic contributions have opposite signs and largely compensate each other, resulting in a net anomalous Hall conductivity of approximately 500 S cm−1 ." (p. 10)

**Internal evidence.** From A and ρxx: |σskew| = 0.083/34.4 µΩ cm = 2413 S cm⁻¹ (Fig. 8i shows ≈ 2400) and the net is 2413 − 2036 = 377 S cm⁻¹ (Fig. 8i ≈ 380), not 500; the "≈ 2500" and "≈ 2000" are round numbers whose difference is 500. A skew term of 2413 S cm⁻¹ at σxx = 1/34.4 µΩ cm = 2.9 × 10⁴ S cm⁻¹ is an anomalous Hall angle σskew/σxx of 8%. The theory the paper cites puts skew scattering as the leading term only for σxx above ≈ 10⁶ S cm⁻¹ and has it decay in dirtier metals ([40]: skew scattering "rapidly decays" and the total "nearly merges into the intrinsic value"; [9]: intrinsic regime 10⁴–10⁶ S cm⁻¹; C-001, C-002). A Hall angle of 8% is outside what those sources describe for this conductivity (the 4f moments of Tb could produce skew scattering of unusual size, but nothing is shown for it). The sign statement is consistent with Fig. 8h.

**Literature.** As above; "Supports in part" for [40] and [9].

**Alternatives.** The large terms may be fitting artefacts (F-04).

**Standard practice.** As F-04.

**Strongest reading.** The fit has a large negative linear and a large positive quadratic term whose sum is ≈ 380 S cm⁻¹ (not 500); their physical meaning is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Fig. 8h, i; p. 10; C-001; C-002
- **Would settle it:** as F-04, plus an independent estimate of the skew scattering (for example from the dependence of the AHC on residual resistivity).
- **Summary:** The fit sums to 380, not 500, and an 8% skew Hall angle at 2.9 × 10⁴ S cm⁻¹ is at odds with the cited theory.

### F-06: Side-jump estimate ≈ 3.5 S cm⁻¹

**Check.** e²/h = 3.874 × 10⁻⁵ S; divided by a = 11 × 10⁻⁸ cm gives 352 S cm⁻¹; times ϵso/EF = 10⁻² gives 3.5 S cm⁻¹, as stated. The ratio is an assumption ("for a conventional metallic system"); [40] gives 10⁻³–10⁻². Even at 10⁻¹ the estimate is ≈ 35 S cm⁻¹, far below 2000, so the order-of-magnitude statement that the side jump is small survives. It does not show that what remains is intrinsic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The estimate recomputes and survives a ten-fold change of the assumed ratio.

### F-07: Intrinsic contribution, Berry curvature and momentum-space topology

**Claim (verbatim).** "A significant intrinsic contribution to the anomalous Hall conductivity is observed, highlighting the Berry curvature effects arising from the system’s momentum-space topology." (Abstract)

**Internal evidence.** The only evidence is the scaling fit of Fig. 8h and the side-jump estimate (F-04, F-05, F-06); there is no band-structure calculation, no ARPES, no Nernst or other independent probe. Further points. (1) Fig. 8i draws the "intrinsic" contribution as a constant (≈ −2040 S cm⁻¹) because it is the fit parameter B, independent of T by construction; it is not a measurement. (2) The magnitude: B = 2036 S cm⁻¹ is about 5.8 e²/(h a) (352 S cm⁻¹ for a = 11 Å) and 9 e²/(h c) (219 S cm⁻¹ for c = 17.7 Å), and above the 10²–10³ S cm⁻¹ that [40] quotes for the intrinsic regime; the large 106-atom cell makes this less likely, not more. (3) The Hall data come from the field-polarized state, so the AHE is of a forced ferromagnet, as the introduction says; the AFM state is not probed. (4) Alternatives not excluded: skew scattering from 4f moments; a change of the ordinary Hall coefficient or Fermi surface when the AFM zone folding is removed at the metamagnetic transition, which gives a step in ρyx at M(H) that the two-parameter fit of Fig. 8f cannot separate from an anomalous term; the M(T) and spin-fluctuation dependence near TN (F-04). (5) The text's own wording is "consistent with an intrinsic mechanism" (p. 10), weaker than the abstract's "is observed". (6) The authors' best reply, that σxx ≈ 2.9 × 10⁴ S cm⁻¹ lies in the regime (10⁴–10⁶ S cm⁻¹) where [9] takes the intrinsic term as dominant and the net AHC is of the intrinsic scale of [40], makes an intrinsic part plausible, not shown: [9] says "there is no firm understanding of the limits of this simplifying assumption" and the paper's own fit puts 2400 S cm⁻¹ in skew scattering; [40] likewise says that intrinsic dominance "is realized within the usual clean metal" for εSO/EF ∼ 10⁻³–10⁻², for dilute impurities and not for a lattice of 4f moments.

**Literature.** [40]: "Supports in part" (decomposition and side-jump size, not the reading of B as intrinsic); [9]: "Supports in part" (C-001, C-002).

**Alternatives.** As in (4); none is excluded by a measurement (P-8).

**Standard practice.** An intrinsic Berry-curvature attribution is normally supported by a calculated σxy from the band structure compared with the measurement, and by a scaling over a wide ρxx range (P-13, P-26).

**Strongest reading.** A sizeable AHC (≈ 400–500 S cm⁻¹ at 2 K) is present in the field-polarized state; a scaling fit assigns a large quadratic part to it, with a large opposite linear part. Whether any part is intrinsic is not established, and Berry curvature or topology is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8h, i; Eq. 7; p. 10; C-001; C-002
- **Would settle it:** a band-structure calculation of the intrinsic σxy for the polarized state compared with 400–500 S cm⁻¹, with scaling over a wide ρxx range and normalized by M.
- **Summary:** The "intrinsic" term is a fit parameter over a 10% ρxx range; no band structure or independent probe supports Berry curvature.

### F-08: Quadratic term consistent with the topological band structure

**Check.** As F-07: no band structure is shown or calculated, so "the topological band structure" is asserted; the logic is that the side jump is small and therefore the quadratic term is intrinsic, which leaves out the other alternatives and the weakness of the fit (F-04). "Consistent with" is a weak form, but the sentence presents the band structure as a fact.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: p. 10; Fig. 8h, i; C-001
- **Would settle it:** as F-07.
- **Summary:** A topological band structure is asserted without any band-structure evidence, on the strength of the fit of F-04.

### F-09: AHE in an AFM arising from the field-induced polarized state

**Check.** The Hall step and the AHC appear with the metamagnetic transition and the saturated moment (Fig. 8a–g); the AFM state itself is not shown to have a Hall signal, and the paper does not claim it. The attribution is the simplest one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Hall step coincides with the polarization of the moments.

## Group F summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-04, F-05
- Registry changes made in this phase: none
