# Group E: Gate-error correlation

### E-01: RB follows the relaxation-limited trend

**Claim (verbatim).** "The RB infidelity follows the relaxation-limited estimate at the level of slow temporal trends" (Sec. III.B, p. 5)

**Internal evidence.** Fig. 3(b) plots the two traces on separate axes (about 2.0–3.3 and 0.5–1.1 ×10⁻³), so overlap in the figure is not agreement in size: relaxation is roughly a third of the error or less. The paper says the TLS is not the only contributor.

**Literature.** r = tΓ1/3 is the relaxation-limited error per gate in O'Malley et al. [C-006].

**Alternatives.** Common slow drift; the off-TLS run addresses this.

**Standard practice.** State the regression slope as well as the correlation (P-20).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-006
- **Summary:** The smoothed traces share their slow excursions, at different absolute scales.

### E-02: Correlation on and off the TLS

**Claim (verbatim).** "the on-TLS dataset has a zero-lag correlation of ρ0 = 0.618 with p = 5.0 × 10−4" (SM Sec. IV; p. 5)

**Internal evidence.** ρ0 = 0.618 with p = 5×10⁻⁴ (the floor for 2000 shifts, 1/2001) on the on-TLS run and −0.0507, p = 0.64 off. The value refers to 5 s averages (see E-04). ρ0² = 0.38.

**Literature.** Not needed.

**Alternatives.** Shared slow drift can give high ρ on smoothed series; circular shifting keeps autocorrelation, which is appropriate.

**Standard practice.** One run each; the off run is about half as long (P-6, P-14).

**Strongest reading.** As written, for these two runs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Sec. IV, Fig. S9
- **Summary:** Stated for 5 s moving averages with a circular-shift test.

### E-03: TLS-induced fluctuations correlate with gate errors

**Claim (verbatim).** "We correlate TLS-induced fluctuations with gate-level errors using randomized benchmarking." (Abstract)

**Internal evidence.** The interleaved on-TLS run correlates (E-02) and the off-TLS run does not; the off-TLS run also has lower mean Γ1 and lower mean infidelity.

**Literature.** The relaxation limit formula is standard [C-006].

**Alternatives.** Time-of-day drift: the two runs are separate in time, so the control is not simultaneous. A smaller Γ1 variance off resonance would lower ρ even with the same coupling of errors to Γ1. Neither removes the on-resonance correlation.

**Standard practice.** Repeats or interleaving of on and off points would strengthen it (P-6).

**Strongest reading.** As written: on one operating point of one qubit, gate error tracks the TLS-affected relaxation rate in part.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. S9
- **Summary:** A significant on-resonance correlation is absent in the off-resonance run.

### E-04: Correlation printed in Fig. S9 panel

**Claim (verbatim).** "Comparison of randomized-benchmarking infidelity on and off the TLS feature" (SM Fig. S9 (panel label ρ0 = 0.118))

**Internal evidence.** The Fig. S9 panels print ρ0 = 0.118 (on) and −0.002 (off). The text says 0.618 and −0.0507 are for the 5 s averaged traces of the same figure. The labels are presumably correlations of the unaveraged points, but neither caption nor text says so.

**Literature.** Not needed.

**Alternatives.** A label left from an earlier analysis.

**Standard practice.** Label what each number is computed on (P-12).

**Strongest reading.** The labels are correlations of a different version of the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S9
- **Would settle it:** State which data the panel values use.
- **Summary:** Panel labels give 0.118 and −0.002; text and Fig. 3 give 0.618 and −0.0507.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
