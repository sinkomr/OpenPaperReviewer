# Group C: gain and bandwidth

### C-01: 20 dB from 19.6 to 25.6 GHz

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** Fig. 2(a,b) show peaks of 19.6–20.5 dB spanning 19.6–25.6 GHz; Fig. 2(c) has about 50 (7–3) and 24 (8–2) operating points, and the branches overlap from 21.8 to 22.8 GHz. Each setting covers only a few MHz, and neighbouring points are roughly 0.07 GHz apart on 7–3 and up to 0.34 GHz apart on 8–2. "Continuously" therefore rests on flux and pump tuning being continuous (Fig. 1c), not on gain measured at every frequency. Gain is pump-on over pump-off (p. 2), not referred to the input (P-10).

**Literature.** Demonstrating tunable coverage with sampled operating points is how [C-009] presents its "almost any frequency" range.

**Alternatives.** A mode collision or idler-mode gap between sampled points could leave holes; the 8–2 spacing does not exclude it.

**Standard practice.** A dense tuning map, or a statement of the tuning step.

**Strongest reading.** 20 dB on/off gain was reached at every sampled setting across 19.6–25.6 GHz, with tuning expected to fill the intervals.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sampled settings span the range; filling between them is inferred from continuous tuning.

### C-02: pump below 32.2 GHz

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** No figure, table or text reports any pump frequency. Using the model mode values read from Fig. 1(d) (mode 3 ≈ 9.8, mode 7 ≈ 23.1 GHz at zero flux, ±0.2), the top of the 7–3 branch (22.8 GHz) would need about 22.8 + 9.7 = 32.5 GHz. Modes 2 and 3 are not measured, so this estimate cannot contradict the statement. That the pump is well below 2f_s (about 39–51 GHz) follows from the scheme.

**Literature.** Not applicable.

**Alternatives.** The real idler modes may lie below the model values.

**Standard practice.** Tabulate pump frequency and power per operating point (P-3).

**Strongest reading.** The pump is far below twice the signal frequency.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract, Fig. 1(d); no pump data
- **Would settle it:** a list of pump frequencies against signal frequency.
- **Summary:** No pump frequency is reported; a model estimate gives about 32.5 GHz at one end.

### C-03: bandwidth 2.6–11.7 MHz

**Check.** Fig. 2(c) spans 2.6 to 11.7 MHz, matching the text; BW20 = BW·sqrt(G)/10 is a small correction for peaks of 19.6–20.5 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The range matches Fig. 2(c).

### C-04: NDPA model and gain response

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** The two insets of Fig. 2 show fits with three free parameters (κ_i, |λ|, δ) following the traces over ±100 MHz. Only two of about 75 traces are shown with fits; no residual statistic is given.

**Literature.** Eqs. S4–S7 are the standard two-mode Langevin result; this review re-derived Eq. S5 and the high-gain bandwidth factor α/|1−2α| and agrees.

**Alternatives.** Any single-pole amplifier gives a near-Lorentzian peak, so the shape alone discriminates little.

**Standard practice.** Residuals or fit quality over all traces.

**Strongest reading.** The standard model fits the displayed traces.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The shown traces are well fitted by the textbook model.

### C-05: NDPA model and gain–bandwidth behaviour

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** Fig. 2(c) compares measured BW20 with a "harmonic-mean prediction" from Eq. (2). κ_s comes from one-tone spectroscopy, but κ_i comes from the NDPA fit of the gain trace itself (p. 2; supplement I.B). The fitted curve's width, set by κ_s and κ_i, is the quantity being "predicted". The agreement therefore mainly checks that the fit and the analytic bandwidth formula agree with each other. Gain is about 20 dB at every point, so no gain–bandwidth trade-off is measured.

**Literature.** The formula is standard; the independence of its inputs is what matters here.

**Alternatives.** An amplifier with a different bandwidth mechanism would still give agreement, since κ_i would absorb it.

**Standard practice.** κ_i measured independently (one-tone spectroscopy of modes 2 and 3), or a pump-power sweep showing sqrt(G)·BW constant (P-9).

**Strongest reading.** The fitted widths and the analytic expression are mutually consistent at 20 dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, supplement I.B, Fig. 2(c)
- **Would settle it:** an independent κ_i, or gain versus bandwidth at several pump powers.
- **Summary:** The prediction uses κ_i fitted from the same traces, so it is not an independent test.

### C-06: internal loss is non-negligible

**Check.** No κ_int, κ_ext or α_s value appears anywhere. This matters because pump-off reflection H_off = |1−2α|² at resonance sets how far the net gain falls below the quoted on/off 20 dB.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2–3; supplement I, III.B
- **Would settle it:** a table of κ_s, κ_s,ext, κ_i and H_off per operating point.
- **Summary:** Asserted without any loss or coupling value.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: the abstract's model sentence split into C-04 and C-05
