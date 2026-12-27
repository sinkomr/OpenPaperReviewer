# Group C: Crossover regime (Fig. 3)

Figures re-examined for this group: Fig. 3 rendered at 200–400 dpi; Figs. S10, S11, S12, S16; Table I; Table II. Values read from Fig. 3c and 3f were digitized from the rendered page (pixel positions converted using the axis ticks). Digitized values are good to a few percent of full scale.

### C-01: Step near Δ/3

**Claim (verbatim).** "sweeping the pump energy across the nominal three- to four-photon threshold near ∆/3 produces a pronounced step in n, reminiscent of the transition observed at ∆/2." (p. 4)

**Internal evidence.** Fig. 3a has 11 points from 0.56 to 0.74 eV at E = 14 MV/cm. n stays at about 0.5 (arb. units) up to 0.62 eV, then rises to about 5.5 by 0.70 eV. Raw traces are in Fig. S10b, and the rise is visible there without processing (P-10). The step is about a factor of 10 and is spread over roughly 80 meV, broader than the Δ/2 step in Fig. 2e. The points carry no error bars. In Fig. S10b the 0.56 and 0.57 eV traces show a large spike at time zero. If |ΔR/R|max is taken "near time-zero" (Fig. 1 caption) rather than at 500 fs (S3A), a coherent artefact could enter the lowest points (Q-11).

**Alternatives.** A rise in yield with photon energy could also come from the rising sub-gap absorption tail, or from the 1.7 eV d–d level [C-002] (3 × 0.57 = 1.71 eV). Nothing in the paper addresses the latter. It would add structure near 0.57 eV, not at 0.62–0.70 eV, so it does not account for the step.

**Strongest reading.** A step-like increase in n, by about a factor of 10, occurs between 0.62 and 0.70 eV at 14 MV/cm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Steps near Δ/5 and Δ/6

**Check.** Fig. 3d has 6 points from 0.365 to 0.42 eV. n is flat (about 1) up to 0.40 eV, then 2 at 0.41 eV and about 3.4 at 0.415–0.42 eV. Fig. 3g has 7 points from 0.29 to 0.40 eV, with a rise between 0.34 and 0.36 eV. The raw traces (Fig. S10c,d) show the phonon amplitude growing over the same ranges. Each step is defined by one or two points, without error bars and without repeat scans shown (P-3, P-23). The step heights are factors of about 3 (d) and 5–8 (g), measured relative to a non-zero floor. The observation as stated is supported by the raw data, but the step positions are known only to the 10–20 meV point spacing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: γK < 1 throughout the Fig. 3 range

**Claim (verbatim).** "However, the estimated Keldysh parameter satisfies γK < 1 throughout this range, suggesting that photocarrier generation is dominated by tunneling." (p. 4)

**Internal evidence.** S9 defines γK = ħω/(eEξ) (Eq. 24), with ξ = 1.96a taken from a one-dimensional Hubbard formula evaluated at U/τ ≈ 7.3, and Eint = Ea/2. Recomputed with a = 5.81 Å: at Fig. 3a conditions (ħω = 0.62 eV, Eint = 7 MV/cm), eEintξ = 0.07 V/Å × 11.39 Å = 0.80 eV, so γK ≈ 0.78. This matches the plotted top axis. The paper also gives the band Keldysh form, γK = ω√(mΔ)/(eE) (Eq. 23). Kruchinin et al. write the same parameter as γK = √(Eg/(4Up)) [C-003]. With the paper's own Ep values (54, 210 and 312 meV; D-04, recomputed), that gives γK = √(1.8/0.216) = 2.89, √(1.8/0.84) = 1.46 and √(1.8/1.248) = 1.20 for Fig. 3a, d and g. So the m* and Ep that the paper uses to explain the blue-shift place all three Fig. 3 datasets at γK > 1 in the band Keldysh picture. The many-body definition places them at 0.3–0.9. The paper says the numerical placement "may slightly shift" (S9), but the two definitions differ by a factor of 3.5–3.7. The paper also uses ξ = a in Fig. 4 (caption ranges 0.6–2.7 and 0.3–1.3 at eEa/Δ = 0.15 and 0.3 follow from γK = ħω/(eEa)), unlike the experiment's ξ = 1.96a (Q-8).

**Literature.** Oka [C-008] defines γ = Ω/(ξF0) for the 1D Hubbard model, which supports Eq. (24) as a many-body form. The ξ value comes from a 1D Bethe-ansatz result applied to a quasi-2D multiorbital charge-transfer material; S9 acknowledges this. The Ca2RuO4 precedent [C-001] uses the same form, with ξ = 4.45 Å.

**Alternatives.** If the band picture applies, the data at 0.42 and 0.38 eV lie at γK ≈ 1.2–1.5, at the multiphoton side of the crossover.

**Standard practice.** P-57: show how sensitive the regime placement is to the definition, and use one framework for both γK and Ep.

**Strongest reading.** Under the many-body definition with ξ ≈ 2a, the Fig. 3 data lie at γK ≈ 0.3–0.9, well below the Fig. 2 data (γK ≈ 2–2.8). The data therefore span a relative decrease in γK of about a factor of 3–9 from the multiphoton datasets. Whether γK is below 1 in absolute terms depends on the definition. Under the band definition with the paper's own m*, it is not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S9 Eqs. (23)–(24); paper: p. 5 Ep values; C-003; C-008
- **Would settle it:** An independent experimental marker of the crossover in NiPS3, or a single theoretical framework that gives both γK and the resonance shift with the same material parameters.

### C-04: Field dependence at 0.56 eV departs from E⁸ and is captured by the tunneling form

**Claim (verbatim).** "The field dependence of n at ℏω = 0.56 eV ... deviates from the power-law scaling expected for four-photon absorption and is instead quantitatively captured by the tunneling form introduced above (Fig. 3c)" (p. 4)

**Internal evidence.** Digitized Fig. 3c gives 12 points between 9.7 and 14.0 MV/cm, with n rising from 1.0 to 8.5. Least-squares fits to these points (scale factor free):
- E⁸ (only B free): residual sum of squares (RSS) 5.9.
- A E² exp(−Eth/E): best Eth ≈ 44 MV/cm, RSS 0.50.
- Free power law: best exponent 5.6, RSS 0.36.

The data are therefore shallower than E⁸, which supports the first half of the claim, but only moderately: an effective exponent of 5.6 against 8, over a field range of 1.45. The tunneling form fits no better than a power law with a free exponent. The comparison in the paper is only against a fixed-order power law (S5, P-41). Over this narrow range, a tunneling exponential with Eth ≈ 44 MV/cm is mathematically close to E^5.5, so the fit cannot tell the two forms apart. The paper's own Gaussian-pulse toy model at γK,peak = 0.7, close to these conditions, finds 25% of carriers still from the multiphoton channel and a fitted threshold 2.2 times the input (S9B, Fig. S16d). So a reduced apparent exponent is expected from beam and pulse averaging of a mixed response. Finally, the stated Eth,eff = 6.57 MV/cm for this dataset does not reproduce the plotted curve (C-06).

**Alternatives.** (i) Resonance-enhanced, partly sequential absorption: 2 × 0.56 = 1.12 eV coincides with the d–d level at about 1.1 eV reported in [22] [C-002]. Saturation of such an intermediate step lowers the effective order. (ii) Saturation or nonlinearity of the proxy. (iii) A mixture of 4-photon and tunneling channels (the paper's own S9B). Nothing in the paper tests (i) or (ii).

**Strongest reading.** At 0.56 eV, n grows more slowly than E⁸ (effective exponent about 5.6 over 9.7–14 MV/cm). The tunneling form is one of several functions that describe this; it is not singled out.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c (digitized); paper: S5 Eqs. (15)–(16); paper: S9B, Fig. S16; C-002
- **Would settle it:** Fits of the tunneling form, a free power law and a saturated multiphoton model to the tabulated data with uncertainties and a model-selection criterion, over a wider field range.

### C-05: Field dependence at 0.42 and 0.38 eV follows the tunneling form, confirming non-perturbative origin

**Claim (verbatim).** "In these regimes, the measured field dependence of n quantitatively follows the tunneling form, again confirming its non-perturbative origin (Fig. 3f,i)." (p. 4)

**Internal evidence.** The departure from the perturbative laws is large. In Fig. 3f, n rises from about 2.3 to 18.4 over 7.3–17.9 MV/cm, an effective exponent of about 2.3 against E¹⁰. In Fig. 3i the effective exponent is about 2.6 against E¹². Fits to digitized Fig. 3f:
- Tunneling form: best Eth tends to zero (pure E²), RSS 13.3.
- Free power law: exponent 1.75, RSS 10.1.
- E¹⁰: RSS 574.

With the stated Eth,eff = 7.53 MV/cm, the exponential term changes by only exp(7.53/7.3 − 7.53/17.9) ≈ 1.8 across the range, so the "tunneling form" is close to E² throughout. E² is also the scaling of one-photon absorption. The fitted Eth,eff (7.5–9 MV/cm, applied field) is about 5–6 times smaller than the quasi-static scale in the paper's own many-body framework: πΔ/(2eξ) = π × 1.8 V/(2 × 11.39 Å) ≈ 25 MV/cm internal, or about 50 MV/cm applied [C-008]. Within that framework, a γK of 0.3–0.4 would give only a few-percent reduction (Oka's expansion 1 − πγ²/16). S5 calls the values "effective inverse-field curvature scales", and its "more principal implication" is the departure from E⁸, E¹⁰, E¹² (S5, p. 22).

**Alternatives.** Any sub-perturbative process gives a near-E² dependence: one-photon absorption by in-gap or defect states; saturated sequential absorption via d–d levels (4 × 0.42 = 1.68 eV and 3 × 0.38 = 1.14 eV match the 1.7 and 1.1 eV levels in [22] [C-002]); or saturation of the proxy. S3D argues that a defect-only mechanism "fails to explain simultaneously" the thresholds and their shift. That argument addresses steps, not the field law. Avalanche is addressed in C-10.

**Standard practice.** P-41, P-60: test the preferred model against named alternatives with a selection criterion and uncertainties.

**Strongest reading.** At 0.42 and 0.38 eV, n grows far more slowly than the perturbative E¹⁰ and E¹² laws (effective exponents about 2–2.6), so the excitation is non-perturbative or sub-perturbative. A specifically tunneling-type law is consistent with the data but not distinguished from other near-E² mechanisms.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-05
- **Basis:** paper: Fig. 3f,i (digitized); paper: S5; C-002; C-008
- **Would settle it:** Field scans at 0.42 and 0.38 eV over a wider range (to where Eth/E is of order 3 or more), with both proxies and a direct comparison against a linear-absorption (E²) model.

### C-06: Eth,eff = 6.57, 7.53, 9.02 MV/cm

**Claim (verbatim).** "The resulting effective field scales are Eth,eff = 6.57, 7.53, and 9.02 MV/cm, respectively." (S5, p. 21)

**Internal evidence.** For 0.56 eV, A E² exp(−6.57/E) predicts that n rises by a factor of (14.0/9.7)² × exp(6.57/9.7 − 6.57/14.0) ≈ 2.6 across the Fig. 3c points. The data and the plotted solid curve rise by about 8.5 and 10. A least-squares fit of the digitized points with Eth fixed at 6.57 MV/cm gives RSS 16, worse than the E⁸ curve (RSS 5.9). The best-fit Eth is about 44 MV/cm. Using the internal field (Ea/2) would give about 22 MV/cm, still not 6.57. Eq. (15) has no offset term that could reconcile them. For 0.42 and 0.38 eV, the stated values give factors of about 11 and 13, consistent with the plotted curves. No uncertainties are given (P-39).

**Strongest reading.** The values for 0.42 and 0.38 eV are consistent with Fig. 3f,i. The 0.56 eV value is inconsistent with Fig. 3c, which implies Eth,eff of order 40 MV/cm in the same convention.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: S5 Eq. (15)
- **Would settle it:** The fitted parameters with uncertainties and the numerical data for Fig. 3c.

### C-07: Frequency-dependent effective threshold "aligns well" with theory and literature

**Claim (verbatim).** "we note that such a frequency-dependent effective tunneling threshold aligns well with our theory (Secs. 10 and 11) and existing experimental literature." (S5, p. 22)

**Internal evidence.** No theoretical Eth(ω) is computed and compared, either from Eq. (41b) of S10 or from the S11 Keldysh calculation. The monotonic trend 6.57 → 7.53 → 9.02 MV/cm rests partly on the 0.56 eV value, which Fig. 3c does not support (C-06). With the Fig. 3c-implied value of about 40 MV/cm, the ordering is not monotonic. S5 also says the values are "close to the field scales reported near the Keldysh crossover in a lead-halide perovskite". Zhang et al. [C-006] fit E exp(−πEth/E), with Eth from about 8 to 27 MV/cm, so their scale corresponds to πEth ≈ 25–85 MV/cm in this paper's convention. The two sets of numbers are not in the same convention.

**Strongest reading.** Frequency-dependent effective thresholds have been reported elsewhere [C-006]. Whether NiPS3 shows a trend that agrees with theory is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: S5; C-006
- **Would settle it:** Theoretical Eth,eff(ω) from S10/S11 with NiPS3 parameters, overlaid on the fitted values with uncertainties.

### C-08: Anisotropy suppressed at 0.56 eV

**Check.** Table I gives |S2|/S0 = 17.0 ± 1.4% and |S4|/S0 = 16.1 ± 1.4% at 0.56 eV. The multiphoton polar plots (Fig. 2e inset) show much larger contrast, with lobes differing by roughly a factor of 2 or more. No equivalent harmonic numbers are given for 0.97 and 0.71 eV, so "markedly" rests on visual comparison (P-21). The polar plots' radial origin is not stated. The suppression is visible and plausible.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Polarization insensitivity as evidence for tunneling

**Claim (verbatim).** "Concurrently, n becomes increasingly insensitive to the pump polarization (Fig. 3e,h), providing further evidence for the dominance of tunneling-driven excitation." (p. 4)

**Internal evidence.** Table I: at 0.42 and 0.38 eV, harmonics are 3.2 ± 5.6% and 1.3 ± 5.6%, and 1.0 ± 7.2% and 6.8 ± 7.2%. The 2σ detection limits are 11.2% and 14.5%. S5 states the response is "isotropic within experimental resolution". The observation is supported. As evidence for tunneling it is weak. The noise at 0.42 and 0.38 eV (13.7%, 17.7%) is three to four times that at 0.56 eV (4.1%), so the loss of contrast coincides with a loss of sensitivity. The Zener argument (S5 Eqs. 17–18) predicts reduced but non-zero anisotropy, and was not compared quantitatively. Kozák et al. (S[15] = [32]; record checked, text not read) is cited for a similar trend in diamond.

**Alternatives.** Isotropic responses also arise from processes insensitive to polarization: defect absorption, heating, or sequential absorption through localized d–d states.

**Strongest reading.** At 0.42 and 0.38 eV, any polarization anisotropy is below about 11–15%. This is consistent with, but not specific to, tunneling.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 3e,h
- **Would settle it:** Polarization scans at 0.42 or 0.38 eV with noise comparable to the 0.56 eV data (about 4%), compared with the Zener-mass prediction.

### C-10: Avalanche contributes at most a minor part

**Claim (verbatim).** "quantitative estimates of carrier energy, threshold field, and pulse intensity indicate that they make at most a minor contribution under our driving conditions (Supplementary Text S12)." (p. 4)

**Internal evidence.** Table II recomputed for 0.38 eV, hole: Eint = 9.5 MV/cm, m = 0.51 me, ω = 5.77 × 10¹⁴ s⁻¹ gives Ep,h = 0.234 eV and Kmax,h = 0.468 eV, against EII(h) = 2.01 eV (23%), as stated. The peak intensity is cε0E²/2 = 0.479 TW/cm² for E = 19 MV/cm, as stated. The comparison with a ~6 TW/cm² onset rests on Rajeev et al. [C-007]. Only the abstract of that paper was reached here, and it does not give the number. The abstract describes "field-assisted collisional ionization" that "persists at pulse lengths considered too short for a traditional avalanche", in fused silica. The paper's third argument is that the step positions follow Δ̃/N, which impact ionization would not impose. It is the strongest of the three and is internal to the paper.

**Strongest reading.** Prompt ballistic impact ionization is excluded by the energy balance, and the discrete thresholds argue against a dominant avalanche contribution. The quantitative "<1%" estimate rests on a source not verified here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: Signal persists above TN

**Check.** Fig. S13b shows the CAP FFT amplitude at 0.38 eV, 18 MV/cm, from 80 to 290 K, with error bars and no discontinuity at TN ≈ 155 K. [22] reports TN ∼ 154 K and a magnetically enhanced 2.2 eV peak [C-002]. The conclusion is worded narrowly ("not controlled exclusively").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02 (D-01); C-03 (F-01, F-02, F-03, F-05, F-07); C-04, C-05 (F-01, F-02, F-03); C-06 (C-07)
- Registry changes made in this phase: none
