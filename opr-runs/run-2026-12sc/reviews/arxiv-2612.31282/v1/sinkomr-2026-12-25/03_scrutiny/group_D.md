# Phase 3: Group D, Microwave loss

### D-01: Design is sensitive to the MS interface

**Claim (verbatim).** "our resonator design is particularly suitable for interrogating the Nb/Si interface due to its relatively high participation ratio of that interface" (p. 11)

**Internal evidence.** No trace or gap width, trench depth or participation value is printed. The etch removes film in the gaps, so the thick silicide stays under the metal.

**Literature.** [C-001] describes an eight-resonator mask (6 µm trace, 3 µm gap) whose simulated MS participation, 0.26 (units not printed; read as per cent), is the largest interface term. The paper does not say it used that mask. The convention there and in [C-004] assumes a thin dielectric interface of fixed thickness.

**Alternatives.** If the silicide conducts ([C-002] computes a finite density of states for thin Nb silicides; [C-009] reports metallic behaviour of crystalline NbSi2) the electric field does not enter it, so two-level systems inside it are not probed; its lower face with Si is still probed, and any conductor loss would still appear in the measured total. If it is insulating, participation grows with thickness and the null would be a strong bound. The paper tests neither.

**Standard practice.** A participation estimate for a 2–37 nm layer and its conductivity are needed to turn a null into a bound (P-25).

**Strongest reading.** The design is plausibly more sensitive to the MS region than a wide-gap design; its sensitivity to the silicide itself is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11, p. 17; C-001; C-002; C-009
- **Would settle it:** State the geometry, simulate participation with the measured layer stack, and give the implied upper bound on the silicide loss.
- **Summary:** No participation value, and whether the layer carries electric field is not addressed.

### D-02: TLS-loss ANOVA and pairs

**Check.** Points read from Fig. 5a reproduce it: one-way ANOVA p ≈ 2 × 10⁻⁵, 6 h above control by 0.61 × 10⁻⁶ (unadjusted 95% interval 0.36–0.86; Tukey-adjusted 0.26–0.97). Points are treated as independent although chips per condition are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the plotted points.

### D-03: Only the 6 h anneal raises TLS loss

**Claim (verbatim).** "only in the case of the 6 hr anneal treatment do we observe an increase in TLS loss compared to the other conditions" (p. 12)

**Internal evidence.** Recomputed means (10⁻⁶): 0.91, 1.16, 0.95, 1.52, 0.94. 6 h is 1.67 times control. 0.5 h is 1.28 times control (unadjusted p ≈ 0.03, not significant after correction).

**Literature.** Low-power loss fluctuates in time in such resonators [C-006], which adds scatter.

**Alternatives.** Chip-to-chip or cooldown effects could produce or mask a shift; chips are not identified.

**Standard practice.** Chip-level replication is not reported (P-19).

**Strongest reading.** Among these measurements, only 6 h differs detectably.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Summary:** Follows from the plotted data as an observation about these measurements.

### D-04: Only modest TLS increase at the most extreme anneal

**Claim (verbatim).** "only modest increases in two-level system loss at the most extreme annealing conditions" (Abstract)

**Internal evidence.** The 6 h median is 1.56 against 0.93 × 10⁻⁶, a factor of about 1.7. The absolute value stays near 1.5 × 10⁻⁶.

**Literature.** No outside source needed.

**Alternatives.** The 6 h film also has much higher waviness (Table S2), so the increase need not come from the silicide; the paper does not claim it does.

**Standard practice.** Effect size should be quoted beside "modest".

**Strongest reading.** An increase of about 0.6 × 10⁻⁶, seen only at 6 h.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** "Modest" is fair in absolute terms; the factor is about 1.7.

### D-05: No effect on power-independent loss

**Claim (verbatim).** "the various thermal treatments had no observable effect on power-independent loss channels" (p. 12; abstract)

**Internal evidence.** Points read from Fig. 5b: mean QPI (10⁶) 3.46, 3.16, 2.20, 2.41, 2.36; Welch ANOVA p ≈ 0.05 to 0.06 depending on how overlapping points are read, and no Games–Howell pair below 0.05, in line with the paper. Median 1/QPI rises from 0.31 to 0.46–0.54 × 10⁻⁶ at 3 h and 6 h. Point counts differ from Fig. 5a: 10 against 15 (0.5 h), 6 against 15 (6 h), 8 against 10 (400 °C); no exclusion rule is given. Two 3 h values near 0.1 and 0.25 × 10⁶ imply losses above the range of Fig. S9.

**Literature.** Separating TLS and power-independent loss depends on reaching the high-power regime [C-005].

**Alternatives.** Dropped high-power values (several 6 h curves in Fig. S9 are still falling at the highest power) could bias the group; chip or packaging differences could add or hide shifts.

**Standard practice.** Sample sizes, exclusions and an interval for the difference are missing (P-19–P-21).

**Strongest reading.** No difference is detected after multiple-comparison correction, and median changes are about 0.25 × 10⁻⁶ or less; a lower QPI in treated films by about 30% is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S9, p. 12
- **Would settle it:** Report every resonator with fit uncertainty, state exclusions, and give confidence intervals on 1/QPI differences.
- **Summary:** A non-significant test with unexplained missing points does not show no effect.

### D-06: Sixth condition is consistent

**Check.** Fig. S10 medians for the combined treatment (TLS about 1.1 × 10⁻⁶, QPI about 2.6 × 10⁶, 8 points) lie between or within the two groups. No test is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Overlapping distributions.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05
- Registry changes made in this phase: none
