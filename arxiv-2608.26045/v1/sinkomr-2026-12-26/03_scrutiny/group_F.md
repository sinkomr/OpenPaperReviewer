# Phase 3: Group F, scanning laser microscopy and oxygen mapping

### F-01: Reduced-Tc foot

**Check.** The transport curve after EM has a foot reaching zero near 40 K, absent before. Its location in the driven arm comes from SLM and optics. A foot shows a lower-Tc part in series, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transport after EM shows a broad foot down to about 40 K.

### F-02: First use of SLM

**Check.** Two web searches found no earlier SLM Tc mapping of electromigrated samples. The claim is qualified by the authors and a limited search cannot exclude prior work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No earlier SLM study of electromigrated samples was found in a limited search.

### F-03: Doping to oxygen content

**Claim (verbatim).** "the oxygen content (7 − δ) derived from the experimental correlation between p and oxygen stoichiometry reported by Liang et al. [47]." (Sec. 3.4, p. 8; Fig. 5 caption)

**Literature.** Liang et al. fit p against the c-axis length, not against oxygen content, and state that p and c "depend not only on the oxygen content but also on the degree of oxygen ordering" [C-009]. They do give Tc against content and estimate p for chain-ordered crystals: 0.097 at x = 0.50, 0.132 at x = 0.75 (ortho-III), a value between for x = 0.67 (ortho-VIII, about 0.12 by their construction), and 0.194 at x = 1.

**Internal evidence.** The two colour bars in Fig. 5b are one linear scale, p = 0.08 + 0.2(7−δ − 6.5): 6.50 ↔ 0.080, 6.75 ↔ 0.130, 6.90 ↔ 0.160, 7.00 ↔ 0.180. Against Liang's ordered-phase values it differs by 0.017 in p at 6.50, 0.002 at 6.75 and 0.014 at 7.00, up to about 0.09 in content.

**Related.** Liang et al. also find that the Tc parabola used for p underestimates p between 0.09 and 0.15 in YBCO, with Tc up to 17 K below the parabola; no correction is applied (P-12).

**Reply from the paper.** The text calls the values rough ("roughly 6.5 to 6.85") and rests them on an experimental correlation; for ordered crystals Ref. [47] does provide points that a straight line can approximate. It does not provide the line used, or a conversion for the disordered chains left by electromigration.

**Strongest reading.** The right colour bar is an approximate linear conversion, loosely anchored on Liang's values for ordered crystals; it is not a unique correlation, and electromigrated chains have no single conversion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-009; paper: Fig. 5b
- **Would settle it:** State the conversion used; calibrate content against an independent measurement such as c-axis length via the Liang p(c) relation.
- **Summary:** The linear content scale only approximates Ref. [47], which says p is not unique in oxygen content.

### F-04: Quantitative oxygen map

**Claim (verbatim).** "spatially resolved superconducting response obtained by SLM, which enabled quantitative mapping of oxygen content from approximately 6.50 in the targeted terminal to 6.85 in pristine regions." (Sec. 4, p. 11; Abstract)

**Internal evidence.** Each pixel's Tc is taken where R departs from zero, while Tc,max = 89.3 K is a maximum-slope value: two criteria, so p is biased low, and pristine areas map at p ≈ 0.14–0.15 though the pristine film defines p = 0.16. The paper assigns this to convolution, which does not explain areas far from the damage. The local SLM curve from the centre of the depleted region falls mostly between 95 and 82 K, like the whole device, so the pixel value rests on a small low-temperature tail.

**Cross-check.** XRD after three runs moves c from 11.695 to 11.708 Å. With Liang's p(c) formula that is p ≈ 0.17 to 0.14, and with the paper's linear c-interpolation a content change of 0.08; p = 0.08 would need c ≈ 11.76 Å. Device and dose differ from Fig. 5, so this does not refute the map, but no independent method confirms 6.50 (P-6). No uncertainty is given (P-2).

**Literature.** The content conversion is only an approximation to the cited work (F-03).

**Reply from the paper.** Sec. 3.4 hedges the values ("approximately", "roughly") and names laser-spot convolution. The abstract and Sec. 4 still call the mapping quantitative, so the hedge is not carried into the conclusion.

**Strongest reading.** SLM locates a strongly Tc-suppressed region in the driven arm; its content is an indicative estimate, not a quantitative measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S3a, Sec. 3.4; C-009
- **Would settle it:** XRD and SLM on the same device after the same runs, with a single Tc criterion and error bars.
- **Summary:** A reduced-Tc region is mapped; the oxygen numbers are not validated and XRD amplitudes are several times smaller.

### F-05: Apparent enlargement

**Check.** A 1.5 µm spot with thermal spreading would enlarge a feature. No thermal length is stated and no deconvolution done; Ref. [48] describes time-resolved SLM as a method [C-018], Ref. [29] was read only as an abstract [C-020]. Relaxation or a later EM state could also differ between images.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; C-018; C-020
- **Would settle it:** A measured point-spread function on a sharp pristine edge.
- **Summary:** Plausible, but the thermal spread is not measured or deconvolved.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
