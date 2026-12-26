# Group B: resonators

### B-01: TaN single-photon Qi

**Claim (verbatim).** "standalone TaN films exhibit Qi values of about 1.5×105 at 100mK in the single-photon regime" (Abstract; §III.B, Fig. 2; §IV)

**Internal evidence.** Fig. 2: TaN points at n≈1 scatter from about 0.9 to 1.9×10^5; the dashed curve reads 1.53×10^5 at n=1, equal to the caption. The text gives no uncertainty, no chip count and no count of resonators.

**Literature.** [C-005] and [C-006] do not measure 200 nm TaN, so there is no independent value.

**Alternatives.** Coupling asymmetry and photon-number calibration could shift Qi; a factor of several is unlikely.

**Standard practice.** Resonator statistics are missing (P-7, P-10).

**Strongest reading.** The measured TaN device(s) have Qi ≈ 1.5×10^5 at about one photon.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Data and fit both give about 1.5×10^5.

### B-02: TaN/Ta matches TaN

**Claim (verbatim).** "a resonator made from Ta grown on a few-nanometers-thick TaN seed layer yields largely the same performance" (Abstract; §III.B, Fig. 2; §IV)

**Internal evidence.** Fig. 2: 1.53 and 1.41×10^5 differ by 8 %, well inside the point scatter; the curves stay close across eight decades.

**Literature.** [C-006] (1.4±0.3×10^5) and [C-005] (≈0.13×10^6) report the same value for 200 nm Ta on TaN, so it reproduces.

**Alternatives.** A common process-limited loss would also make them equal; the buffer stack at 5.9×10^5 shows such a limit lies lower.

**Standard practice.** Chip and resonator numbers are missing (P-7).

**Strongest reading.** TaN and TaN/Ta agree within the scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-006
- **Summary:** The two data sets overlap and earlier work by the group agrees.

### B-03: Buffer raises Qi

**Claim (verbatim).** "adding an additional, few-nanometers-thick Ta buffer layer between the Si substrate and this TaN seed layer enhances Qi significantly up to 5.9×105" (Abstract; §III.B; §IV)

**Internal evidence.** Fig. 2: the buffer stack lies above both others at every power, about 5.9×10^5 at one photon, a ratio of 3.8–4.2. My fit-curve reading at n=1 is 5.7×10^5, within digitising error of 5.88×10^5.

**Literature.** [C-005] shows α-Ta on Nb or TiN seeds well above Ta on TaN, so a large seed/interface effect is plausible.

**Alternatives.** Chip-to-chip variation is one possibility; the factor of four is large compared with the ±20–25 % spread in [C-006].

**Standard practice.** One stack of each kind, apparently; no replicate or spread (P-3, P-7).

**Strongest reading.** The measured buffered device(s) have about four times the single-photon Qi of the unbuffered ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** A large, power-wide separation is shown directly.

### B-04: High-power behaviour

**Check.** Fig. 2: at the highest powers the Ta/TaN/Ta points lie near 1.0×10^6 and the other two stacks near 6–8×10^5, while at n≈1 the ratio is about four.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure shows the gap narrowing at high power.

### B-05: Fits are of Eq. (1)

**Claim (verbatim).** "The fits for each data set are represented by the dashed lines in Fig 2." (§III.B, Fig. 2, Eq. (1))

**Internal evidence.** Eq. (1) has no power-independent term, so alone Qi would diverge at high power. Curves digitised from Fig. 2, at 6 GHz and 100 mK: the square-root law plus a constant loss, with QTLS,0, nc and the constant all free, still misses them by up to 8–13 % (4–7 % rms). With the exponent β also free they are reproduced to 1–1.6 % rms (at most 4 %) with β ≈ 0.14–0.18, not 0.5.

**Literature.** [C-001] Eq. 7 and Eq. 12 give the square-root law plus a separate power-independent loss.

**Alternatives.** A frequency other than 6 GHz (4–8 GHz tested) does not change the shape. An average of several single-resonator square-root fits with very different nc could flatten a curve; the paper describes one fit per data set. A free-exponent law is the likeliest explanation: it gives QTLS,0 close to the quoted values.

**Standard practice.** The fitted model, its free parameters and residual loss should be stated (P-4, P-8).

**Strongest reading.** The dashed lines are smooth fits of a saturation law with a residual loss and a much weaker power law than Eq. (1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 2, §III.B
- **Would settle it:** The fit function actually used, with all parameter values and uncertainties.
- **Summary:** Curves follow a much weaker power law than the printed Eq. (1); conclusions do not depend on it.

### B-06: Fitted QTLS,0

**Claim (verbatim).** "the value for TaN (QTLS,0 = 1.64×105) is in the same range as for TaN/Ta (QTLS,0 = 1.36×105) while the Ta/TaN/Ta value (QTLS,0 = 9.06×105) is significantly higher" (§III.B)

**Internal evidence.** Eq. (1) as printed does not give the plotted curves (B-05). With the exponent and a residual loss freed, my fits at 6 GHz give QTLS,0 ≈ 1.63, 1.32 and 10.3×10^5 against the quoted 1.64, 1.36 and 9.06×10^5 (within 15 %). The ordering is unchanged. No uncertainties; the exponent is not stated.

**Literature.** [C-001] recommends reporting the full loss model.

**Alternatives.** Parameter correlation between QTLS,0, the exponent and residual loss.

**Standard practice.** P-2, P-8.

**Strongest reading.** The buffered stack has several times lower power-dependent loss than the other two, which are similar; the numbers rest on a fit law that is not the one printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2, Eq. (1); C-001
- **Would settle it:** The fitted function, with exponent, residual loss and uncertainties.
- **Summary:** Ranking and approximate values hold; the fitted law and uncertainties are not stated.

### B-07: Fitted critical photon numbers

**Claim (verbatim).** "critical photon number of the TaN (1.71×103) and TaN/Ta (2.58×103) stack is also similar, while it is far smaller for Ta/TaN/Ta (4.08), where TLSs begin to saturate at very low powers" (§III.B)

**Internal evidence.** The quoted nc values cannot belong to Eq. (1) as printed (B-05). With the exponent free, my best fits give nc ≈ 420, 580 and 3.5 against the quoted 1710, 2580 and 4.08; nc and the exponent are correlated, and with the quoted QTLS,0 and nc held fixed a free exponent (≈0.15–0.3, frequency-dependent) still follows the curves to within 5–7 % at 4 GHz. So the contrast between the buffered stack and the others holds; the individual numbers depend on an unstated exponent.

**Literature.** [C-001] defines nc within the square-root law.

**Alternatives.** A distribution of saturation powers, or interacting TLS, gives weaker exponents, and then nc is a fit parameter with another meaning.

**Standard practice.** P-2, P-8: no uncertainty on nc.

**Strongest reading.** nc is about two orders of magnitude lower for the buffered stack than for the other two, which are similar; individual values are model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2, Eq. (1)
- **Would settle it:** Fits with the exponent reported, and uncertainties and correlations on nc.
- **Summary:** The contrast in nc holds; the values depend on an unstated exponent.

### B-08: Over-coupled design

**Check.** A design statement. With Qc ≈ 1×10^5 [design] and Qi ≥ 1.4×10^5, Qi > Qc holds, only marginally for the two lossier stacks. Fitted Qc values are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Design coupling is consistent with the measured Qi.

### B-09: Power dependence

**Check.** Fig. 2: Qi rises with photon number for all stacks, the expected direction for saturating two-level systems [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Power dependence is visible for all three stacks.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-05, B-07
- Registry changes made in this phase: none
