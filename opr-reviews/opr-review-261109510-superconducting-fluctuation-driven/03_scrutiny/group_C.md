# Group C: Magnetoconductance regimes

Re-read: pp. 4–6, Eqs. 8–18, Fig. 2 at 250 dpi, Fig. S2 at 300 dpi, Fig. S6. References read: [5] (ref_5.md), [34] (ref_34.md), [48] (ref_48.md, abstract only).

Recomputed quantities used below:
- e²/(πh) = 12.3 μS; e²/h = 38.7 μS.
- Bφ = ħ/(4eℓφ²): 0.34 T (ℓφ = 21.9 nm, 80 K), 0.22 T (27.5 nm, 82 K), 0.14 T (34.8 nm, 90 K).
- HLN at 82 K, B = 0.8 T, α′ = 0.85: ΔG ≈ −0.85 × 12.3 μS × [ψ(½ + Bφ/B) − ln(Bφ/B)] ≈ −2.8 μS, matching Fig. 2(f) (≈ −2.6 μS) to within 10%.
- Eq. 13: D = πkBTc/(2γeBc2(0)) ≈ 5.1 × 10⁻³ m²T/s ÷ Bc2(0) for Tc = 66.5 K, i.e. 1.0 × 10⁻⁴ (50 T) to 3.4 × 10⁻⁵ m²/s (150 T).
- D = ℓφ²/τφ: 1.9 × 10⁻⁴ m²/s at 68 K (ℓφ = 277.8 nm, τφ ≈ 4 × 10⁻¹⁰ s); 2.0 × 10⁻⁵ m²/s at 78 K (ℓφ = 28.0 nm, τφ ≈ 4 × 10⁻¹¹ s), taking the endpoints of the τφ range in the text.
- Maximum single-layer 2D AL conductance at 68 K: e²/(16ħε) with ε = ln(68/66.5) = 0.022, ≈0.68 mS per square.

### C-01: cusp across a broad temperature range

**Claim (verbatim).** "A pronounced low-field cusp in the magnetoconductance (MC) is observed across a broad temperature range, spanning the superconducting transition region and persisting to temperatures well above 𝑇𝑐 ." (p. 4)

**Internal evidence.** In B08D a sharp cusp is clear at 68 and 72 K (Fig. 2b, c) and in Fig. 2(a) at ≈60–75 K. At 78 K (Fig. 2d) the top is already rounded. At 80, 82 and 90 K (Fig. 2e–g) the MC is a smooth dome of 1–9 μS with no cusp at B = 0. This is consistent with HLN with Bφ ≈ 0.14–0.34 T, which is quadratic below Bφ. In B18 cusps appear to ≈100 K (Fig. S2b), i.e. T/Tc ≈ 1.31.

**Strongest reading.** A sharp low-field cusp is present from just above Tc to T/Tc ≈ 1.17 (B08D) or ≈1.31 (B18). Above that a weak, rounded negative MC remains.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a–g); Fig. S2
- **Would settle it:** the low-field derivative dΔG/dB near B = 0 at each temperature, or the same field scale for all panels.

### C-02: Fermi-surface reconstruction unlikely

**Check.** The claim is hedged ("suggests", "cannot be completely ruled out"), and its evidence, R(T) without CDW-like anomalies (Fig. 1d, S3a), supports that hedged form.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: 2D regime from ℓφ ≫ thickness

**Claim (verbatim).** "Since the phase coherence length extracted from the MC analysis at 68 K (𝓁𝜙 ≈ 277 nm) is much larger than the film thickness ... the BSCCO thin film can be treated as a quasi two-dimensional superconductor." (p. 5)

**Internal evidence.** ℓφ = 277.8 nm at 68 K is indeed about eight times the 35-nm thickness. But that value comes from the SF fit near Tc. In the window where the 2D HLN form is applied, the fitted ℓφ is 21.9–34.8 nm (Fig. 2e–g), at or below the film thickness. So the 2D condition ℓφ ≫ t, which HLN requires, does not hold there (P-29). For superconducting fluctuations the relevant length is the GL coherence length against the layer spacing, not ℓφ. The paper also quotes τ ≈ 1.8 × 10⁻¹⁵ s and τφ ≈ 2.4 × 10⁻¹⁰ s here, which differ from B-01's values.

**Alternatives.** Anisotropic 3D (Lawrence–Doniach) fluctuations, and 3D WAL in the 80–90 K window.

**Strongest reading.** At 68–72 K the SF-fit ℓφ exceeds the thickness. 2D applicability of HLN at 80–90 K is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2(b, e–g)
- **Would settle it:** MC with in-plane field, or a 3D WAL fit, at 82–90 K.

### C-04: HLN describes 82–90 K (headline, functional form)

**Claim (verbatim).** "The ∆𝐺(𝐵) curves in the temperature range of 90–82 K are well described by the HLN model, as shown in Figs. 2(g) and 2(f), yielding excellent agreement with the experimental data." (p. 5)

**Internal evidence.** Fig. 2(f, g) show close agreement within ±0.8 T at 82 and 90 K, the only two temperatures shown in this window. My HLN recomputation at 82 K reproduces the plotted magnitude. In Fig. S6 the residual at 82 K is ≤0.05 μS against a signal of ≈2.6 μS. The fit window (±0.8 T) is narrower than the measured range (±1.5 T), and the fit is not shown outside it. ΔG is in siemens of the device, not per square. Since the device L/W is not given, α′ is not in the units HLN assumes (P-24), though that does not affect the fit's shape.

**Literature.** HLN is the standard 2D form [C-001 uses it the same way for TiN].

**Alternatives.** As a description, none is needed. What the shape means is judged in C-05 and C-12.

**Standard practice.** Show residuals at all temperatures and over the full field range (P-47).

**Strongest reading.** At 82 and 90 K (B08D), the small negative MC is well described within ±0.8 T by the two-parameter HLN form.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f, g); Fig. S6

### C-05: WAL from spin–orbit coupling; α′ < 1 consistent with WAL

**Claim (verbatim).** "The genesis of WAL may be attributed to spin orbit coupling arising from heavy Bi atoms and the broken inversion symmetry at the film surface and the film/SrTiO3 interface. The extracted prefactor 𝛼 ′ remains below unity ... consistent with transport dominated by weak antilocalization (WAL)." (p. 5)

**Internal evidence.** Within the 80–90 K window, α′ falls from 3.76 (80 K) to 0.85 (82 K) to 0.15 (90 K), more than a factor of five over 8 K. Meanwhile ℓφ rises with temperature, 21.9 → 27.5 → 34.8 nm. In WAL, α′ counts channels and is roughly constant (≈0.5 per channel), and ℓφ falls as T rises, as the Introduction itself says (coherence lengths "shrink rapidly"). Both trends run the wrong way (Q-11). |ΔG| at 0.8 T is ≈1–3 μS, below the "few tens of μS" the text expects. α′ is not normalised to sheet conductance (P-24). No measurement probes spin–orbit coupling.

**Alternatives.** A residual tail of SF suppression, classical (orbital or two-band) MR that saturates, or an inhomogeneous distribution of local Tc. Any of these gives a dome-shaped, sub-quadratic MC that a two-parameter HLN can fit, with parameters that drift as found.

**Standard practice.** WAL claims usually show a temperature-independent α′, ℓφ(T) following a power law, and angle-dependent MC, which separates 2D interference from orbital effects (P-29, P-8).

**Strongest reading.** At 82–90 K the MC has the HLN shape. The fitted parameters do not behave as WAL parameters should.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e–g) insets; p. 1–2 (expected dephasing trend)
- **Would settle it:** MC at finely spaced temperatures in 80–110 K converted to sheet conductance, with α′(T), ℓφ(T) and the field-angle dependence.

### C-06: HLN better than a quadratic law

**Check.** In Fig. 2(f, g) the B² curve visibly misses the data where the HLN curve does not. The comparison is between a one-parameter and a two-parameter model with no stated criterion (P-48), but the claim as written, that a pure quadratic fails, is what the figure shows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-07: HLN fails below 80 K; μS to mS

**Claim (verbatim).** "However, below 80 K, the HLN model fails to adequately describe the experimental MC. The fitted prefactor 𝛼′ exceeds unity, reaching unphysically large values, along with the drastic increase of the magnitude of ∆𝐺 from the 𝜇S scale to the mS scale." (p. 5)

**Internal evidence.** Only one HLN fit is shown at or below 80 K: 80 K itself, α′ = 3.76 (Fig. 2e). No HLN fits at 68–78 K are shown. The jump from μS to mS happens between 78 K (≈ −50 μS, Fig. 2d) and 72 K (≈ −3 mS, Fig. 2c), not at 80 K.

**Strongest reading.** At 80 K the HLN fit needs α′ ≈ 3.8. The MC magnitude at 0.8 T grows by roughly 75 times between 78 K (≈ −38 μS) and 72 K (≈ −2.9 mS).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c–e)
- **Would settle it:** HLN fit parameters for 68–78 K.

### C-08: SF model describes 68–78 K

**Claim (verbatim).** "Overall, the experimental MC in the temperature range of 68 K– 78 K is well described by the SF model." (p. 6)

**Internal evidence.** The fits in Fig. 2(b–d) follow the data closely over ±0.9 T. There are four free parameters per temperature (Tc, C, τφ, D), and C is an ad hoc multiplier on the MT term [C-001 uses the same device]. Only T/Tc and ℓφ are reported. C, D and τφ are not reported per temperature, and no residuals or uncertainties are given (P-45–P-50). The fit quality itself is not in doubt.

**Standard practice.** A parameter table with uncertainties; residuals.

**Strongest reading.** The AL+MT form, with a free MT multiplier, reproduces the MC shape at 68, 72 and 78 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b–d); C-001

### C-09: τφ and ℓφ values and long-range phase coherence

**Claim (verbatim).** "The extracted dephasing time, 𝜏𝜙 , increases from approximately 4 × 10−11 s to 4 × 10−10 s as the temperature approaches 𝑇𝑐 . ... 𝓁𝜙 increases with decreasing temperature, reaching approximately 278 nm at 68 K, indicating the development of long-range phase coherence" (p. 6)

**Internal evidence.** No uncertainties (P-3). From the quoted ℓφ and τφ, D = ℓφ²/τφ is ≈1.9 × 10⁻⁴ m²/s at 68 K and ≈2 × 10⁻⁵ m²/s at 78 K. That is a tenfold change in what Eq. 13 treats as a temperature-independent material constant, and the 68 K value lies outside the stated bound of 10⁻⁴ m²/s (C-10). A tenfold rise in τφ between 78 and 68 K, a 13% change in T, implies τφ ∝ T^−p with p ≈ 17, far from usual dephasing laws. In MT theory, τφ is the quasiparticle dephasing time that sets the pair-breaking parameter δ. A long ℓφ is not superconducting long-range phase coherence, which the paper itself places below TBKT.

**Literature.** For Bi-2212 transport, τφ ≈ 1–3 × 10⁻¹² s [C-004], 10–100 times shorter.

**Alternatives.** Parameter compensation between τφ, D and C in a four-parameter fit (P-46).

**Strongest reading.** The fits return τφ and ℓφ that grow toward Tc. Their physical meaning is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2(b–d), Eq. 13, Eq. 18; C-004
- **Would settle it:** the fits repeated with D fixed (one value for all temperatures), reporting τφ(T) and C(T) with uncertainties.

### C-10: D bound derived from Hc2(0) = 50–150 T

**Claim (verbatim).** "Since 𝐷 is related to the zero-temperature upper critical field, 𝐻𝑐2 (0) [Eq. (13)], which for high-𝑇𝑐 cuprates such as BSCCO is typically reported to lie in the range of 50 and 150 T [48, 49], the corresponding 𝐷 was constrained to the range of 10−4 –10−6 m2 /s" (p. 6)

**Internal evidence.** Using the paper's own Eq. 13 with Tc = 66.5 K, Hc2(0) = 50–150 T gives D ≈ 1.0 × 10⁻⁴ to 3.4 × 10⁻⁵ m²/s. The lower bound used, 10⁻⁶ m²/s, corresponds to Bc2(0) ≈ 5000 T. So the bound is about thirty times wider at the low end than the stated derivation allows, and the derivation in the text does not produce the range used.

**Literature.** [C-005] (abstract only) confirms that Hc2 of Bi-based cuprates was measured. The numbers were not seen, but the inconsistency does not depend on them.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 13, p. 6
- **Would settle it:** the fitted D at each temperature, and refits with D bounded at 3.4 × 10⁻⁵–1.0 × 10⁻⁴ m²/s.

### C-11: crossover at 80 K where SF and WAL coexist

**Claim (verbatim).** "These observations suggest a narrow crossover region around 80 K, where SF and WAL coexist and contribute simultaneously to the observed MC." (p. 6)

**Internal evidence.** At 80 K the SF curve overshoots the data by more than a factor of two at ±0.5 T (Fig. 2e), and HLN needs α′ = 3.76. The paper defines the combined model (Eq. 8, ΔG = ΔG_SF + ΔG_WAL) but never fits it. Because both terms are negative and the SF curve already overshoots, adding a WAL term cannot by itself remove the misfit. Coexistence is inferred from two separate failures, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); Eq. 8
- **Would settle it:** a joint fit of Eq. 8 at 78–84 K, with the relative weights of the two terms.

### C-12: WAL-like cusp where SF does not exist (headline, interpretation)

**Claim (verbatim).** "In the narrow temperature window well above 𝑇𝑐 where SF does not exist, a cusp in MC can be attributed to WAL-like signature" (Abstract; p. 6; SI §2)

**Internal evidence.** (1) The absence of SF at 82–90 K (T/Tc ≈ 1.23–1.35) is asserted. No SF fit with physically bounded parameters is shown there (Q-12), and the 80 K SF failure uses bounds that are themselves inconsistent (C-10). (2) The paper's own B18 film is said to be SF-dominated up to T/Tc ≈ 1.31 (Fig. S2b, 100 K), overlapping B08D's "WAL" window in reduced temperature (Q-13). Either SF is absent at T/Tc ≈ 1.2–1.3 or it is dominant; both are claimed. (3) The 80–90 K curves are domes, not cusps (C-01). (4) The HLN parameters trend against WAL expectations (C-05), and ℓφ ≈ thickness (C-03). (5) The control does not test this window (D-03).

**Literature.** Bi-2212 transport studies fit fluctuation conductivity to ε ≈ 0.15 (T/Tc ≈ 1.16) [C-004]. That does not show SF vanishing above it, nor persisting.

**Alternatives.** A weak SF tail, normal-state orbital MR, or an inhomogeneous Tc. Only a pure B² law was tested against.

**Standard practice.** Fit SF and WAL together across the whole window (as [C-001] does for TiN) and show where the SF weight goes to zero (P-8, P-48).

**Strongest reading.** At 82–90 K (B08D), a weak negative MC (≈1–3 μS at 0.8 T) has the HLN functional form (C-04). That is "WAL-like" in the sense the paper itself defines on p. 5 ("we refer to this feature as WAL-like and to HLN as the functional form that describes it"). What is not established is that SF is absent in this window, and that the signal is quantum interference.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e–g), Fig. S2(b–d), p. 6, SI §2; C-004
- **Would settle it:** a joint SF + HLN fit with physically bounded, temperature-independent D over 72–110 K in both samples, reported in reduced temperature.

### C-13: SF the dominant mechanism of MC across the transition (headline)

**Claim (verbatim).** "we report magnetotransport measurements on thin films of the high-temperature superconductor Bi2 Sr2 CaCu2 O8+𝛿 (BSCCO) that establish SF as the dominant mechanism governing MC across the transition regime." (Abstract)

**Internal evidence.** In favour: in B08D the MC at 0.8 T grows by about 10⁴ times between 90 and 68 K (≈ −0.9 μS to ≈ −11 mS) as T approaches Tc, and the AL+MT form reproduces its shape at 68–78 K (C-08). Strong field suppression of fluctuation conductivity just above Tc is the expected behaviour. Against the claim as written:
(i) The fits have four free parameters, including an ad hoc multiplier C, whose values are not given. The implied D varies about tenfold and breaks its own bound (C-09, C-10).
(ii) At 68 K |ΔG| ≈ 12 mS. That exceeds the normal-state conductance (≈4.5 mS at ≈220 Ω) and is ≈20 times the maximum single-layer AL conductance (≈0.68 mS per square). So the Gaussian formulas are applied outside their small-correction regime (P-54), and the number of CuO2 layers and the device geometry are not accounted for.
(iii) "Across the transition regime" is not covered. Below Tc (B08D 55–66.5 K, where R is finite; Fig. 2a) no MC is analysed. SI §2 says that below Tc the cusp "can be attributed to vortex-driven transport" without analysis.
(iv) In B18 the MC magnitude at 1 T is non-monotonic within the "SF" window (≈0.15 mS at 90 K, ≈0.31 mS at 100 K; Fig. S2b, d). Fluctuation suppression should decrease monotonically away from Tc (C-14).

**Literature.** SF conductivity in Bi-2212 above Tc is established by transport [C-004].

**Alternatives.** Vortex-liquid and flux-flow contributions near Tc in an inhomogeneous film. These are not separated from amplitude fluctuations.

**Strongest reading.** Just above the mean-field Tc (T/Tc ≈ 1.02–1.17, B08D), a large negative MC that grows steeply toward Tc has the shape of field-suppressed AL+MT fluctuation conductivity. That is consistent with SF dominance there, but it is not a quantitative test.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a–d), Fig. S2, p. 6, SI §2; C-004
- **Would settle it:** the MC converted to sheet conductance per CuO2 bilayer, with AL fitted at its theoretical amplitude and D fixed, together with an MC analysis below Tc.

### C-14: B18 SF at 80–100 K, WAL at 100–110 K

**Claim (verbatim).** "In the temperature range of 80-100 K, the MC data are well described by the SF model ... Above 100 K, superconducting fluctuations are absent; however, a narrow crossover region between 100 and 110K still exhibits a low-field cusp in the MC, which is well described by the WAL model" (SI §2)

**Internal evidence.** Fig. S2(f) is labelled "T = 105.0 K, T/Tc = 1.373". It shows a sharp cusp of ≈ −48 mS at 1 T, about 150 times the 100 K value (≈ −0.31 mS) and about 8000 times the 110 K value (≈ −6 μS), and it lies inside the window said to have no SF. As labelled, this panel contradicts the claim. Within 80–100 K the magnitude at 1 T goes 0.42 (80 K), 0.15 (90 K), 0.23 (95 K), 0.31 mS (100 K): non-monotonic (Q-14). No fit parameters are given for these SF fits. "Above 100 K, superconducting fluctuations are absent" is asserted.

**Alternatives.** Panel (f) may be mislabelled, but as published it is part of the evidence.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(a–f)
- **Would settle it:** the correct temperature for Fig. S2(f), and the full B18 MC data set at fixed field against temperature.

### C-15: HLN residual is random

**Check.** Fig. S6(b) residuals are small (≤0.05 μS, ≈2% of |ΔG|), but they form a mirror-symmetric pattern: peaks near ±0.15 T and dips near ±0.5 T. That is not shown to be random. If the data were symmetrised in B, such symmetry would be expected even from noise, but the paper does not say whether they were (P-9, P-22).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b)
- **Would settle it:** residuals normalised by measurement uncertainty, with a runs test, on unsymmetrised data.

### C-16: zero resistance up to Hc1

**Check.** The field where resistance appears in Fig. 2(a) (≈0.3–0.5 T at the lowest temperatures) is where vortex motion sets in, the depinning or irreversibility field. It is not the lower critical field. For a thin film in perpendicular field, Hc1 is strongly reduced by demagnetisation. No measurement of Hc1 is presented.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2(a)
- **Would settle it:** magnetisation M(H) to identify Hc1, or relabelling the onset field as an irreversibility or depinning field.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-12 (E-04, F-01), C-13 (F-01, F-04)
- Registry changes made in this phase: none
