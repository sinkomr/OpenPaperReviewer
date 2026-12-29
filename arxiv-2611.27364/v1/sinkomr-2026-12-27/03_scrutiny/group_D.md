# Phase 3: Group D, Rolling pulse pattern

### D-01: three pulses keep the delay range

**Check.** All ten Δt values match 443 ns × Δp, and the 2Δp pairs extend to ≈155 µs. Fig. 6g shows the resulting curves, with more scatter at long delay than sequential data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Fig. 6g
- **Summary:** Patterns span 443 ns to 155 µs, as the sequential train does.

### D-02: ferritin damage onset

**Check.** Pair g2 falls clearly at high k, so beam-induced change is established. Heating, which speeds diffusion and lowers g2 at fixed lag [C-006], gives the same sign; no I(q) or dose series is shown to identify damage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-006
- **Would settle it:** A corrected or narrowed statement with the missing quantities.
- **Summary:** A beam-induced decrease is shown; damage is not separated from heating.

### D-03: threshold definition

**Claim (verbatim).** "the threshold ⟨k⟩m is defined as the value at which g2 (⟨k⟩) decayed to 0.975 · g20 ." (Sec. 3.1, Eq. 27)

**Internal evidence.** In Fig. 4a g2⁰ ≈ 1.023, so 0.975 g2⁰ ≈ 0.997, below every part of the fitted curve shown, while the red line is at k = 3.61 where the fit is ≈1.022. Applying 0.975 to the contrast g2−1 gives ≈1.0224, matching the figure.

**Literature.** Not applicable.

**Alternatives.** A wording or formula error: Eq. 27 as written also tends to 0, not 1, at large k, and (−k/κ)^γ is undefined for non-integer γ.

**Standard practice.** Selection thresholds should be stated so they can be reproduced (P-12) and varied (P-13); no variation is shown.

**Strongest reading.** The threshold is presumably where the fitted contrast has fallen by 2.5%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** State the fitted quantity and parameters, and show Fig. 4d for other cuts.
- **Summary:** Fig. 4a puts the threshold where g2 has hardly changed; 0.975 g2⁰ is never reached near there.

### D-04: ferritin correlation function assembled

**Check.** Fig. 4d shows ordered, smooth decays. Concentration and solvent are not given, and the decay at 0.0125 Å⁻¹ (half near 5 µs) implies D of roughly 4–5 nm²/µs, against 30 nm²/µs reported for dilute ferritin in water [C-004]; whether it is the equilibrium value cannot be checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** Smooth decays over seven q values are shown.

### D-05: brighter frames than before

**Check.** Neither cited text states counts per pixel in the passages read [C-004, C-005]; they give an attenuator transmission and 10⁷–10⁸ photons per pulse under other conditions, and the paper quotes no matching number. It may well be true. Stating k for both on the same sample would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** Quote counts per pixel for the conventional ferritin runs, matched in q and concentration.
- **Summary:** No count rate or factor is given for the conventional ferritin measurements.

### D-06: diffusion rises above a threshold, sooner for late pulses

**Check.** At k = 0.56 last-100 D0 is 4.15 ± 0.5 and first-100 2.04 ± 0.1, a clear separation, consistent with cumulative heating [C-002, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-002
- **Summary:** Late pulses reach 4.15 against 2.04 (10⁹ Å²/s) at the same k.

### D-07: tenfold intensity at equilibrium

**Claim (verbatim).** "This scheme enables more than an order-of-magnitude increase in the accessible per-pulse intensity while maintaining equilibrium dynamics." (Abstract; Sec. 3.2, Fig. 5)

**Internal evidence.** Full-train limit k ≈ 0.1 (last 100); rolling D0 stays at the guide value to k ≈ 2.3–4.3, a factor 23–43. Against the first 100 pulses (0.32) the factor is 7–13.

**Literature.** Heating as the departure mechanism is established [C-002, C-006].

**Alternatives.** A small rise could hide in the rolling errors (±0.2–0.4 on ≈1.8, roughly 10–20%); the k = 8.5 point (2.28 ± 0.4) is not decisive. No written criterion places the arrows: 2.03 ± 0.12 is excluded for the sequential data while 1.96 ± 0.26 is accepted for rolling.

**Standard practice.** One silica suspension, one geometry, no independent D0 from dynamic light scattering (P-9). These limit generality and precision but not the factor of ten against full trains.

**Strongest reading.** For the silica sample, relative to 350-pulse trains, within about 20% in D0.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Relative to the full 350-pulse train limit (k ≈ 0.1), even conservative rolling points are over ten times higher.

### D-08: fewer pulses confirmed by data

**Check.** Ratios of overall SNR are 1.39–1.53. The "100" data are a sub-selection of 350-pulse trains rather than separate 100-pulse trains; causally the first 100 pulses cannot feel later ones, so the comparison is reasonable, but the table should say so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Sec. 3.2
- **Summary:** Higher at every q; the 100-pulse set is the first 100 pulses of a brighter 350-pulse run.

### D-09: rolling gives highest per-pair SNR

**Check.** True per pulse pair. "Overall" here must not be read as the run SNR, which is lowest for the rolling pattern in every q row.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Per-pair SNR is 9–13 times the 100-pulse and 25–34 times the 350-pulse values.

### D-10: rolling falls short of expectation

**Check.** Matches Table 1 to rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table ratios are 0.58–0.91.

### D-11: beam motion excluded

**Claim (verbatim).** "Potential contributions from increased beam position fluctuations in the rolling bunch pattern can be excluded, since the speckle contrast β obtained from the y-axis intercept" (Sec. 3.2)

**Internal evidence.** At 443 ns the Fig. 6 values at q = 0.0105 Å⁻¹ are 0.0149, 0.0145, 0.0136 (350, 100, rolling), and at 0.0125 Å⁻¹ 0.0142, 0.0133, 0.0127: up to ≈10% lower for rolling (reading ±0.0002). No fitted intercepts or errors are given.

**Literature.** Not applicable.

**Alternatives.** Calculation from Table 1: per-pair standard deviation is (g2−1)/SNR. The excess of measured over calculated, in quadrature, is 0.0032–0.0046 at q ≥ 0.012 (0.009 at 0.010), roughly independent of k (2.0–6.5). A pair-to-pair contrast or gain variation of that size would give this; a constant additive baseline offset would fall with k. The inputs are rounded to one or two digits, so this is indicative.

**Standard practice.** Exclusion needs a measurement of per-pulse position or contrast (P-8).

**Strongest reading.** A large mean loss of contrast from beam motion is unlikely; its contribution to the extra scatter is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,d,g; paper: Table 1
- **Would settle it:** Correlate pair g2 with shot-resolved beam position, and report intercepts with errors.
- **Summary:** Contrast is not identical, and a mean contrast does not bound pair-to-pair variation.

### D-12: fluctuations do not cause shortfall

**Check.** CV 0.17–0.18 (rolling) against 0.16–0.18 (sequential) changes the factor by under 1%, far less than the 9–42% shortfall.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** CV is nearly the same and enters as a few percent.

### D-13: time efficiency close to conventional

**Claim (verbatim).** "overall SNR per unit measurement time reaches close to that of the conventional sequential scheme in the present implementation." (Sec. 4; Sec. 3.2)

**Internal evidence.** Recomputed from Table 1, per-minute SNR rolling/350-seq = 0.59, 0.74, 0.75, 0.68, 0.70, 0.82, 0.80 and rolling/100-seq = 0.39–0.58. The rolling figure counts the ≈397 trains of pattern 1 and the 6.6 min of a ten-pattern cycle, for the 443 ns lag only.

**Literature.** Not applicable.

**Alternatives.** Sequential acquisition delivers all lags up to its train length in the same time and gains further from log binning (A-06), which the rolling scheme cannot; so at long lags the gap is likely larger (not tabulated).

**Standard practice.** A per-time comparison should cover more than one lag (P-10).

**Authors' best reply.** Sec. 3.2 and Table 1 give the numbers openly, Sec. 4 says "in the present implementation" and that the sequential scheme may still be preferable. These disclose the cost, but "close to" and "comparable" (Sec. 3.2) remain the stated conclusion, and the 100-pulse sequential mode is about twice as efficient.

**Strongest reading.** At the shortest lag the rolling scheme reaches roughly 60–80% of the full-train SNR per minute and about half of the 100-pulse value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: App. C
- **Would settle it:** Tabulate SNR per minute against τ for all modes.
- **Summary:** At one lag it is 59–82% of the 350-pulse and 39–58% of the 100-pulse sequential SNR per minute.

### D-14: benefit for weak scatterers

**Check.** Fewer pulses allow higher k and so can clear the AGIPD floor (k ≈ 0.003). This is an expectation from Eq. 26 and Fig. 3, with the measured gain below the model (C-05); "could be" is what is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Sec. 3.2
- **Would settle it:** A corrected or narrowed statement with the missing quantities.
- **Summary:** Follows from dose scaling; no weak scatterer or detector-limited case was measured.

### D-15: encouraging for twin-bunch work

**Check.** Figs. 4d and 6g show this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4d, 6g
- **Summary:** Assembly of g2 from separate delays is demonstrated.

## Group D summary

- Verdicts: 9 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
