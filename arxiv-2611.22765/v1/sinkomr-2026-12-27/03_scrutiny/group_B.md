# Scrutiny, group B: NaCl observations

### B-01: Velocity rises with gradient

**Check.** At equal plotted temperature the 35, 25 and 15 K/mm series are ordered for both concentrations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** At equal plotted temperature the 35, 25 and 15 K/mm series are ordered for both concentrations.

### B-02: Velocity rises towards the front

**Check.** v_b rises from about 0.7 to 3–7 µm/s towards the front; some series flatten or dip in the last bin or two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** v_b rises from about 0.7 to 3–7 µm/s towards the front; some series flatten or dip in the last bin or two.

### B-03: Concentration dependence

**Claim (verbatim).** "they are nearly insensitive to the salt concentration c0 in the initial solution." (p. 2, Fig. 2a)

**Internal evidence.** Interpolating the extracted Fig. 2a points on a common 0.5 K grid above 2 K, the ratio v(1e-2)/v(1e-3) averages 1.18, 1.17 and 1.08 at 15, 25 and 35 K/mm. Median standard errors are about 2%.

**Literature.** None needed.

**Alternatives.** Scatter between experiments (not reported), an inclusion-size difference or a small temperature offset could give such a shift.

**Standard practice.** Replicate experiments to separate run-to-run scatter from a concentration effect (P-18, P-19).

**Strongest reading.** A tenfold change in c0 changes v_b by at most about 20%, far less than proportionally.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Repeated runs at each concentration, including 1e-1 M.
- **Summary:** The 1e-2 M series are on average 8–18% faster than the 1e-3 M series, well above the plotted standard errors, over one decade only.

### B-04: NaCl collapse

**Claim (verbatim).** "Remarkably, we find that all experiments conducted on NaCl collapse on a single master curve, independently of the imposed temperature gradient and initial salt concentration." (p. 4, Fig. 2b)

**Internal evidence.** Dividing by Gi removes the factor-of-two gradient spread of Fig. 2a. The fitted D of the six series spans 222–269 µm²/s (±10%), and v_b(T0−T)/Gi at fixed temperature spreads by up to about ±15–20%; the 1e-3 M series lie low (B-03).

**Literature.** Not needed.

**Alternatives.** None needed for the observation.

**Standard practice.** Quote the residual spread (P-19, P-21).

**Strongest reading.** Gradient scaling collapses NaCl data approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Residuals of each series from the common curve with run-to-run uncertainties.
- **Summary:** Normalising by Gi brings the six series together to within a band of roughly ±20%, with a systematic concentration offset larger than the error bars.

### B-05: Inverse-temperature law (NaCl)

**Claim (verbatim).** "In most of the temperature range, however, the migration velocity increases following the (T0 − T )−1 prediction Eq. (1) for all datasets." (p. 4, Fig. 2b)

**Internal evidence.** Fits to the extracted points above 1.5 K give series exponents of −0.76, −0.91, −0.99 (1e-2 M) and −0.91, −0.88, −0.93 (1e-3 M). Local exponents over 1.5–6 K are −0.70 to −0.84; above 6 K mostly −0.95 to −1.09 (the short 15 K/mm series differ). Pooled Fig. 6b data give −0.58 at 1.5–3 K, −0.89 at 3–6 K, −1.01 at 6–10 K. v_b(T0−T)/Gi is about 15% lower at 1.5–3 K than on the plateau.

**Literature.** Not needed.

**Alternatives.** A temperature offset explains the curvature: fitting all NaCl points to C/(T0−T+δ) gives δ ≈ 1.2 K (reviewer's fit). Salt accumulation at the front (T_front below T0), an error in the front position, or the effects in C-06 could give it. The paper tests none.

**Standard practice.** Fit a free exponent and vary the lower cut (P-9).

**Strongest reading.** For NaCl, v_b/Gi follows 1/(T0−T) to about 10% above roughly 3 K; the departure extends beyond the stated 1.5 K. That is still most of the measured 0–19 K range (p. 4), and raising the fit cut to 3 K changes the NaCl D by about 3%, so no conclusion changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 6b; Fig. 2a
- **Would settle it:** Free-exponent fits against lower cut, with the front temperature measured.
- **Summary:** The law holds above about 3 K, not 1.5 K (series exponents over 1.5–6 K are −0.70 to −0.84); it still covers most of the range and D barely changes.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04, B-05
- Registry changes made in this phase: none
