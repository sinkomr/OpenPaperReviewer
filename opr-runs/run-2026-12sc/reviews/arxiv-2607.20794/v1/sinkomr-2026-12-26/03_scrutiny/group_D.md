# Group D: Temperature dependence

### D-01: Sharp switching at all T

**Check.** Fig. 4(a) shows 2, 4 and 7 K only, all with single abrupt steps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Sharp at the three temperatures shown.

### D-02: 3/2 law describes Ic(T)

**Claim (verbatim).** "their temperature dependence follows the Ginzburg-Landau depairing critical current relation[43] as an empirical form" (Sec. 2, p. 6; Eq. (3); Fig. 4(b))

**Internal evidence.** With Tc = 8.6 K, (1 − T/Tc)^(3/2) relative to its 2 K value is 1, 0.78, 0.58, 0.40, 0.25, 0.12, 0.03 at 2–8 K. Measured Ic−(T)/Ic−(2 K) is 1, 0.92, 0.82, 0.61, 0.43, 0.25, 0.12 (±0.02). Even with Ic(0) left free, the printed law has rms residual 27 µA (at 2 K 261 against 221 µA; at 8 K 7 against 27 µA). The drawn solid curve is at 169 µA at 4 K and 103 µA at 6 K, i.e. 1, 0.89, 0.77, 0.63, 0.47, 0.30, 0.11 relative to 2 K. It matches 1 − (T/Tc)^(3/2), with Ic(0) ≈ 250 µA (rms 7 µA), not the printed (1 − T/Tc)^(3/2): the exponent appears to be misplaced in Eq. (3) and the legend.

**Literature.** Ref. [43] (Bardeen 1962) could not be opened [C-012]; from recall, not verified, the (1 − T/Tc)^(3/2) form is the near-Tc Ginzburg–Landau limit and Bardeen's interpolation has the second form above.

**Alternatives.** The equation is misprinted and 1 − (T/Tc)^(3/2) plotted. That form describes the data, but it is not the Ginzburg–Landau depairing relation the text names.

**Standard practice.** State the function actually plotted, its Tc and Ic(0), and its range of validity (P-14).

**Strongest reading.** Ic(T) follows an empirical 1 − (T/Tc)^(3/2) curve. The authors can say the text calls it empirical and hedges the depairing inference (p. 6); Abstract and Conclusion do not use the law, so a correction leaves them standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3) and Fig. 4(b); calculation
- **Would settle it:** The expression and code used for the solid line.
- **Summary:** The printed law misses the data; the drawn curve is instead 1 − (T/Tc)^(3/2), which is not that law.

### D-03: Same T evolution for both

**Claim (verbatim).** "The dashed blue line is the solid blue curve shifted by a ratio of 0.62, representing the same temperature evolution for the positive and negative critical currents." (Fig. 4 caption, p. 5)

**Internal evidence.** Ic+/Ic− at 2–8 K: 0.61, 0.60, 0.60, 0.61, 0.65, 0.77, 0.96.

**Literature.** None.

**Alternatives.** Noise explains little of the 7–8 K departure (±3 µA on 26–56 µA gives ≈ ±0.1–0.15).

**Standard practice.** P-2.

**Strongest reading.** A common temperature dependence from 2 to about 6 K at 500 G.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** Error bars and more points above 6 K.
- **Summary:** The ratio is constant from 2 to 5 K only.

### D-04: Both decrease monotonically

**Check.** ΔIc_max falls at every step; η_max is level from 2 to 4 K within reading error and falls above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** Neither series rises; η is flat from 2 to 4 K.

### D-05: Efficiency follows the gap

**Claim (verbatim).** "the maximal diode efficiency follows the evolution of the energy gap" (Abstract; p. 6; Conclusion)

**Internal evidence.** η_max(T)/η_max(2 K) = 1.00, 1.00, 1.00, 0.91, 0.84, 0.72, 0.46 against tanh(1.74√(Tc/T−1)) with Tc = 8.5 K ≈ 1.00, 0.99, 0.95, 0.90, 0.81, 0.67, 0.41. The text calls this a phenomenological correlation (p. 6). No error bars; Tc in the curve (≈ 8.5 K) differs from the quoted 8.6 K, which moves the 8 K value to 0.44.

**Literature.** The gap expression is the usual BCS interpolation; the cited paper concerns proximity gaps in Bi2Se3 on Nb and only its abstract was read [C-011].

**Alternatives.** Maximising a noisy ratio over field biases η_max upward where signals are small (7–8 K); other smooth functions were not compared.

**Standard practice.** P-2, P-14.

**Strongest reading.** As a description of one device's data, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** Points lie within about 0.05 of the normalised gap curve.

### D-06: ΔIc tracks superfluid density

**Claim (verbatim).** "the maximal nonreciprocity is more closely associated with the superfluid density" (Abstract; p. 6; Conclusion)

**Internal evidence.** ΔIc_max(T)/ΔIc_max(2 K) = 1.00, 0.96, 0.91, 0.70, 0.48, 0.29, 0.09 at 2–8 K. The plotted (Δ/Δ0)tanh(Δ/2kT), Tc = 8.5 K, is about 1.00, 0.97, 0.90, 0.78, 0.62, 0.41, 0.15. Moreover ΔIc = η × (|Ic+|+|Ic−|), so its temperature dependence is that of η times that of Ic; any η that falls like Δ and Ic that falls like Fig. 4(b) give a ΔIc that falls faster than Δ, with no separate link to ns.

**Literature.** Eq. (4) is the dirty-limit superfluid-density expression used in ref. [46] [C-010].

**Alternatives.** ΔIc = η·ΣIc explains the trend without a superfluid-density mechanism. The paper says further study is needed to show independent control (p. 6), but the abstract states the association.

**Standard practice.** Compare residuals for alternative forms (P-4); give error bars.

**Strongest reading.** ΔIc_max falls faster with temperature than η_max, closer to the ns curve than to Δ, and below both at high T.

**Authors' best reply.** The claim is only comparative ("more closely associated"), and p. 6 calls it a phenomenological correlation needing further study. The comparison does hold. But the Abstract and Conclusion drop that caveat and contrast it with the gap as if two parameters were at work, which ΔIc = η·ΣIc does not require. The claim has to be narrowed to a description of curve shapes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); calculation
- **Would settle it:** ΔIc_max(T) against η_max(T)·Ic(T) with uncertainties, in several devices.
- **Summary:** The data are nearer ns than Δ but 25–40 % below ns at 6–8 K, and ΔIc is nearly η times Ic.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
