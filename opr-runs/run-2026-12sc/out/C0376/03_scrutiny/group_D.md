# Scrutiny, group D: Quality factors and losses

### D-01: Quality factor of the example mode

**Check.** 2 886 687 / 154 = 18 745; ±2 Hz gives ±243.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Arithmetic checks.

### D-02: Linewidth falls with length

**Check.** Every temperature has a much smaller linewidth at the longest than at the shortest length; local reversals (for example 30 against 20 µm at 40 and 80 K) lie within the string-to-string spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Zenodo data
- **Summary:** Overall trend holds at each temperature, with small reversals inside the scatter.

### D-03: Q(l) follows dilution

**Claim (verbatim).** "Q(1)m shows the characteristic signature of a roughly linear increase with the string length l expected from Eq. (5)" (p. 5, Fig. 4b)

**Internal evidence.** 293 K: 11.5, 12.7, 13.7, 15.4, 16.5, 17.7 ×10³ for 20 to 90 µm, a factor 1.54. With σ = 0.56 GPa and E = 188 GPa, the dilution denominator of Eq. (5) falls 5.1-fold from 20 to 90 µm. Q·D, which should be constant, runs 1023, 713, 562, 497, 372, 308; the reduced chi-square of a one-parameter fit using the quoted spreads (standard deviations) is 3.9 at 293 K, 3.1 at 140 K (0.3 without the 20 µm point) and 2.6 at 40 K, but 1.0, 1.4 and 1.5 at 13, 80 and 220 K. At 40 K the 20 µm strings have higher Q than the 30, 40 and 50 µm ones.

**Literature.** Eq. (5) agrees with Eq. (1) of Ref. 29 [C-006].

**Alternatives.** A length-dependent extra loss (radiation into the substrate, photothermal effects from the readout, or string-to-string defects) would give this; none is separated out. The paper notes that such channels would be absorbed into Qintr, but still describes the data as following Eq. (5). With the per-length stresses of Fig. S2b, Q·D at 293 K still runs 1095 to 420.

**Standard practice.** Show the fit curves on Fig. 4b (P-17).

**Defence.** The paper states on p. 4 that other length-dependent losses are absorbed into Qintr, which is then a lower bound, and most temperatures fit within the spreads. The temperature trend of D-06 survives: each length has higher Q·D at 140 K than at 293 K. So a caveat on the room-temperature fit suffices.

**Strongest reading.** Q rises with length overall and is consistent with Eq. (5) within the spreads at 13, 80 and 220 K, and at 140 K apart from the 20 µm point; at 293 K it rises 1.5-fold where about 5-fold is predicted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Eq. (5); Zenodo data; C-006
- **Would settle it:** Q(l) for more strings per length, mode-resolved Q, and a model with an added loss term fitted to them.
- **Summary:** Holds at most temperatures within the spreads, not at 293 K, where Q rises 1.5-fold against about 5-fold predicted.

### D-04: Range of Q

**Check.** The archived means run from 5 664 (30 µm, 220 K) to 61 111 (90 µm, 140 K); the 20 µm point at 220 K (7 874) and the 30 µm point at 80 K (8 596) are also below 10 000.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Zenodo data
- **Would settle it:** Correct the lower bound.
- **Summary:** The plotted means go down to 5 700.

### D-05: Intrinsic Q up to 0.86e3

**Claim (verbatim).** "determine the intrinsic mechanical quality factor reaching values up to 0.86×103" (abstract; p. 5, Fig. 4c)

**Internal evidence.** Unweighted fits reproduced: 377, 474, 560, 857, 394, 401 at 13 to 293 K. Weighting by the quoted spreads changes 401 to 494 at 293 K. Per length (Q·D), 140 K gives 728 to 1344 and 293 K gives 308 to 1023. Length-resolved stress gives 1019 at 140 K. The quoted ±60 includes fit, E and σ errors, not the misfit. At 140 K, where the maximum lies, the spread comes from the 20 µm point alone: without it the fit gives 848 with reduced chi-square 0.3.

**Literature.** Ref. 29 [C-006] for the dilution form.

**Alternatives.** Extra loss lowers Q·D below the true value, so 0.86×10³ is a lower estimate, as the paper says (p. 4). The length-resolved stress raises it to 1.02×10³, which the paper also reports (p. 5).

**Standard practice.** P-17: fit curves on Fig. 4b would show the misfit at other temperatures (D-03).

**Strongest reading.** As written, read as a lower estimate with a model-dependence of about 20 %; the abstract and conclusion do not repeat that qualification.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4 below Eq. (5), p. 5, Fig. 4b-c; Zenodo data; C-006
- **Summary:** Reproduced, robust at 140 K to dropping the outlying 20 µm point, and stated by the paper to be a lower bound.

### D-06: Temperature dependence of intrinsic Q

**Check.** Q·D has its maximum at 140 K for 30, 40, 50, 70 and 90 µm strings; 20 µm strings peak at 40 K. The rise from 293 to 140 K is not monotonic at 220 K, within errors. The string temperature caveat of A-05 applies to the low end.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Zenodo data
- **Summary:** The 140 K maximum appears for five of the six lengths; the wording is suitably cautious.

### D-07: Effect of length-resolved stress

**Check.** 446/378 = 1.18, 555/474 = 1.17, 659/560 = 1.18, 1019/857 = 1.19, 474/394 = 1.20, 520/401 = 1.30.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Zenodo data
- **Summary:** Archived values give 17-30 %.

### D-08: Intrinsic Q as lower bound

**Check.** With 1/Q = D/Qintr + 1/Qextra, Q·D ≤ Qintr at every length, so a fit average is also below Qintr. A stress taken too high also lowers the estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (5)
- **Summary:** Extra losses can only lower Q·D, so the fitted value underestimates the material value if Eq. (5) dilution holds.

### D-09: Likely loss mechanisms

**Claim (verbatim).** "we consider them, together with bulk defects, the most likely candidates in our case." (p. 5)

**Internal evidence.** Argued by analogy; thermoelastic damping is dismissed without an estimate.

**Literature.** Ref. 29 [C-006] establishes surface loss for SiN through its thickness dependence, the test missing here.

**Alternatives.** Electron-related damping in a metal, grain-boundary motion, clamping radiation and laser-induced effects are not excluded. The paper says identification needs further study.

**Standard practice.** Thickness series.

**Strongest reading.** Surface and bulk losses are candidates among several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-006
- **Would settle it:** Qintr against film thickness and surface treatment.
- **Summary:** No thickness, surface or mode dependence is measured for NbTiN.

### D-10: Thinner films raise Q

**Claim (verbatim).** "thinner films directly increase Qm through dissipation dilution since λ ∝ h/l." (p. 5)

**Internal evidence.** To leading order Q = Qintr/(2λ) ∝ Qintr·l/h.

**Literature.** For surface-limited resonators Ref. 29 [C-006] finds Qintr = β·h; then Q no longer depends on h.

**Alternatives.** If bulk loss dominates, thinning helps. Which dominates is unknown here (D-09).

**Standard practice.** State the condition.

**Strongest reading.** Thinner films raise the dilution factor; whether Q rises depends on how Qintr scales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5); C-006
- **Would settle it:** Q and Qintr for two or more thicknesses.
- **Summary:** Holds only if Qintr does not fall with thickness; under the paper's own surface-loss hypothesis it does.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
