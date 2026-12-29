# Group D: low-density decay and rise

### D-01: single-exponential fits

**Claim (verbatim).** "Single-exponential fits, N(t) = N0 exp(−t/τ), yield decay times of 6.5–8.6 ps" (Sec. III, p.9, Fig. 6)

**Internal evidence.** The drawn fit curves cannot be N0 exp(−t/τ) with the labelled τ. A 6.5 ps exponential from 0.517×10^17 at 2.1 ps would reach 0.13 at 11.0 ps; the drawn curve ends at 0.261. Fitting A exp(−t/τ) + C to the drawn curve coordinates reproduces all three to rms 1×10^-4 (10^17): τ = 6.47, 8.61, 6.95 ps, the labelled values, with C = 0.172, 0.085, 0.059, which is 33%, 31% and 42% of the value at 2.1 ps. Without C the best single exponentials give τ = 12.7, 14.2 and 16.0 ps and visibly worse residuals.

**Literature.** Not applicable.

**Alternatives.** The curves could be another two-component form; none is stated. The reading relies on the solid lines being the fits, as the caption says.

**Standard practice.** State the function including any offset (P-6).

**Strongest reading.** Each 2–11 ps decay is described by a component of 6.5–8.6 ps on top of a large constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Sec. III, p.9
- **Would settle it:** The fit function and parameters used.
- **Summary:** The plotted fits contain an undisclosed offset of 31–42% of the signal.

### D-02: exponential decay with 7 ps lifetime

**Claim (verbatim).** "At low densities, the decay becomes approximately exponential, with a carrier lifetime of about 7 ps." (Abstract)

**Internal evidence.** The 7 ps comes from the fits of D-01, which leave out the offset from the description. The longer records show the signal persisting: at 0.23 µJ cm^-2 it is about 0.46×10^-3 at 2 ps, 0.30 at 10 ps, 0.23 at 20 ps and 0.14 at 40–50 ps (vector, Fig. 4a). A 7 ps exponential would leave 6% of the 2 ps value at 22 ps; about half remains.

**Literature.** [3] uses an 8 ns radiative lifetime taken from earlier work [C-001], and terahertz work on an In-rich multilayer assigns about 100 ps to defect recombination [C-008]; different samples, so context only.

**Alternatives.** The 7 ps part could be cooling or gap recovery rather than loss of carriers; hot carriers shape early InSe signals [C-002].

**Standard practice.** Fit the full 75 ps record with all components (P-7).

**Authors' best reply.** Sec. III (p.10) calls τ an "effective low-injection decay time", and the Fig. 6 curves follow the data over 2–11 ps. This supports a fitted component over that window, not a single exponential or a carrier lifetime.

**Strongest reading.** Over about 2–11 ps the low-density decay is described by an exponential component near 7 ps on top of a constant.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 6, Sec. III p.10
- **Would settle it:** Fits of the low-fluence records to 75 ps or longer with every component reported.
- **Summary:** A 7 ps component fits 2–11 ps, but about half the signal remains at 20 ps.

### D-03: no fluence trend in the fitted times

**Check.** 6.9±2.6, 8.6±1.6 and 6.5±0.4 ps at rising density show no monotonic trend; the largest difference is about 1.3 combined standard deviations. This is a statement about the fitted components only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The three fitted values agree within their stated errors.

### D-04: sub-picosecond rise

**Claim (verbatim).** "We also resolved an initial rise of the band-edge response with a time constant of less than 1 ps" (Abstract)

**Internal evidence.** Fig. 6 labels 0.6±0.3, 0.5±0.2 and 1.0±0.2 ps, so "less than 1 ps" holds within the errors. The rise is visibly slower than the onset near time zero. The pulse duration and cross-correlation are not stated (Q-9), and the rise fits start near 0.2 ps.

**Literature.** Cooling times of 0.6–1 ps and longer are reported for InSe crystals [C-002].

**Alternatives.** Instrument response; with femtosecond pulses it should be shorter than this.

**Standard practice.** State the time resolution (P-2).

**Strongest reading.** As written, to about 1 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Fitted rise times are 0.5–1.0 ps; time resolution is not stated.

### D-05: rise attributed to cooling

**Check.** Pumping 1.8 eV above the probe energy makes cooling the ordinary reading, and it agrees in scale with measured InSe cooling times [C-002]. The paper words it as an attribution; no pump-energy test is made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The ordinary mechanism, consistent with prior InSe measurements.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
