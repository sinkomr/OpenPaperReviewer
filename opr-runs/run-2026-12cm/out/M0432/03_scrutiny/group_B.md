# Group B: Short wires

### B-01: F near 1/3

**Claim (verbatim).** "In the shortest nanowires with ℓ ≪ 𝐿 ≪ 𝐿%% , we observe shot noise at 3 K with a Fano factor close to the expected universal value 𝐹 = 1/3." (p. 3)

**Internal evidence.** Wire 1-4 gives F = 0.32 ± 0.01 at 3.4 K; wire 3-8 gives 0.265 and is not close to 1/3. Fig. 5(a) points at 20-60 µA lie above the curve.

**Deposited data.** Refits of wire 1-4 from the deposited processed means (about half the bias points) give F = 0.263 ± 0.009 at 5.1 K against 0.269 in the paper, so the fit procedure is consistent where it can be checked [C-005].

**Alternatives.** The fit takes the whole two-terminal resistance as the noisy diffusive conductor. 28.24 Ω includes about 18 Ω not explained by the imaged wire (A-03). If that part were noiseless, F of the wire would be 0.32 × (28.24/10.2)² = 2.5, which is impossible. So the series part must make noise too (the conductor is effectively longer and differently shaped than stated) or something else is off. F computed with total R can then be near 1/3 for a diffusive whole, but it is not a measurement on a 449 nm wire. Reservoir heating can also raise the slope [C-003] (P-20).

**Strongest reading.** The two-terminal structure containing wire 1-4 has an effective Fano factor of 0.32 at 3.4 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Table 1; C-003; C-005
- **Would settle it:** Determine the series resistance and its noise with a length series, then refit.
- **Summary:** Effective F of the two-terminal structure is 0.32; the intrinsic value of the 449 nm wire is undetermined.

### B-02: suppression with length

**Claim (verbatim).** "As expected qualitatively, shot noise is suppressed with increasing wire length and substrate temperature" (abstract (length part))

**Internal evidence.** Within each co-deposited pair the longer wire has the lower F at every temperature (1-4 above 1-12; 3-8 above 3-11). Across the four wires F is not monotonic in length. Fig. 4(b), ±0.005: the 2.75 µm wire 3-11 has F = 0.117 and 0.090 at 15 and 20 K against 0.080 and 0.052 for the 1.62 µm wire 1-12 (the order reverses at 30 K); the 768 nm wire 3-8 lies above the 449 nm wire 1-4 from 10 to 40 K (0.167 against 0.145 at 20 K).

**Alternatives.** Different series resistances in the two depositions (A-03) rescale F differently, so length and deposition are mixed.

**Strongest reading.** In two pairs of co-deposited wires, the longer wire shows less effective excess noise. The long 30 µm wire has far less still (C-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Table 1
- **Would settle it:** A length series of several wires from one deposition.
- **Summary:** Monotonic only within a deposition; 3-11 exceeds 1-12 and 3-8 exceeds 1-4 at several temperatures.

### B-03: suppression with temperature

**Claim (verbatim).** "shot noise is suppressed with increasing wire length and substrate temperature" (abstract (temperature part))

**Check.** F falls strongly from 3 to 40 K in all four wires (0.32 to 0.06 for 1-4; 0.19 to 0.03 for 1-12). A few points are not monotonic (1-12 rises from 20 to 30 K, 3-11 from 10 to 15 K), which does not change the trend. A constant series-resistance factor cannot create it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** Large, consistent fall of effective F with temperature in every wire.

### B-04: one-parameter form fits

**Claim (verbatim).** "Empirically, the data in Fig. 5 and 6 are well-fit by the expression in Eq. (7), which assumes shot noise with Fano factor as the adjustable parameter." (p. 17)

**Internal evidence.** Visually good for wire 1-12. For wire 1-4 the 3 K points at low bias sit above the curve. No χ² is reported, although Fig. 4(b) error bars are derived from it.

**Deposited data.** Weighted refits of wire 1-4 on the deposited half of the bias points, with a free offset where no zero-bias file exists, give reduced χ² of 2-5 at 7, 10, 30 and 40 K; repeat-to-repeat scatter exceeds the quoted standard errors by 1.2-3 times [C-005]. The offset and missing points make this indicative only.

**Strongest reading.** A single-F form describes the trend of the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; C-005
- **Would settle it:** Report reduced χ² per fit and scale the errors on F by it.
- **Summary:** Trend is described; goodness of fit is not reported and error bars look small for wire 1-4.

### B-05: non-thermal distribution

**Claim (verbatim).** "This suggests that in this crossover regime at low cryostat temperatures the local distribution function in comparatively short wires remains locally non-thermalized" (p. 17)

**Internal evidence.** The only evidence is that Eq. (7) with free F fits. A locally thermal, heated electron gas also gives excess noise linear in I at high bias (that is the √3/4 case, which the paper says is covered by the same form). The paper says so itself: Eq. (7) can be fitted to any data set (p. 12), and Sec. V says such a fit may not constrain the nonequilibrium model much. Non-thermal electrons are expected where L is below L_ee (p. 12), but the fit does not show it.

**Alternatives.** Fully thermal electrons cooled by phonons. For wire 1-4 at 40 K and 170 µA, Eq. (3) with Γ = 5e9 gives ΔT ≈ 0.24 K, S_V ≈ 4e-22 V²/Hz, of the order of the measured (1 ± 0.6)e-21.

**Strongest reading.** The data do not say whether the distribution is thermal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17, Sec. V
- **Would settle it:** Tunneling spectroscopy of the distribution, or a fit comparison with thermal and non-thermal models on wires with known series resistance.
- **Summary:** A free-F linear fit does not distinguish thermal from non-thermal electrons.

### B-06: several ohms would give F > 1

**Claim (verbatim).** "For wires 1-4, if there was a contact resistance of several Ohms, the inferred true Fano factor would be unphysically large, exceeding 1." (p. 13)

**Recomputed.** With a noiseless series resistance R_c, F_true = F_fit (R/(R − R_c))². With R = 28.24 Ω and F_fit = 0.322: R_c = 3 Ω gives 0.40; 5 Ω gives 0.47. F > 1 needs R/(R − R_c) > 1.76, that is R_c > 12.2 Ω. So several ohms are not excluded by this argument, which is the paper's evidence that F is not biased by contacts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13, Table 1, Fig. 5(a)
- **Would settle it:** Show the calculation, or replace the argument with a measurement of series resistance.
- **Summary:** F exceeds 1 only for more than 12 Ω of series resistance, not several ohms.

### B-07: higher resistivity explains

**Claim (verbatim).** "We note that the comparatively higher two-terminal resistances for wires 1-4 and 1-12 are very likely due to higher resistivity for that deposition, as explained further below." (p. 13)

**Check.** No later passage explains it. The difference between 1-4 and 1-12 gives 2.30 Ω per square for that deposition, within 8% of the long wire's 2.13; the excess of those wires is mainly a length-independent term (A-03).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Give the analysis.
- **Summary:** No explanation follows, and the deposition's own length difference gives a near-normal sheet resistance.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
