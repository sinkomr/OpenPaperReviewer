# Group D: ac susceptibility and relaxation

### D-01: χ″ peak near 72.5 K

**Check.** Fig. 5(b) shows peaks in this region, but with points about 1 K apart the spline maxima sit nearer 73.3 K (97 Hz) to 74 K (6771 Hz), ±0.5 K (reviewer's reading). The temperatures used in Fig. 5(c,d) are lower (72.55 K at 97 Hz) and the method of extracting them is not stated (P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,d)
- **Would settle it:** finer temperature steps and a stated peak-fitting procedure.
- **Summary:** A peak exists; its stated temperature sits below the plotted maxima.

### D-02: peak moves up with frequency

**Check.** The χ″ curves in Fig. 5(b) shift to higher temperature and lower amplitude with frequency. The shift, about 0.9 K over 97 to 6771 Hz in the quoted values, is comparable to the point spacing, so it rests on the interpolation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,d)
- **Summary:** The χ″ maxima move up and shrink with frequency.

### D-03: frequency shift as a hallmark of spin glass

**Claim (verbatim).** See registry (§III.D).

**Internal evidence.** Fig. 5(a) shows χ′ rising monotonically from 60 to 80 K with no cusp or maximum, and the frequency curves are still separated at 80 K. The only peak is in χ″.

**Literature.** Spin glasses were identified by a cusp in χ′ at Tf [C-002]. Ferromagnets with domain walls also give a non-zero, frequency-dependent ac response [C-002].

**Alternatives.** Domain-wall dynamics below a ferromagnetic TC (the sample orders near 161 K by the paper's account), or superparamagnetic blocking (P-18, P-20). The small S argues against non-interacting blocking; nothing argues against domain walls.

**Strongest reading.** Frequency-dependent dynamics near 73 K, compatible with glassy freezing among other causes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b); C-002
- **Would settle it:** dc-field dependence of the ac peak, and aging or memory tests.
- **Summary:** Frequency shift occurs, but χ′ has no cusp and domains are not excluded.

### D-04: Mydosh parameter

**Check.** S = ΔTf / (Tf Δlog ν) with the Fig. 5(d) values: 0.87 K / (72.55 K × 1.844) = 0.0065. It agrees with 0.006. It inherits the uncertainty of Tf, which the paper does not give: ±0.5 K on each end would change S by about a factor of two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(d)
- **Summary:** The arithmetic reproduces from the plotted peak temperatures.

### D-05: between canonical and cluster glass

**Check.** 0.006 lies between the values commonly quoted for canonical (about 0.001) and cluster glasses (about 0.01) [C-001]. The wording is modest. It assumes the peak is a glass transition (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §III.D; C-001
- **Summary:** S = 0.006 falls between the usual reference values.

### D-06: critical slowing down, zν and τ0

**Claim (verbatim).** See registry (§III.D).

**Internal evidence.** The text takes Tg = 71.7 K. The abscissae of the six points in Fig. 5(c) do not correspond to 71.7 K: they reproduce with Tg = 72.40 K (reviewer's calculation from the Tf values of Fig. 5(d)). The result depends steeply on Tg. Reviewer's refits of log10 τ = log10 τ0 − zν log10(Tf/Tg − 1), τ = 1/(2πν):

| Tg (K) | zν | log10 τ0 (s) |
|---|---|---|
| 71.0 | 9.0 | −17.9 |
| 71.7 (stated) | 5.74 | −14.0 |
| 72.0 | 4.3 | −12.0 |
| 72.2 | 3.3 | −10.5 |
| 72.4 (matches plot) | 2.17 | −8.6 |
| 72.5 | 1.4 | −7.1 |

The best fit with Tg free is Tg = 72.26 K, zν ≈ 3.0, τ0 ≈ 10^−10 s, from six points spanning 1.8 decades. The quoted zν = 2.17 reproduces only with Tg = 72.4 K. The text also writes τ = 2π/ν, while the plot uses 1/(2πν).

**Defence.** Letting Tg float, the best fit (τ0 ≈ 10^−10 s, zν ≈ 3.0) is close to the quoted values. But at about 95% confidence (reviewer's F-test profile) Tg runs from 71.8 to 72.4 K, zν from 2.1 to 5.4 and log10 τ0 from −13.4 to −8.4.

**Literature.** zν = 4 to 12 is the range usually quoted for spin glasses [C-001]. The paper quotes the same range but does not remark that 2.17 falls below it.

**Alternatives.** No critical divergence at all: the six Tf values are fitted equally well by a straight line in log ν.

**Standard practice.** Fix Tg independently (from the zero-frequency extrapolation or dc data), report its uncertainty and propagate it (P-19).

**Strongest reading.** The data do not determine zν or τ0: physically different answers follow from Tg choices 1 K apart.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §III.D, Fig. 5(c,d); C-001
- **Would settle it:** peak temperatures over at least four decades of frequency and a fit with Tg, zν, τ0 and their errors.
- **Summary:** Plotted points need Tg = 72.4 K, not the stated 71.7 K, and results hinge on Tg.

### D-07: τ0 signifies interacting clusters

**Claim (verbatim).** See registry (§III.D).

**Internal evidence.** τ0 moves over more than six decades with Tg within 1 K (table under D-06), and 71.7 K, the stated value, gives 10^−14 s, which by the same reasoning would indicate individual spins.

**Literature.** τ0 of 10^−13 to 10^−12 s is quoted for canonical and 10^−11 to 10^−4 s for cluster glasses [C-001]. The paper quotes other ranges (10^−13 to 10^−10 s and 10^−10 to 10^−7 s); the Tg problem affects either.

**Alternatives.** An artefact of the Tg choice.

**Strongest reading.** Cluster-like time scales are one of several allowed by the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: §III.D, Fig. 5(c); C-001
- **Would settle it:** a determined τ0 (see D-06).
- **Summary:** τ0 is not determined, so it cannot identify clusters.

### D-08: Arrhenius law inapplicable

**Check.** Reviewer's fit of ln ν against 1/Tf gives Ea/kB of about 2.4 × 10^4 K and ln ν0 of about 337, which is unphysical, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(d) values
- **Summary:** Refit confirms the Arrhenius parameters are unphysical.

### D-09: Vogel-Fulcher activation energy and T0

**Claim (verbatim).** See registry (§III.D; Table I).

**Internal evidence.** Vogel-Fulcher is τ = τ0 exp[Ea/kB(T − T0)] [C-002], so Tf = T0 + (Ea/kB) / ln(ν0/ν). The axis of Fig. 5(d) is labelled 1/log(ν0/ν), but the plotted values are log10(ν0/ν) itself, with ν0 ≈ 5.8 × 10^7 s^−1 (x = 5.778 at 97 Hz to 3.932 at 6771 Hz). The plot is therefore Tf against log ν: its slope magnitude is 0.49 K per decade and its intercept 75.3 K, which are the reported "Ea/kB = 0.49" and "T0 = 75". Neither is a Vogel-Fulcher parameter. T0 = 75 K lies above every measured Tf (72.55 to 73.42 K), where the law has no meaning. Reviewer's correct fits to the same six points:

| ν0 (s^−1) | Ea/kB (K) | T0 (K) | T0 kB/Ea |
|---|---|---|---|
| 1 × 10^7 | 18 | 71.0 | 3.9 |
| 5.8 × 10^7 | 25.8 ± 1.2 | 70.57 ± 0.11 | 2.7 |
| 1 × 10^9 | 41 | 69.95 | 1.7 |
| 1 × 10^11 | 73 | 69.0 | 0.94 |

**Defence.** The implied ν0 is the authors' own: it equals 1/(2πτ0) for the power-law τ0 at Tg = 72.4 K (10^−8.56 s). A mislabelled axis would not rescue the result, since 0.49 and 75 are the slope and intercept against log ν. The corrected T0 is near 75 K, but Ea/kB is tens of times larger.

**Alternatives.** None; this follows from Eqs. (10)-(11) and the plotted numbers.

**Strongest reading.** With ν0 of 10^7 to 10^9 s^−1, Ea/kB is tens of kelvin and T0 about 70 K.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (10)-(11), Fig. 5(d); C-002
- **Would settle it:** a refit with 1/ln(ν0/ν) on the axis and ν0 stated.
- **Summary:** The plotted variable is inverted; the parameters are line slope and intercept.

### D-10: strong interaction regime

**Claim (verbatim).** See registry (§III.D).

**Internal evidence.** The ratio 150 is 75/0.49 from D-09. With the corrected fits T0 kB/Ea is about 1.7 to 3.9 for ν0 = 10^7 to 10^9 s^−1. T0 > Ea/kB still holds in that range, but by a factor of a few, and it reverses for ν0 = 10^11 s^−1.

**Defence.** At the ν0 the plot implies (5.8 × 10^7 s^−1), T0 is still 2.7 times Ea/kB; at 1/τ0 = 10^9 s^−1 it is 1.7 times. The conclusion's "strong inter-cluster interactions" (p. 12) survives in the weaker form that T0 exceeds Ea/kB (Eqs. (10)-(11), Fig. 5(d) data).

**Alternatives.** The regime depends on ν0.

**Strongest reading.** T0 exceeds Ea/kB for ν0 up to about 10^10 s^−1, so interactions are probably appreciable; the factor of 150 is not real.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** paper: Eqs. (10)-(11), Fig. 5(d)
- **Would settle it:** the corrected Vogel-Fulcher fit with ν0.
- **Summary:** The factor 150 is wrong; only T0 exceeding Ea/kB by a few survives, depending on ν0.

### D-11: Tholence criterion

**Claim (verbatim).** See registry (§III.D).

**Internal evidence.** With the paper's own numbers, (Tf − T0)/T0 = (72.5 − 75)/75 = −0.033, not +0.002. With the reviewer's corrected T0 = 70.6 K at ν0 = 5.8 × 10^7 s^−1 it is about 0.03.

**Effect.** The paper offers this only as "Further support" (§III.D, p. 9) after its Vogel-Fulcher reading. A corrected, stated value leaves the classification to the other evidence, judged under D-13.

**Alternatives.** Not applicable.

**Strongest reading.** A correctly fitted value would be a few per cent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-09
- **Basis:** paper: §III.D, Table I, Fig. 5(d)
- **Would settle it:** the value recomputed from a corrected T0 and a stated Tf.
- **Summary:** The paper's own T0 and Tf give a negative number, not 0.002.

### D-12: stretched-exponential relaxation

**Claim (verbatim).** See registry (§III.E, Fig. 6).

**Internal evidence.** The protocol is zero-field cooling, a wait of 10^6 s (11.6 days), then 10 Oe applied. That should give a magnetisation rising with time; the data fall. The text also calls the run a decay "over a duration of 106 s". The values are 11.1 to 9.9 emu/g at 10 K and 12.4 to about 3.2 emu/g at 40 K. These are more than 15 times the 0.61 emu/g that Fig. 7 gives at 5 T. They also exceed the demagnetisation limit H/(4πN) at 10 Oe: 0.26 emu/g for N = 1/3, 0.86 for N = 0.1, 2.9 for N = 0.03 (reviewer's calculation, density 9.21 g/cm^3). Reaching 10 emu/g would need a needle-like N below 0.01.

**Defence.** The text calls the run "isothermal remanent magnetization" decay, which would fall if the field had been removed. But it and the caption say 10 Oe was applied during the record, and a remanence from 10 Oe could not exceed the 5 T magnetisation in Fig. 7.

**Literature.** For comparison, the FeRuMnGa study reports τ of order 10^3 s and β = 0.25 [C-001].

**Alternatives.** A remanent magnetisation after a field-cooled protocol, a units or normalisation error, or a field larger than stated.

**Standard practice.** State the protocol, field history and units consistently and check them against M(H) (P-21, P-22).

**Strongest reading.** The magnetisation changes slowly with time; the protocol and therefore the meaning of τ and β are unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §III.E, Fig. 6, Fig. 7(b)
- **Would settle it:** the measurement log: cooling field, wait, applied field, units.
- **Summary:** Protocol and magnetisation scale are impossible as described.

### D-13: cluster-glass classification

**Claim (verbatim).** See registry (§III.D; abstract).

**Internal evidence.** Surviving support: a frequency-dependent χ″ peak near 73 K (D-02) and a small S (D-04), which with a positive T0 in a corrected fit are consistent with freezing of interacting moments. The other legs fail: zν and τ0 are not determined (D-06, D-07), the Vogel-Fulcher and Tholence numbers are wrong (D-09 to D-11), and the relaxation data cannot be interpreted (D-12). χ′ has no cusp (D-03).

**Literature.** The same criteria applied to FeRuMnGa gave a spin glass between canonical and cluster type (Tf 42.5 K), with no long-range order by neutrons [C-001]. FeRuMnGe is claimed to have long-range order above its glass (C-04), so this would be a re-entrant state, which needs both transitions shown.

**Alternatives.** Domain-wall dynamics in a disordered ferromagnet (P-6, P-20) [C-002]; a re-entrant glass; superparamagnetic clusters.

**Standard practice.** χ′ and χ″ over several decades, dc-field dependence, memory and aging, and neutrons (P-8, P-18, P-20).

**Strongest reading.** Glass-like slow dynamics occur near 73 K; "cluster glass" is a candidate, not an established classification.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 6, §III.D-E; C-001; C-002
- **Would settle it:** memory and aging protocols together with the dc-field dependence of the χ″ peak.
- **Summary:** A frequency-dependent peak stands; the quantitative case for clusters does not.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09, D-13
- Registry changes made in this phase: none
