# Phase 3: Group C, Count rate

### C-01: 3-dB count rate

**Claim (verbatim).** "The system achieves a 3-dB count rate of 2.2 Gcps" (Sec. 2.2, Fig. 2g)

**Internal evidence.** Fig. 2g crosses 0.5 at about 2.2 Gcps (reading ±0.05). App. C explains the divider used above the TDC transfer limit. **Literature.** A 32-nanowire array reported 1.5 Gcps [C-002]. **Alternatives.** Crosstalk or reflections counted as events would raise the rate; App. A gives <1% thermal crosstalk at the operating bias. **Standard practice.** Error bars are absent (P-3), which does not affect the value at this precision. **Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g, App. C
- **Summary:** The curve crosses 0.5 near 2.2 Gcps.

### C-02: Maximum count rate

**Check.** This claim covers the count rate only; the efficiency is B-04.

**Internal evidence.** The last point of Fig. 2g lies at about 4.6 Gcps with normalized SDE about 0.065. Counts were scaled from a 1/50 event divider.

**Literature.** A 32-nanowire array reported 3 Gcps as its largest measured rate at 8% SDE [C-002].

**Alternatives.** Reflections (visible at 7 ns in Fig. 2e) could be counted as extra events deep in saturation; no check at this rate is shown.

**Standard practice.** Stating the efficiency at the maximum rate would be useful.

**Strongest reading.** As written, with the note that efficiency there is about one fifteenth of its low-rate value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, App. C
- **Summary:** A recorded point near 4.5 Gcps exists, at about 7% relative efficiency.

### C-03: Agreement with dead-time estimate

**Check.** 31/7.1 ns = 4.37 Gcps; the 3% gap is explained by the dead-time definition. Basis: paper: Sec. 2.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2
- **Summary:** 31/7.1 ns = 4.37 Gcps; the 3% gap is explained by the dead-time definition.

### C-04: Readout adds no loss

**Claim (verbatim).** "The count-rate dependence of the array efficiency up to the 3-dB point is thus described by the intrinsic recovery of the nanowire alone, leaving no observable count-rate-dependent loss from the readout network." (Sec. 2.2)

**Internal evidence.** Recomputed: 1 − 1 Gcps × 7.1 ns/31 = 0.771; 0.5 × 31/7.1 ns = 2.18 Gcps. At 1 Gcps the measured loss (0.27) exceeds the model (0.23) by about a sixth. A non-paralyzable model with a dead time taken at the onset of recovery is approximate, so it cannot resolve a readout contribution of a few per cent either way.

**Literature.** None cited.

**Alternatives.** Gradual efficiency recovery (7–10 ns), unequal illumination and readout effects could each supply the difference.

**Standard practice.** A model using the measured recovery curve and per-channel rates.

**Strongest reading.** A dead-time estimate reproduces the 3-dB point and explains most of the loss below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Fig. 2g
- **Would settle it:** Model the roll-off with each channel's measured recovery curve and rate.
- **Summary:** The 3-dB point matches, but loss at 1 Gcps is 27% against 23% predicted.

### C-05: Efficiency at 1 Gcps

**Claim (verbatim).** "an absolute system detection efficiency (SDE) of 54.8%" (Abstract; Sec. 2.2)

**Internal evidence.** 0.73 × 75.1% = 54.8%. The figure is the normalized roll-off multiplied by the plateau TE efficiency of Fig. 2f. If the roll-off was measured at the parallel bias of 0.77 Isw, where Fig. 2f reads about 71%, the absolute value would be about 52%. The bias of Fig. 2g is not stated; it is described as the parallel system, which Sec. 2.3 says ran at 0.77 Isw. Against this, the single-channel curves (Figs. A1c, A2) sit close to their plateaus at the working point, so the shortfall may be smaller than the array curve of Fig. 2f suggests. The value holds for TE light; TM light gives 62.6% at low rate.

**Literature.** None cited.

**Alternatives.** If Fig. 2g and 2f were taken at the same bias the product is right; the paper does not say so.

**Standard practice.** Absolute SDE measured at the quoted rate and bias, with uncertainty.

**Strongest reading.** At about 1 Gcps the array keeps about 73% of its low-rate efficiency; the absolute TE value is roughly 52–55% with unstated uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Fig. 2f, 2g, A1c, A2
- **Would settle it:** Measure absolute SDE directly at 1 Gcps at the operating bias.
- **Summary:** A product of a normalized value and the plateau SDE, not a measurement at the operating point.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
