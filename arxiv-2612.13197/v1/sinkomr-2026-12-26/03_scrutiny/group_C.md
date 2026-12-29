# Scrutiny, group C: Compression measurement system

### C-01: Direct measurement of compression

**Claim (verbatim).** "it enables straightforward and direct measurement of gain compression corresponding to the broadband noise signal input at arbitrary temperatures between the two load temperatures." (Sec. 3.1, p. 4; Sec. 6)

**Internal evidence.** Fig. 8, from the marker coordinates in the PDF: a straight line through the 31 wire-grid points (91–283 K) has rms residual 0.006 µW on 2–4 µW (structured, up to ±0.5 %). A quadratic term is +(3.8 ± 3.2)×10⁻⁷ µW/K², consistent with zero and of the opposite sign to compression. Those points extrapolate to 4.31 µW at 298 K; the 298 K point, taken with a load in front of the horn, is 4.22 µW, 2.0 % lower. A smooth law P ∝ x(1 − kx) that fits the grid points cannot make a step of that size.

**Literature.** The method is attributed to Tong et al. 2009 [C-006, not opened].

**Alternatives.** A difference between the two optical paths (estimated grid scale against a direct load, mismatch, standing waves): about 8 K in relative temperature would give the step. In reply, the Fig. 9 values change with gain and between mixers, which a fixed temperature error would not do, so part may be compression. No null measurement separates the two.

**Standard practice.** Compression read from curvature within one optical configuration, or a null control (P-4, P-12).

**Strongest reading.** The system varies the input load continuously and the response is straight to within about 0.5 % from 91 to 283 K; compression at 298 K rests on one point in another configuration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Sec. 4.2
- **Would settle it:** The 298 K deviation for a path known not to compress (for example a strongly attenuated input or a much lower gain), through the same two configurations.
- **Summary:** The grid gives a smooth load sweep, but the only raw data show no curvature in it; the compression comes from a separate 298 K point.

### C-02: Actual load temperature range

**Check.** The range corresponds to about 6–7 % of the other load leaking in at each end. The measurements behind it are not in the paper; its accuracy matters for C-01 and D-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Would settle it:** The measured losses with uncertainties and the resulting temperature error.
- **Summary:** The insertion-loss and coupling measurements are not given, nor an uncertainty.

### C-03: LN2 reflections harmless

**Check.** C-007 was not reached. No measurement in the paper tests reflections, which bear on the path difference in C-01.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.3; C-007
- **Would settle it:** The cited passage, or a measurement with the cold-load surface moved.
- **Summary:** The cited memo could not be opened.

### C-04: Fit procedure and the 1.8 % example

**Claim (verbatim).** "In this example, the gain compression was calculated to be 1.8%." (Fig. 8 caption; Sec. 4.2)

**Internal evidence.** Refitting the marker coordinates and taking the 298 K deviation: fit below 150 K, 0.5 % (±0.25 % from the fit); below 170 K, 1.2 %; below 200 K, 1.4 %; all wire-grid points, 2.0 %. The dashed line drawn in Fig. 8 has the slope and intercept of the all-grid fit and passes 1.9 % above the point. The text says the gain is found by fitting lower-temperature data "(e.g., < 150 K)".

**Literature.** Not needed.

**Alternatives.** 1.8 % is close to the drawn line, so the figure supports the number for a fit over nearly all grid points; it is the stated procedure that does not give it.

**Standard practice.** State the window and show the result does not depend on it (P-6).

**Strongest reading.** The 298 K point lies about 2 % below the drawn line; with lower-temperature fit windows the value is 0.5–1.4 %, a range wider than the quoted ±0.5 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Sec. 4.2
- **Would settle it:** The fit window used for every point in Fig. 9 and the values for other windows.
- **Summary:** About 1.8 % follows from a fit over nearly all grid points, not from the text's example of below 150 K, which gives about 0.5 %.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
