# Group C

### C-01: Deterministic scalarization is invariant

**Check.** Table S5 reports zero range in all fourteen cases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S5
- **Summary:** Shown in Table S5.

### C-02: Confidence follows signal quality (seven loops)

**Claim (verbatim).** "Agent confidence broadly followed the deterministic quality landscape defined by signal-to-noise ratio and quadrature residual" (Sec. 3.2; Fig. 6A)

**Internal evidence.** Recomputed from Tables S6 and S7: Spearman correlation of mean confidence with off-field height/noise is 0.86 (n = 7). Loop I, the worst (H/N 3.1, quadrature residual 0.855), gets 0.83, above Loops II (0.55) and III (0.64). The text acknowledges this as confidence in a rejection. Fig. 5B bias axes span about +/-2 V to +/-10 V, so quality and drive window vary together and this is not stated.

**Literature.** No outside source needed.

**Alternatives.** Loop quality may follow the bias window used, not the site.

**Standard practice.** P-13, P-17: the windows and how these seven files were acquired are not given; two exceed the 8 V bound of Sec. 6.1.

**Strongest reading.** Confidence rises with height/noise among the six loops other than the pure-noise one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S6, S7, Fig. 5B
- **Would settle it:** State each loop's waveform and acquisition; repeat at one window.
- **Summary:** Trend holds with one large exception and an undisclosed bias-window difference.

### C-03: Repeat-to-repeat spread of confidence

**Check.** Table S7 standard deviations are 0.012-0.032. The stated range limit of 0.10 matches Fig. 6B within reading accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S7, Fig. 6B
- **Summary:** Values agree with the table and figure.

### C-04: Consistent use of evidence in loop reviews

**Claim (verbatim).** "The repeated evaluations also showed consistent use of the underlying evidence" (Sec. 3.2; Fig. 6C, D; S3.3)

**Internal evidence.** Themes come from fixed keyword rules on generated text (Sec. 6.3, S3.3). Loop I is labelled not ferroelectric-like in 10/10 repeats (Table S7), yet the 'ferroelectric-like' theme is 1.0 for it (Table S9) and Sec. S3.3 says that reading 'was raised in every repeat of every loop'. 'Clean measurement' is 0.7 for Loop I, the noise-dominated loop, and 'artifact dominated' is 0.8-1.0 for the three best loops.

**Literature.** None needed.

**The paper's reply.** S3.3 reports the quality and ferroelectric-like labels unanimous over ten repeats for all seven loops and the dominant issue at 0.7-1.0 (Table S7), and says theme fractions report how often a theme was raised, not how strongly. Consistency across repeats therefore stands on Table S7.

**Alternatives.** A keyword match counts a phrase whether it is affirmed or negated ('not ferroelectric-like', 'not a clean measurement'). The pattern above is what that produces; the rules and texts are not in the paper.

**Standard practice.** P-2, P-6: no validation of the keyword rules against reading the texts.

**Strongest reading.** Repeated reviews return stable labels and mention the listed words at similar rates. The interpretation themes of Fig. 6D do not show what the reviews concluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S7, S9, Sec. 6.3
- **Would settle it:** Hand-coded or structured-field themes, with negation, on the 70 reviews.
- **Summary:** Labels repeat consistently; the keyword themes conflict with the labels and cannot show what was concluded.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
