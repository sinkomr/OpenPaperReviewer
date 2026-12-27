# Group B: Heat capacity

### B-01: Maximum in all six

**Claim (verbatim).** "All six compounds exhibit a maximum in the reduced heat capacity, Cp /T3 , in the temperature range of approximately 2–8 K." (p.10, Conclusion)

**Internal evidence.** Fig. 2 shows clear maxima for corannulene, coronene, perylene and pyrene, and a shallow one for tetracene near 8 K. For pentacene, Cp/T³ (Fig. 2a) shows no clear maximum: the dilution-insert points are nearly flat from 1 to 2.5 K and only the lowest PPMS points form a slight rise and fall near 2.5 K. Tetracene's PPMS points show a similar small bump there that its dilution-insert points do not, so the pentacene feature may be of the same instrumental kind (A-02). The paper calls the tetracene and pentacene maxima weakly resolved (p.3; Discussion), yet the Conclusion counts all six.

**Literature.** Excess heat capacity in ordered molecular crystals is established (C-006), so the four clear cases are unremarkable and credible.

**Alternatives.** The pentacene feature can arise from the choice of c1 subtracted and from the PPMS low-temperature end (A-02).

**Standard practice.** A maximum should be visible in data whose scatter and instrument offsets are smaller than its height (P-10, P-11).

**Strongest reading.** Five compounds show a maximum in Cp/T³ (tetracene weakly) between about 4.8 and 8 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 3a
- **Would settle it:** Repeat pentacene from 1 to 6 K in one calorimeter configuration.
- **Summary:** Clear in four compounds, shallow in tetracene, not evident in pentacene.

### B-02: Raised-cosine rising side

**Claim (verbatim).** "For compounds with well-resolved maxima, the rising side of the heat-capacity excess is consistent with a raised-cosine scaling function with no adjustable shape parameter" (Abstract)

**Internal evidence.** Fig. 4b, read at 600 dpi: corannulene and coronene follow ½(1−cos πx) roughly from x ≈ 0.3 to 1. Perylene and pyrene do so only above x ≈ 0.5. Below that, PPMS (filled) points depart in opposite directions: perylene at x ≈ 0.40–0.43 reads Δ* ≈ 0.05–0.08 against ≈0.35–0.39 from the curve, while pyrene at x ≈ 0.38–0.43 reads ≈0.50–0.58 against ≈0.32–0.39; the dilution-insert points of both lie elsewhere (A-02). Below x ≈ 0.3 pyrene and perylene open points lie high and corannulene lies low. No goodness-of-fit number is given. The amplitude Hmax − c3 is small: with Table 1 and ±10% on each, adding in quadrature gives 1.07 ± 0.85 (perylene), 1.26 ± 0.69 (coronene), 1.60 ± 0.89 (pyrene), 2.54 ± 0.82 (corannulene) mJ K⁻⁴ mol⁻¹. A 0.2 error in c3 moves perylene's Δ* by ≈0.09 at mid-rise. Correlated errors would reduce this; no covariance is given. Supp. 1.5 also says the automated refit returns appreciably different c3 and d for pyrene, one of the four.

**Literature.** Ref. 42's preprint scales the hump with a parabola, 1 − 3(1−T/Tmax)², not a raised cosine (C-005); no cosine function was found in the text of ref. 43 as read (C-004).

**Alternatives.** Any smooth bell-shaped excess normalised to 0 at x=0 and 1 at x=1 looks similar near both ends; the two-oscillator Einstein sum in Fig. 4a also tracks the data, and its statistics are not reported (B-07).

**Standard practice.** Residuals against the fixed curve with error bands, and the same residuals for at least one rival form (P-9, P-11).

**Strongest reading.** With the adopted c1, c3, Hmax and Tmax, the rise is approximately described by the raised cosine above about half of Tmax in the four compounds, and somewhat lower down in coronene and corannulene.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Table 1; Supplementary Note 1, Sec. 1.5; C-005
- **Would settle it:** Residual plots with propagated c1, c3 bands for each compound, with rms against rival forms.
- **Summary:** Agreement holds on the upper rise; perylene and pyrene depart lower down, and the baseline is uncertain.

### B-03: Compound-dependent decay

**Check.** Fig. 4b shows corannulene well above the other three at x = 1.5–2, far beyond point scatter. The differences among coronene, perylene and pyrene alone are small.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Corannulene decays visibly more slowly than coronene and perylene.

### B-04: Values of d

**Check.** The values match Table 1. With the stated ±10%, coronene (3.1 ± 0.3) and perylene (2.9 ± 0.3) include π, so a slower decay than rise is shown only for some compounds (P-9).

**Strongest reading.** d is below π for corannulene, pentacene and pyrene; coronene and perylene are consistent with a symmetric peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Confidence intervals on d.
- **Summary:** With ±10% the upper values are consistent with π.

### B-05: Excess amplitudes

**Check.** (Hmax−c3)/c3 from Table 1 gives corannulene 58%, perylene 19.5%, coronene 30%, pyrene 29%, tetracene 7.4%, pentacene 9.8% (P-3). These carry the large uncertainty noted under B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputed from Table 1: 58, 19.5, 30, 29, 7.4, 9.8%.

### B-06: Spread of Tmax and Hmax

**Check.** 7.9/2.0 = 3.95 and 7.05/3.33 = 2.12, as stated (P-3). The factor four rests on the pentacene value (B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** 7.9/2.0 = 3.95; 7.05/3.33 = 2.1.

### B-07: Einstein comparison reported

**Check.** Methods say GCC and Einstein models were compared by rms, AIC and BIC. Supplementary Note 1.6 gives only qualitative remarks; no statistic or Einstein parameter is printed. The paper does not claim GCC is statistically preferred, so no conclusion changes (P-1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Note 1, Sec. 1.6; p.12, Data analysis
- **Would settle it:** A table of rms, AIC, BIC and parameters for both models on identical points.
- **Summary:** No rms, AIC, BIC or Einstein fit values appear anywhere.

### B-08: Pentacene maximum

**Claim (verbatim).** "Pentacene has the lowest fitted Tmax , approximately 2.0 K" (p.3, Results)

**Internal evidence.** In Fig. 3a the adopted maximum, ≈0.5 above c3, lies at the lower end of the PPMS range, where the two instruments differ by a comparable fraction of it. PPMS points fall toward 1.9 K while the dilution-insert points stay nearly flat. Supplementary Note 1.5 says the automated procedure "finds no stable maximum for pentacene". The paper states in the same paragraph that the tetracene and pentacene peak positions are weakly resolved and test the scaling less strongly.

**Literature.** None relied on.

**Alternatives.** The value of c1 subtracted (c1/Tmax² = 0.085 mJ K⁻⁴ mol⁻¹ at 2 K) and the PPMS low-end behaviour could each create or move the feature.

**Standard practice.** A feature should survive choice of window and instrument (P-10, P-11). The stated caveat covers this claim; its effect on the Conclusion's "all six" is rated under B-01.

**Strongest reading.** The adopted procedure places pentacene's maximum lowest, near 2.0 K; the data do not establish a peak there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 3a; Supplementary Note 1, Sec. 1.5
- **Would settle it:** One continuous data set across 1–5 K.
- **Summary:** 2.0 K is the adopted fit value, but the peak itself is weakly resolved, as the paper says.

### B-09: Refit fails for weak excesses

**Claim (verbatim).** "an independent automated refit also fails to recover the adopted maxima (Supplementary Table 1)" (p.3, Results)

**Internal evidence.** Every entry of Supplementary Table 1, including tetracene Tmax = 7.9 K and pentacene 2.0 K, equals Table 1. Its caption promises 1σ standard errors and "n.d." entries; none appear. The text under it gives the refit outcome in words: 1.45 K for tetracene, no maximum for pentacene, different c3 and d for pyrene, and corannulene, coronene and perylene reproduced "reasonably well". The numbers behind those words are not shown.

**Literature.** Not applicable.

**Alternatives.** The wrong table may have been typeset; the review cannot tell which numbers were refitted.

**Standard practice.** The robustness test should print its own results (P-2, P-4). The text of Supp. 1.5 and the Discussion already concede the instability, so replacing the table would change no conclusion; pyrene's share in the scaling is rated under B-02.

**Strongest reading.** The text reports that the parameters are sensitive to the procedure; the refit values themselves are not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Table 1 against Table 1
- **Would settle it:** Replace Supplementary Table 1 with the refit results and standard errors.
- **Summary:** The cited refit table is identical to Table 1; the outcome is given only in words.

### B-10: Uncertainty propagation

**Claim (verbatim).** "uncertainties in c1 and c3 were propagated into the normalized curves" (p.12, Methods, Data analysis)

**Internal evidence.** Neither Fig. 4 nor Supplementary Fig. 3 shows error bars or bands, and no propagated value is quoted. Supplementary Note 1.5 says the ±10% uncertainties "are estimates, not formal confidence intervals from a full uncertainty-propagation or bootstrap analysis".

**Literature.** Not applicable.

**Alternatives.** The propagation may have been done and not plotted.

**Standard practice.** The bands are what decides whether "consistent with" a curve is informative (P-9); see the estimate under B-02.

**Strongest reading.** The normalised curves are shown for one choice of c1 and c3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Supplementary Fig. 3; Supplementary Note 1, Sec. 1.5
- **Would settle it:** Plot the propagated bands on Fig. 4b.
- **Summary:** No propagated band or value appears for any normalised curve.

### B-11: T5 expansion

**Check.** ½(1−cos πx) = π²x²/4 + O(x⁴), so T³·Δ gives (Hmax−c3)π²T⁵/(4Tmax²), as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Expansion of the raised cosine checked.

### B-12: Normalisation used in Fig. 4

**Check.** Matching the decaying-side points of Fig. 4a (x = 1.49, 1.55, 1.61, 1.74, 1.96) one-to-one to those of Fig. 3b (T = 9.5 to 12.55 K) gives T/x = 6.39–6.42 K at every point, against Table 1's 6.62 K. Read at 600 dpi, uncertainty ≈0.01 in x. At x = 1.96 the plotted Δ* = 0.21 equals (4.88−4.39)/2.54 = 0.19 at 12.55 K, not the value at 1.96 × 6.62 = 13.0 K (≈0.11). The difference is 3%, within the stated ±10% (P-4).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 4a; Table 1
- **Would settle it:** State the Tmax used for each panel, or replot with 6.62 K.
- **Summary:** Fig. 4a's temperature axis for corannulene corresponds to Tmax ≈ 6.4 K, not the tabulated 6.62 K.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
