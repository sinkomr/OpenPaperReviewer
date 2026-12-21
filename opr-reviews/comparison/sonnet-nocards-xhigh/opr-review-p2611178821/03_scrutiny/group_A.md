# Group A: Device, normal state and the superconducting phase diagram

Figures were re-read at enlarged scale (Fig. 1 on p.15) before the verdicts. The Supplemental Material (SM) was not supplied; where a claim needs it, the verdict says so. Citation ids refer to `citations.json`.

### A-01: zero resistance between ν = 2 and 3 at 60 mK

**Check.** Fig. 1a (60 mK curve) and Fig. 1f (B = 0 curve) show ρxx at the instrument floor for 2 < ν < 3 (Fig. 1c, blue region); Fig. 1e shows V = 0 for |I_dc| below about 40 nA at ν = 2.5. "Zero" means zero within a resolution the paper does not state (P-5), which is normal for this measurement and does not change the claim. Nothing in the text contradicts the figures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Fermi-liquid metal at ν = 1.62, T² above T*

**Check.** Fig. 1b shows the ν = 1.62 curve following the dashed aT² + b line over roughly 0.5 to 7 K and then dropping at T* ≈ 0.35 K (pink arrow). The fit window and residuals are not given, and a T² form over about one decade is a standard but not unique description (a T-linear term would be hard to separate by eye). The statement is an ordinary descriptor for a moiré metal and is consistent with the figure (P-3, P-9).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: T_c agrees with T_BKT = 1.05 K

**Claim (verbatim).** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e), indicating a development of long‑range phase coherence of Cooper pairs in two dimensions below Tc." (Sec. II.A, pp.3-4)

**Internal evidence.** Fig. 1e shows V-I curves from 60 mK to 6.5 K at ν = 2.5, with a dashed V ~ I³ line in a log-log inset. T_c = 1.2 K comes from a 20% criterion with a 10-30% error band (Fig. 1c caption), and T_BKT = 1.05 K is quoted without a method. The curves in the inset are not labelled by temperature, no exponent α(T) is plotted, and the temperature where α crosses 3 is not marked. The two numbers differ by 14%, which is within the stated spread of the T_c criterion. "Long-range" is loose: BKT order is quasi-long-range.

**Literature.** [53] is the standard V-I method (C-012: V-I data giving an exponent that crosses 3 at T_BKT). [64] (C-003) applies both a power-law V-I and a Halperin-Nelson fit of R(T) in the same material class, which is the fuller analysis.

**Alternatives.** A nonlinear V-I with a V ~ I³ stretch can also arise from inhomogeneous critical currents or heating at large current; nothing in the paper separates these, but the shape of the curves (a smooth growth of the nonlinearity as T falls) is what a BKT transition looks like.

**Standard practice.** P-27: the α(T) plot, the crossing at α = 3 and the finite-size or inhomogeneity caveats. Required for "agrees", not for "BKT-like".

**Strongest reading.** The V-I characteristic of the 2D superconductor is BKT-like, with a V ~ I³ stretch near 1 K and T_c within the stated error of T_BKT.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e and caption of Fig. 1c; C-012
- **Would settle it:** A plot of α(T) from power-law fits to the V-I curves, with the T where α = 3 marked and compared with the 20% T_c.

### A-04: overdoped side gives a superconductor-to-insulator transition

**Check.** Fig. 1a and Fig. 1f show zero resistance ending at ν ≈ 3 and ρxx rising steeply beyond it; for ν > 3.5 the 60 mK curve lies above the warmer curves in Fig. 1a, which is insulating-like (dρ/dT < 0), and Fig. 1d shows the red high-resistance region there. The temperature dependence at fixed ν > 3 is not plotted in Fig. 1b. As a descriptive statement it holds. The scaling of this doping-driven transition is a separate claim (C-10).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: ATTG bands and displacement-field-enhanced superconductivity

**Check.** The Fig. 1c right panel shows T_c at ν = 2.5 peaking near D = -0.6 V/nm (about 1.2 K) and near +0.35 V/nm (about 0.9 K), with a minimum (about 0.35 K) near D = 0. That agrees with "enhanced superconductivity at finite D". The band-structure statement is taken from [48]-[51]; these theory references were not opened in this run, so the hybridization mechanism rests on field knowledge and is not tested by the paper. The paper does not claim to test it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: superconductivity optimal near half filling, giving way to a density-wave-like resistance peak

**Claim (verbatim).** "Superconductivity is optimal near half-filling of the moiré flatband and gives way to a density-wave-like resistance peak at high temperatures" (Abstract; Sec. II.A)

**Internal evidence.** Fig. 1a and 1d show the T_c dome maximal at ν ≈ 2.4 to 2.6 and a broad ρxx hump ("OP") centred at ν = 2.5 for T above about 2 K, on a background of 3 to 4 kΩ. The hump is a few hundred ohms to 1 kΩ high at 7.5 K, so "peak" is accurate but modest. Both features are at the same filling at D = -0.6 V/nm.

**Literature.** [30], [54], [55] are cited for symmetry breaking or a metallic density wave at half filling; the density-wave reading is judged in B-01 and is not needed for the observation here.

**Alternatives.** The hump could come from a band-structure feature (a van Hove singularity, the Dirac-cone contribution of ATTG) rather than an ordered state. "Density-wave-like" asserts only a resemblance. Other fillings of "half" are possible: ν is not defined in the text (Q-1), and with four flavours half filling would be ν = 2. The paper uses ν = 2.5 as the centre of the 2 < ν < 3 dome.

**Standard practice.** P-16, P-18: same filling and same quantity across figures (met). The D = 0 and second-device replication of the peak is in SM Note 2 (not available); the observation as written needs only the main-text data.

**Strongest reading.** At D = -0.6 V/nm, T_c is maximal near the middle of the 2 < ν < 3 dome and a resistance hump appears at the same filling above about 2 K. That the filling is "half" and that the hump is density-wave-like are labels not tested here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: "U/t ~ 1" intermediate coupling

**Claim (verbatim).** "Being a flatband system in the intermediate coupling regime with U/t ~1, where U and t denote the Coulomb interaction and kinetic energy, respectively, ATTG with a small twist angle could host a rich phase diagram…" (Introduction, pp.2-3)

**Internal evidence.** The ratio is asserted with no citation, number or calculation. The statement is not used in any later argument.

**Literature.** None cited. For a flat band the ratio U/W (interaction over bandwidth) is usually estimated from a continuum calculation; the sentence does not say which t or U is meant.

**Alternatives.** Not applicable.

**Standard practice.** P-14: a stated number should have a source.

**Strongest reading.** No evidence is offered; the sentence is motivation.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction p.2-3, no source or estimate
- **Would settle it:** A citation, or an explicit estimate of U and of the flatband width or hopping at 1.3° with the definitions used.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (B-01)
- Registry changes made in this phase: none
