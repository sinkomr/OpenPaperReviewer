# Group G: Mechanism and interpretation

Passages re-read: IV.A–IV.C (pp. 13–16), V (pp. 16–17). References [47] and [33] were read for this group (Phase 4 files ref_47.md, ref_33.md).

### G-01: Elastic constants, Zener ratio and biaxial moduli

**Check.** Recomputed from the quoted constants. Zener ratio 2 × 82.6/(262 − 156) = 1.56. Biaxial modulus (100) = C₁₁ + C₁₂ − 2C₁₂²/C₁₁ = 232 GPa. Biaxial modulus (111) = 6C₄₄(C₁₁ + 2C₁₂)/(C₁₁ + 2C₁₂ + 4C₄₄) = 315 GPa. All agree. The constants are close to commonly quoted room-temperature values for Ta; the source [72] was reached only at abstract level, which does not list the values. The inference that elastic-energy minimization would favour (100), which is not observed, follows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-02: α-Ta(111) net within 1.7% of sapphire a

**Check.** √2 × 0.331 nm = 0.468 nm; (0.4759 − 0.468)/0.4759 = 1.7%. The sapphire a-lattice parameter 0.4759 nm is the standard value. Alegria et al. give 1.9% for the same trigonal interface match [C-003].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-03: Oxygen dose arithmetic

**Check.** Recomputed. During deposition: 2 × 8.95 × 10¹¹ × 67 s = 1.20 × 10¹⁴ O cm⁻². The Ta(110) areal density is 2/(a²√2) = 1.29 × 10¹⁵ cm⁻², giving a ratio of 0.093. Before deposition: 2.5 × 10⁻⁹ Torr × 300 s = 0.75 L, and 2 × 3.58 × 10²⁰ × 2.5 × 10⁻⁹ × 300 = 5.4 × 10¹⁴ O cm⁻², which is 0.42 ML and 4.5 times the deposition-stage dose. All agree. The numbers inherit the caveat that the pressure is a pre-Ar reading (A-02, A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-04: Trace oxygen acts at nucleation, not by bulk incorporation

**Claim (verbatim).** "The sensitivity of the final 100 nm film orientation to such a small dose is consistent with oxygen modifying the earliest stages of nucleation or growth-front evolution rather than acting solely through bulk incorporation." (IV.A, p. 14)

**Internal evidence.** G-03 shows the dose is sub-monolayer and of order 200 ppm, so a bulk-concentration mechanism is unlikely if the dose is right. The temperature independence used as support (E-03) is only partly supported. The pre-deposition substrate exposure (0.4 ML-equivalent) is larger than the deposition-stage dose, which points to the substrate surface. No experiment separates the two: for example, dosing only before deposition, or only during it.

**Literature.** Not needed.

**Alternatives.** If the Ar or the heated stage contributes oxygen-bearing gas during sputtering at the 10⁻⁹–10⁻⁸ Torr level (A-03), the real supply differs from the one assumed. Gases other than O₂ admitted with the leak (H₂O, CO) are not excluded; RGA spectra are not shown.

**Standard practice.** A pre-dose-only versus deposition-only comparison would test the nucleation hypothesis directly (P-8, P-38).

**Strongest reading.** A small O₂ leak setting, corresponding to a sub-monolayer incident dose, switches orientation. That makes an interfacial or growth-front role plausible, but this has not been tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: IV.A pp. 13–14; II.A p. 5
- **Would settle it:** films grown with the O₂ dose applied only before deposition and only during deposition, at 500 °C

### G-05: ΔE comparable to O diffusion, consistent with oxygen transport (headline)

**Claim (verbatim).** "is comparable to the activation energy for oxygen diffusion in Ta, consistent with oxygen transport influencing phase selection." (Abstract)

**Internal evidence.** If ΔE = 1.07 ± 0.16 eV stood, it would indeed be comparable to 1.10 eV. But E-01 is Unsupported: its 700 °C input conflicts with Fig. 4, and the paper's plotted coefficients would give ≈ 0.3 eV. Even taken at face value, a two-point apparent energy agreeing with one of several ~1 eV processes in Ta growth is weak evidence for a mechanism. The Discussion says so itself ("consistent with, but does not establish", IV.B p. 15).

**Literature.** De Almeida et al. [C-001] report an activation enthalpy of 1.10 eV for oxygen diffusion in bulk polycrystalline Ta. It was measured by torsion-pendulum anelastic relaxation between 300 and 700 K, so the source supports the number. The paper applies it to 573–1173 K film growth, above the measured range, and acknowledges the extrapolation. Whether bulk lattice diffusion of interstitial O is the relevant process at a growing surface under a high O flux is an assumption.

**Alternatives.** Other thermally activated processes of similar energy (adatom diffusion, grain-boundary migration, β→α transformation during growth, oxygen desorption) could give the same apparent energy; the paper lists some of these. Temperature-dependent mosaic changes could bias the pole-density ratio. Substrate-temperature error changes the slope (A-07).

**Standard practice.** Testing a diffusion-controlled mechanism normally needs ΔE at several flux ratios, a deposition-rate dependence (the diffusion-length argument predicts a rate dependence), or isotope or oxygen-profile data (P-8).

**Strongest reading.** At the highest dose, β formation is suppressed at higher temperature, which is qualitatively consistent with many thermally activated processes, oxygen redistribution among them. No quantitative link to oxygen diffusion is established. Since the energy it compares (E-01) does not stand, this headline comparison does not stand either. No narrower form of it remains, so the severity is Critical (revised from Major in Phase 7).

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: III.E p. 11; IV.B p. 15; C-001
- **Would settle it:** ΔE measured at two or more further flux ratios and deposition rates, with a calibrated substrate temperature

### G-06: Oxygen diffusion lengths 5 nm – 1.6 µm

**Check.** Recomputed with D₀ = 2.03 × 10⁻⁵ cm² s⁻¹ and Eₐ = 1.10 eV over t = 67 s. The results are 5.4 nm (300 °C), 96 nm (500 °C), 0.52 µm (700 °C) and 1.6 µm (900 °C). All agree. Eₐ is confirmed by the abstract of [47] [C-001]. D₀ is not in the abstract and was not verified. The paper states that the values are extrapolated and qualitative.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### G-07: β-dominant onset lies between ratios 0.087 and 19

**Check.** No film below ratio 19 is β-dominant in any figure (D-04), and at 300 °C the 19 film is β-only. The transition is therefore bracketed by the two highest doses, as stated. The bracket spans more than two decades of flux ratio, and the paper says so.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-08: The agreement "supports a kinetic interpretation" (Conclusions)

**Claim (verbatim).** "Together with the estimated oxygen diffusion lengths relative to film thickness, this agreement supports a kinetic interpretation in which oxygen accumulation at the growth front favors β-Ta formation." (V, p. 17)

**Internal evidence.** The statement rests on E-01 and G-05, both Unsupported. It is also stronger than the Discussion's "consistent with, but does not establish" (IV.B, P-10). The diffusion-length comparison (G-06) is qualitative. It places the transition near 500–700 °C, which is where the β weight falls, but that coincidence does not test the mechanism.

**Literature.** Knepper et al. [C-004] report that oxygen inhibits the β→α transformation of β-Ta films and raises the temperature needed to complete it. That is consistent with a role of oxygen in stabilizing β, in a different stage (post-deposition anneal). It does not address growth-front accumulation.

**Alternatives.** As G-05.

**Standard practice.** P-8, P-10.

**Strongest reading.** Oxygen supply and temperature together control β formation in this series. A growth-front-accumulation mechanism is a hypothesis compatible with, but not tested by, the data.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, G-05
- **Basis:** paper: V p. 17 vs IV.B p. 15; C-004
- **Would settle it:** a deposition-rate series at ratio 19 and 600 °C (the diffusion-length picture predicts more β at higher rate at fixed flux ratio)

### G-09: Nucleation selection, and grain-boundary mobility at 900 °C

**Claim (verbatim).** "The weak temperature dependence of this preference from 300 to 700 °C is consistent with orientation selection during nucleation, while its reduction at 900 °C may reflect increased grain-boundary mobility." (V, p. 16)

**Internal evidence.** The premise (E-03) is only partly supported, because the 300 °C value conflicts between figures. The paper itself offers a second explanation, reduced oxygen coverage at 900 °C, and says the two "cannot be distinguished with the present measurements" (IV.A p. 14). As phrased ("consistent with", "may reflect"), the claim is a hypothesis without a test.

**Literature.** Structure-zone reviews [45], [69] were not opened.

**Alternatives.** Oxygen desorption or redistribution at 900 °C; temperature-dependent nucleation on the sapphire surface.

**Standard practice.** Post-growth anneals of trace-dose films grown at 700 °C to 900 °C (texture evolution with no change in nucleation) would separate grain growth from nucleation (P-8).

**Strongest reading.** The α(111) preference weakens at 900 °C; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: IV.A p. 14 ("These possibilities cannot be distinguished with the present measurements")
- **Would settle it:** a 700 °C trace-dose film annealed in situ at 900 °C, then measured by XRD

## Group G summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05 (G-08)
- Registry changes made in this phase: none
