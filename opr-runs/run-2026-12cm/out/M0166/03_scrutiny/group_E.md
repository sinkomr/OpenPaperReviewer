# Phase 3: Group E, Neighbouring spectra, C3

### E-01: C3 lower at all six conditions

**Check.** Fig. 4c,d: the C3 mean is below the C1 mean at each R, by little at R=3 and 5 for stacks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c,d show it; differences are very small at 3× and 5× for stacks

### E-02: C3 reduces MAE further at 10×

**Claim (verbatim).** "Incorporating neighboring spectra using a CNN with a 3 × 3 spatial input patch (C3) further reduced MAEs by 15.5% and 9.4% relative to C1." (Abstract)

**Internal evidence.** 0.0100 to 0.0085 and 0.0097 to 0.0088 reproduce the percentages within rounding. Per-sample counts are stated; the paired values are not shown.

**Literature.** No outside source is needed.

**Alternatives.** Much of the gain may be noise averaging. On the displayed bare flake C3 (0.0079) does beat a 3×3 average of the Direct map (0.0101) with a higher slope (0.80 against 0.51); on the displayed stack C3 (0.0076) is nearer that average (0.0089) and close to a constant (0.0079); all three on the same pixels.

**Standard practice.** Baselines with the same nine spectra (P-17).

**Strongest reading.** As written, for mean MAE.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** lower for 11 of 11 bare and 9 of 11 stacked samples

### E-03: C3 error is close to repeatability

**Claim (verbatim).** "C3 achieving mean MAEs close to those between repeated high-S/N measurements at approximately tenfold shorter spectral acquisition times per measurement point" (Abstract)

**Internal evidence.** 0.0085/0.0074 = 1.15 and 0.0088/0.0073 = 1.21, as p. 13 states. The claim is about the size of mean errors, which is also the yardstick the paper sets itself (p. 5).

**Literature.** No outside source is needed.

**Alternatives.** Closeness in MAE does not by itself show that spatial detail is recovered: on the displayed stack a uniform map also comes close (Methods, Topic 4). That limits what follows for verification, and is judged under G-02.

**Standard practice.** A null-model MAE beside repeatability would help (P-5). Repeatability comes from three flakes of each type, not the 11 (P-13), and compares two noisy maps (P-3).

**Strongest reading.** As written: mean MAE is 1.15 and 1.21 times the repeatability MAE.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the ratios recompute; closeness in MAE alone does not show the maps suffice for stacking decisions

### E-04: Slope gains are not consistent

**Check.** Fig. 4c,d show C3 slopes below C1 at small R for bare flakes and at large R for stacks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** slopes cross between C1 and C3

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: splits or merges, or none: none
