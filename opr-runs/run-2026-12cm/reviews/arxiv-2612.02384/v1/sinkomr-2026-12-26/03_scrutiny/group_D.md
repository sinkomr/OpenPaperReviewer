# Group D: Comparison with previous work

### D-01: 22x rectification

**Claim (verbatim).** "Compared with our previous work, the fabricated diodes exhibit a higher (22 times) rectification ratio" (Abstract; p. 11)

**Internal evidence.** Calculation: 1.86e6/8.56e4 = 21.7. Median of present 11 diodes over previous best: 1.4e6/8.56e4 = 16; the weakest, 1.1e5, gives 1.3. Both reverse currents are near the instrument floor, so the gain comes from forward current.

**Literature.** Ref 35 lists 8.56e4, 1.00e3, 1.73e4 and 6.48e4 for devices A-D [C-001].

**Alternatives.** Pair selection: the earlier choice is the conservative one.

**Standard practice.** Compare medians as well (P-7).

**Strongest reading.** Typical diodes rectify at least an order of magnitude better than the earlier best.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. S8b; C-001
- **Summary:** 1.86e6 over 8.56e4 gives 21.7; the earlier device chosen was its best, and the present median is about 16 times it.

### D-02: 29x forward current

**Claim (verbatim).** "increased (29 times) forward current density" (Abstract; p. 11)

**Internal evidence.** Calculation: 0.307/1.07e-2 = 28.7.

**Literature.** Ref 35 Table 1 gives J(+5 V) of 1.07e-2 (A), 7.49e-3 (B), 1.58e-2 (C) and 6.99e-2 (D) A/cm2 [C-001]. Its rectification ratios are 8.56e4, 1.00e3, 1.73e4 and 6.48e4. Calculation: for A, B and C, J(+5 V)/J(-5 V) reproduces the ratio; for D, 6.99e-2/1.08e-7 = 6.5e5, ten times the tabulated 6.48e4, so D's current is read as 6.99e-3 (our inference). H over the four: 29, 41, 19 and 44.

**Alternatives.** Device choice: against the best earlier current (C) the factor is 19; against the earlier median (about 9e-3) it is about 34. Ref 35 itself calls its forward current about 1e-2 A/cm2.

**Standard practice.** State the selection rule (P-7); a note only.

**Strongest reading.** As written, for the representative pair of Table 1; other pairings give the same order. The lowest present value in Table S1 (0.165) is ten times the highest earlier one.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Table S1; C-001
- **Summary:** 0.307 over 1.07e-2 gives 28.7 for the representative pair; other earlier devices give 19 to 44, once an inconsistent tabulated current is read as ten times lower.

### D-03: 40x lower Ron

**Claim (verbatim).** "reduced (40 times) specific on-resistance" (Abstract; p. 11)

**Internal evidence.** Calculation: 354/8.77 = 40. Present values follow (5 V - Von)/J(5 V) to about 5%. Applied to earlier device A: (5 - 3.80)/1.07e-2 = 112 ohm cm2, ratio 13. Using V/J at 5 V for both: 467/16.3 = 29. Best earlier tabulated (266, device C) over present median (9.5): 28.

**Literature.** Ref 35 states no procedure; it lists 354, 505, 266 and 627 ohm cm2 and calls it about 1e2 [C-001]. Its arXiv version was read.

**Alternatives.** A slope resistance from a noisy, curved characteristic need not equal a chord value; if both works used slopes, 40 may stand.

**Standard practice.** One definition for both (P-4).

**Strongest reading.** On-resistance fell by more than a factor of ten.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001
- **Would settle it:** Recompute Ron for both data sets with one stated procedure and compare medians.
- **Summary:** 40 is the ratio of tabulated values, but the two need not follow one definition; consistent definitions give about 13 to 40.

### D-04: Ideality 1.55 to 1.46

**Claim (verbatim).** "a decrease in ideality factor from 1.55 to 1.46" (p. 11)

**Internal evidence.** All other Table 1 comparisons use earlier device A. The present 1.46 is itself not established (B-03).

**Literature.** Ref 35 Table 1: n = 1.03* (A), 1.55 (B), 1.17* (C), 1.29* (D), starred values called possibly inaccurate; its abstract quotes 1.55 [C-001].

**Alternatives.** Neither value measures the junction reliably. 1.55 is the value ref 35 itself presents, so the figure is quoted correctly; the decrease is what is not shown.

**Strongest reading.** No change in ideality factor is established. The Conclusion (p. 15) reports the improvement without it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** C-001; paper: Fig. S6
- **Would settle it:** Drop the comparison, or extract n identically for both.
- **Summary:** The 1.46 is not established, and the 1.55 is ref 35's device B, whereas the other comparisons use device A, listed at 1.03 and flagged as possibly inaccurate.

### D-05: Improved uniformity

**Claim (verbatim).** "improved device uniformity" (Conclusion, p. 15; p. 9)

**Internal evidence.** Present max/min: rectification 30, Ron 3.4; Von span 0.38 V (11 diodes).

**Literature.** Earlier four diodes: rectification 86, Ron 627/266 = 2.4, Von span 0.60 V [C-001].

**Alternatives.** Unequal sample sizes and functional-only selection affect spreads.

**Strongest reading.** Rectification and turn-on are more uniform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; C-001
- **Would settle it:** Give relative spreads for both sets under one definition.
- **Summary:** Rectification and Von spreads narrowed; the ratio of extreme Ron values is larger than among the four earlier diodes.

### D-06: Limits of the earlier diodes

**Claim (verbatim).** "their performance was limited by significant elemental interdiffusion at the heterointerface and high on-resistance associated with a non-optimized p-type contact" (Abstract)

**Literature.** Ref 35 attributes the resistance "primarily" to Cr/Ni contact resistance, not directly measured, and to diffusion [C-001].

**Strongest reading.** The earlier diodes had high on-resistance and a broad interlayer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Say "attributed to" rather than "limited by".
- **Summary:** Ref 35 attributes its resistance to contact and diffusion as likely causes; contact resistance was not measured.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
