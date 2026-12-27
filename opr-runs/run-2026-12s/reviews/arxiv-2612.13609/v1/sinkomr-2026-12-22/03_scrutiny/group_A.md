# Group A: Sample, setup and measurement quality

### A-01: Single crystal, two runs

**Check.** The statement is a description of what was done. It also means every κ result has one independent sample, and the paper does not say which run produced which curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated plainly; consistent with all figures.

### A-02: Reproducibility across field histories

**Claim (verbatim).** "Fixed-field measurements of κxx (T ) on this crystal agreed to within approximately 1% across different field histories." (p. 3)

**Internal evidence.** No repeated curves are shown. The number concerns one field at a time; it does not cover comparison between fields or between temperature and field sweeps, which is what the results need. Comparisons the paper's own panels allow differ by more: κ(14 T)/κ(0) at 0.81 K is 0.95 in Fig. 1b and 0.90 in Fig. 2 (see C-03).

**Literature.** No outside source bears on this crystal's repeatability.

**Alternatives.** Different run, contact state or calibration between data sets; nothing in the paper excludes these.

**Standard practice.** Overlaid repeats and error bars (P-3).

**Strongest reading.** Repeats at one field and protocol agree to about 1%; this cannot be checked. Fig. 3b (p. 4) compares the two sweep types to about 1% in κ(18)/κ(14), and Fig. 2 and Fig. 3 agree at 1 K (1.031 against 1.032), so the near-1 K rise does not depend on this sentence; size uncertainty is carried by C-06.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 1b; Fig. 2; Fig. 3b
- **Would settle it:** Plot the repeated fixed-field curves with run labels.
- **Summary:** No repeat data are shown, and other panels differ by more than 1%.

### A-03: No cooling-protocol dependence

**Claim (verbatim).** "In YCOB, we observed no discernible cooling-protocol dependence of κxx under the conditions tested." (p. 3)

**Internal evidence.** No protocol, rate or data are given. **Literature.** [38], [39] concern a different, organic compound and only motivate the test. **Alternatives.** None testable. **Standard practice.** Show fast- and slow-cooled curves. **Strongest reading.** The authors saw no difference under unspecified conditions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Fast- and slow-cooled κxx(T) overlaid.
- **Summary:** No data or description of the protocols tested.

### A-04: Calibration fit residuals

**Check.** Accepted as a description of the fit. A fit residual is not the full calibration error: it omits reference-thermometer error, field stability and the interpolation of ΔR(T,H).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary description of a calibration fit; residuals not shown.

### A-05: Field-sweep and temperature-sweep ratios agree

**Claim (verbatim).** "The ratio κxx (18 T)/κxx (14 T) obtained from field sweeps agrees with that determined from temperature sweeps." (p. 4; Fig. 3b)

**Internal evidence.** In Fig. 3b the diamonds lie within about 1% of the circle curve. The field-sweep curves of Fig. 2 give κ(18)/κ(14) = 1.000, 1.031, 1.019, 0.984 at 1.7, 1, 0.81, 0.58 K (vector coordinates), against about 1.010, 1.032, 1.030 and 1.00 in Fig. 3 at the same or nearest temperatures. Differences of 1 to 1.5% occur where the effect itself is 1 to 4%.

**Literature.** Not applicable.

**Alternatives.** Both sweep types use the same per-field calibrations, so agreement does not test calibration error (P-4). Temperature mismatch or different averaging could explain the Fig. 2 offsets; the paper does not say.

**Standard practice.** State how the diamonds were derived (P-7).

**Strongest reading.** The two sweep types agree in sign and roughly in size near 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3b
- **Would settle it:** Tabulate the κ values behind the diamonds and behind Fig. 2.
- **Summary:** Holds within Fig. 3b to about 1%; Fig. 2 gives lower ratios at three temperatures.

### A-06: Lead heat leak small

**Check.** 14 nW/K / 7.2 µW/K = 0.19%. Four sets of two 25 µm × 3.1 cm and two 10 µm × 1.3 cm wires give Σ(A/L) ≈ 1.75e-7 m, so 14 nW/K implies κ(manganin) ≈ 0.08 W/K/m at 1 K, a plausible value. The value in [41] was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic and geometry are self-consistent.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
