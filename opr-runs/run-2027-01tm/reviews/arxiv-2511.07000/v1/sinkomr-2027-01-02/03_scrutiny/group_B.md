# Phase 3: Group B, Regimes and transport

### B-01: Three regimes in the TCMI signal

**Check.** Fig. 1(a) shows a maximum near 62 K and a sharp minimum near 23 K in V′/χ for sII, and χ(T) peaks near 62 K (SI Fig. 5); the earlier sI study reports the same three regimes at 66 K and 40 K [C-001]. The abstract's numbers are the sI values; sII, which carries most of the new data, has 62 K and 23 K (see B-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); C-001
- **Summary:** Both crystals show a maximum and a minimum in the TCMI signal that define three regimes.

### B-02: Tg quoted as 40 K

**Check.** 40 K is the value for sI from the earlier paper [C-001]; sII, used for Tks, φs, the circuit analysis and Lν0, has Tg = 23 K (p. 3). The abstract mixes the two without saying so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1 vs p. 3; C-001
- **Would settle it:** State both values and which sample each abstract number comes from.
- **Summary:** Tg ≈ 40 K holds for sI only; sII gives 23 K.

### B-03: Resistivity scale

**Claim (verbatim).** "𝜌𝐾0 = 1.49 ×10-7 ± 0.05 × 10-7 Ω.cm and 𝜌0 = 8.55 ×10-8 ± 0.36 × 10-8 Ω.cm" (Results, p. 4; Fig. 1(b))

**Internal evidence.** Fig. 1(b) gives ρ ≈ 1.9–2.5 ×10⁻⁷ Ω·cm between 25 and 200 K and about 10⁻² Ω·cm at the plateau. A value of 2×10⁻⁷ Ω·cm is about a ninth of the room-temperature resistivity of copper (1.7×10⁻⁶ Ω·cm), impossible for this semimetal-like Kondo material.

**Literature.** The same group's earlier Hamann fit on sI gave ρK0 = 0.00801 Ω·cm and ρ0 = 0.00229 Ω·cm, and quotes ρ = 10⁻³ Ω·cm at 100 K [C-001]: 3×10⁴ to 5×10⁴ times larger.

**Alternatives.** A units or geometry-factor slip. The ratio ρ(4 K)/ρ(300 K) and the fit shape would survive it.

**Standard practice.** P-3: contact geometry and conversion from R to ρ are not given.

**Strongest reading.** The temperature dependence may be right; the absolute values are not. Teff, s, the shape of the fit and the resistance ratio (p. 3; Fig. 1(b) inset) do not depend on the absolute scale, and no conclusion of the paper uses it, so this calls for a correction only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), p. 4; C-001
- **Would settle it:** Give R(T), contact geometry and the corrected ρ.
- **Summary:** The quoted resistivities are about 10⁴ times below the group's own earlier SmB6 values.

### B-04: Teff from the Hamann fit

**Claim (verbatim).** "From the fit, the effective Kondo temperature 𝑇𝑒𝑓𝑓 , is quite low" (Results, p. 4)

**Internal evidence.** The fit covers 62–200 K, where ρ changes by about 7%. I regenerated the paper's fitted curve from its four parameters over 62–200 K and refitted it with Teff held at other values, leaving s, ρK0 and ρ0 free: any Teff from 0.5 to 60 K reproduces it to better than 1.3×10⁻¹¹ Ω·cm (under 0.01% of ρ), below the scatter of the residual in SI Fig. 1(b). The quoted ±0.11 K therefore cannot be a real uncertainty.

**Literature.** The Hamann formula [40] describes dilute magnetic impurities. The earlier sI study obtained TK = 7.80 ± 0.91 K from the same form and attributed it to dilute magnetized impurities [C-001].

**Alternatives.** Any weak, smooth negative dρ/dT (for example bulk activated conduction) is fitted the same way.

**Standard practice.** P-2, P-6: fit ranges, correlation between parameters and alternative models are not reported.

**Strongest reading.** One could fix s near 3, as for a physical moment; the paper fits s as free (3.04 ± 0.01), and the refits need s between about 1.3 and 4.3 for Teff from 60 to 0.5 K, so Teff then rests on an assumed s. A four-parameter form describes ρ above 62 K; it does not fix a temperature scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1(b); C-001
- **Would settle it:** Report the χ² profile against Teff with s free.
- **Summary:** Teff is not determined by a 62–200 K fit: values from 0.5 to 60 K fit equally well.

### B-05: Split bulk and surface Kondo temperatures

**Claim (verbatim).** "Onset of Kondo breakdown below 𝑇 ∗ releases disorder-driven magnetic fluctuations, which splits the bulk (~116 K) and surface Kondo temperature (𝑇𝑘𝑠 ≈ 7 K)." (Abstract; p. 7)

**Internal evidence.** 116 K is the 10 meV literature gap divided by kB, not a measurement. 7 K is Teff from a fit to the total resistivity at 62–200 K, where bulk conduction dominates by the paper's own account, and that fit does not determine Teff (B-04). No measurement here is surface-selective.

**Literature.** Theory predicts that the surface Kondo temperature can be suppressed [C-006, C-007]; it does not supply a value of 7 K or show it for these crystals.

**Alternatives.** A resistivity plateau and a low-temperature linear specific heat have other origins; Teff may describe dilute impurities, as the sI study proposed [C-001].

**Standard practice.** P-7: a surface-sensitive probe (tunnelling, or thickness-dependent transport) would be expected.

**Strongest reading.** The paper also points to about 7 K in C(T), where γT alone fits below it (Fig. 1(d)), in the saturation of ρ (Fig. 1(b) inset) and in Tc = 5 ± 2 K of the length fit (p. 7). None of these is a surface-selective or Kondo-specific measurement: a term dominating C, a resistance plateau and an extrapolated fit do not fix a Kondo temperature. The crystals show a low-temperature transport plateau; no surface Kondo temperature is measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4, p. 7; C-001
- **Would settle it:** Measure a surface-sensitive Kondo resonance against temperature, for example by tunnelling spectroscopy.
- **Summary:** Neither temperature is measured for the surface; the 7 K fit value is undetermined.

### B-06: I-V curves and their magnitudes

**Claim (verbatim).** "Figures 2(a) and 2(b) show the nonlinear 𝐼-𝑉 behavior of sII for 𝑇 < 𝑇𝑔 (~23 K), transitioning to a linear response for 𝑇 > 𝑇𝑔" (Results, p. 5; Fig. 2)

**Internal evidence.** Nonlinearity is clear at 5–11 K; at 13–18 K the curves are close to linear. The magnitudes conflict with Fig. 1(b): the inset gives about 3.5 mV at 5 mA at 25–45 K (R ≈ 0.7 Ω, if in the mV of the host axis), against 0.02 mV at 18 K (4 mΩ) and 0.8 mV at 5 K (0.16 Ω). So R would rise about 175-fold from 18 K to 25 K and exceed the 5 K value, while ρ(T) falls monotonically with increasing T.

**Literature.** sI I-V in SI Fig. 6(b) has an axis labelled ×10³ mV, so units in these panels need checking.

**Alternatives.** The inset of Fig. 2(b) carries no unit. If it is in µV rather than the mV of the host axis, R is about 0.7 mΩ at 25–45 K and is consistent with a resistance that falls on warming. An unlabelled unit is the most economical explanation; different contacts between runs are another.

**Standard practice.** P-10: state leads, geometry and units; show R(T) from the I-V slopes against ρ(T).

**Strongest reading.** sII shows I-V curves that are clearly nonlinear at 5–11 K and close to linear at 13–18 K (Fig. 2(a,b)). That is narrower than nonlinear everywhere below 23 K; the resistance conflict can be removed by a unit label, so the finding asks for a caveat and a correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), Fig. 1(b) inset
- **Would settle it:** Plot the zero-bias slope of each I-V curve against ρ(T) with the same geometry factor.
- **Summary:** Nonlinearity is clear at 5–11 K only; the unlabelled above-Tg inset needs a unit.

### B-07: Diode-law fit

**Claim (verbatim).** "The data fits to: 𝐼 = 𝐼𝑠 [𝑒𝑥𝑝(𝑒𝑉/𝑘𝐵 𝑇) − 1], where 𝐼𝑠 is the Schottky saturation current [47]." (Results, p. 5; Fig. 2(c))

**Internal evidence.** A diode law is rectifying: at 5 K and −0.8 mV it saturates at −Is. The measured curves are antisymmetric, reaching about −4.6 mA (Fig. 2(a)); Fig. 2(c) shows positive bias only. The text gives Is(5 K) = 1.8 mA, but 1.8 mA × (e^{0.8/0.431} − 1) = 9.7 mA where the dashed curve shows 3.2 mA; the curve and the Fig. 2(d) point correspond to Is ≈ 0.6 mA. The written Is = KT² exp(+φs/kBT) has the opposite sign to the plotted slope. No metal–semiconductor junction is identified.

**Literature.** [47] concerns an EuSi2 contact on silicon, not SmB6.

The text also says the data deviate "beyond 𝐼𝑠 (5 K) = 1.8 mA", which is where Fig. 2(c) leaves the fit, so 1.8 mA may be meant as the deviation current. It is then not the prefactor Is of the written law.

**Alternatives.** A bias-dependent conductance symmetric in V: self-heating (A-02), field or current-dependent conduction, or back-to-back contact barriers.

**Standard practice.** P-5: fit both polarities and compare with symmetric models.

**Strongest reading.** The positive branch up to about 0.6 mV at 5 K can be matched by an exponential.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), 2(c), 2(d), p. 5
- **Would settle it:** Fit both polarities of every curve; vary contact geometry.
- **Summary:** The data are antisymmetric, so a rectifying diode law does not describe them.

### B-08: The 2.22 meV slope

**Claim (verbatim).** "yielding 𝜑𝑠 = 2.22 ± 0.10 meV for sII" (Results, p. 5; Fig. 2(d))

**Internal evidence.** The slope in Fig. 2(d) gives about 2.2–2.3 meV (recomputed 2.24 meV from the end points), so the number is a fair description of that plot. At 13–18 K the I-V are nearly linear with V ≪ kBT/e, where the diode law reduces to Is = kBT/(eR): R = 4 mΩ at 18 K gives Is = 0.39 A, ln(Is/T²) = −6.7, as plotted; 13 mΩ at 13 K gives −7.6. Fig. 2(d) is therefore a re-plot of the temperature dependence of R, not a barrier measurement. sI gives 4.20 meV.

**Literature.** Bulk activation energies of a few meV in SmB6 transport are known; an impedance study finds 3.3 meV for the bulk resistance at 2–10 K [C-010].

**Alternatives.** Ordinary bulk activated conduction in parallel with a low-temperature channel.

**Standard practice.** P-2: the ±0.10 meV is a line-fit error and omits the model choice.

**Strongest reading.** The sII resistance follows an activated form with a scale near 2 meV between 5 and 18 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), 2(d); C-010
- **Would settle it:** Compare the Arrhenius slope of zero-bias R(T) with Fig. 2(d).
- **Summary:** The slope is real but measures R(T) activation, not a Schottky barrier.

### B-09: Comparison with the Dirac point

**Claim (verbatim).** "Note that 𝜑𝑠 value is consistent with the location of the Dirac point energy of the linearly dispersing sub-gap surface states ~ −5 meV below 𝐸𝑓 in SmB6" (Results, p. 5)

**Internal evidence.** 2.22 meV (sII) and 4.20 meV (sI) are compared with 5 meV; for sII the difference is more than a factor of 2.

**Literature.** Pirie et al. report ED = −5 ± 1 meV and surface states with effective mass (410 ± 20) me [C-004]: 2.22 ± 0.10 lies outside that range, and the states are heavy, not light.

**Alternatives.** The two energies are unrelated: a transport activation energy need not equal a Dirac-point binding energy.

**Standard practice.** A mechanism linking the slope to ED would be needed.

**Strongest reading.** Both are meV-scale energies inside the bulk gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; C-004
- **Would settle it:** State a model in which the activation energy equals EF − ED and test it against both crystals.
- **Summary:** 2.22 meV does not match 5 ± 1 meV, and nothing links the two energies.

### B-10: Gap from the Schottky coefficient

**Claim (verbatim).** "agrees to a value within an order of magnitude of the gap extracted from 𝐼-𝑉" (Results, p. 5; SI IV(c))

**Internal evidence.** 0.28 and 2.22 meV differ by a factor of 7.9. A two-level high-temperature tail is C = N kB (φ/T)²/4, so B fixes only N φ². The value 0.28 meV (3.25 K) follows from B = 22 J·K/mol only with N equal to one per formula unit: (4 × 22.18/8.314)^½ = 3.27 K. N is not measured, and B in those units is incompatible with the measured C (C-03).

**Literature.** No reference supports one two-level system per Sm.

**Alternatives.** Any N gives any φ.

**Standard practice.** Field dependence would be needed to identify a Zeeman or level-splitting origin.

**Strongest reading.** No independent gap value follows from C(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI IV(b,c)
- **Would settle it:** Determine N independently or fit the full anomaly including its maximum.
- **Summary:** N is unknown and B's units fail, so there is no independent gap estimate.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-08, B-09
- Registry changes made in this phase: none
