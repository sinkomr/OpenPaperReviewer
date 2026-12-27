# Group D: Experimental maps against the Rietveld reference

Values below are read from Figs. 7–9 by inverting each panel's colourbar (method, reading uncertainty and check in `00_extraction.md`, section 3). "Relative difference" is |HQNN − Rietveld| / Rietveld on pixels where the Rietveld value exceeds 2 % of the colour scale; the paper's own error row equals this quantity (reproduced to within 0.01). The comparison is against the Rietveld reference of A-07, whose accuracy is not established, so these are differences between two analyses, not errors against a known truth. In Phase 7 the values were re-derived by a separate re-implementation (own panel and colourbar detection, centre-pixel sampling, circular exclusion of the inset, Rietveld > 5 % of scale): medians agree to within 0.005 and the fractions above 30 % to within 0.03 (for example Fig. 9 Al 0.674, graphite 0.198, Cu 0.076; Fig. 8 Al 0.283, Cu 0.168), so none of the values below depends on the first digitisation's choices.

### D-01: SOFC regions resolved

**Check.** Fig. 7 shows, in both the Rietveld and HQNN rows, the NiO-rich anode support with its seven pores, the YSZ electrolyte and the thin LSM ring; the HQNN maps reproduce these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 7 HQNN row shows the anode, electrolyte and LSM ring in the same places as the Rietveld row

### D-02: Bulk SOFC relative errors "typically below 5–10%"

**Check.** Digitised median relative difference is 0.062 for YSZ and 0.046 for NiO; 75 % (YSZ) and 87 % (NiO) of masked pixels are below 10 %, and 40 % and 54 % below 5 %. The statement as worded ("typically below 5–10%") matches. Caveats: "bulk" is the authors' term, the reference is A-07, and in absolute terms the mean absolute difference is about 3 wt.% for both phases (digitised; the weight fractions there are about 45–55 wt.%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** median relative differences of 6 % (YSZ) and 5 % (NiO), 75–87 % of pixels below 10 %, match "typically below 5–10%"

### D-03: NiO and YSZ channels reproduced without blurring

**Check.** The anode pore pattern is the same in both rows of Fig. 7 and edges are sharp. The HQNN NiO map shows pixel-to-pixel speckle that the Rietveld map lacks, but nothing resembling blur or bleed-through is visible. The claim is qualitative and Fig. 7 supports it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7 shows the pore pattern unblurred in the HQNN row, with some pixel speckle

### D-04: LSM cathode layer captured, so "subtle" signals are preserved in the quantum feature space

**Claim (verbatim).** "Crucially, the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN, demonstrating that subtle, localised diffraction signals are successfully preserved within the compressed 18-dimensional quantum feature space." (Sec. 3.2, p. 9)

**Internal evidence.** The LSM ring is located correctly in the HQNN map (Fig. 7). Digitised, the median relative difference for LSM is 0.116, with 44 % of masked pixels under 10 % and 14 % over 30 %, the worst of the three SOFC phases. The authors describe the layer as "high-concentration", which is not a subtle signal; there is no test with a weak or low-fraction phase. That the quantum feature space is what preserves the signal is not tested (no classical comparison).

**Literature.** C-009 on the need for classical controls.

**Alternatives.** Any compression that keeps the strong LSM reflections would locate the ring.

**Standard practice.** A baseline with equal-size classical features (P-27).

**Strongest reading.** The HQNN maps place the thin LSM layer correctly, with a median relative difference of about 12 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 LSM column; C-009
- **Would settle it:** the LSM map from a classical 18-feature baseline
- **Summary:** the LSM ring is placed correctly (median difference ≈12 %); that a quantum feature space preserved "subtle" signals is not tested

### D-05: "Quantitative spatial phase maps in strong agreement with classical Rietveld refinement"

**Claim (verbatim).** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" (Abstract)

**Internal evidence.** Evidence is Figs. 7–9 only; the paper gives no table or statistic of agreement (no parity plot, mean absolute difference, correlation or R² for the experimental maps), and the text's own numbers are "below 5–10%" and "well below 5%" (D-02, D-06). Digitised results, by phase:

| Map | median relative difference | share of pixels > 30 % |
|---|---|---|
| SOFC YSZ, NiO, LSM weight fraction | 0.062, 0.046, 0.116 | 0.02, 0.04, 0.14 |
| Battery LCO, graphite weight fraction | 0.036, 0.041 | 0.05, 0.20 |
| Battery Cu, Al weight fraction | 0.163, 0.286 | 0.30, 0.48 |
| Battery LCO, graphite, Cu scale factor | 0.151, 0.197, 0.074 | 0.06, 0.38, 0.02 |
| Battery Al scale factor | 0.674 | 0.75 |

For the Al scale factor the HQNN values are on average 0.26 below Rietveld on a mean of 0.56 (about half). Within the YSZ bulk, the correlation between the HQNN and Rietveld pixel values is only 0.73, so the network reproduces the large contrasts between regions and only partly the variation within a phase.

**Literature.** The same group's classical network (C-006) reports scale-factor relative errors below 5 % on its simulated test case and Rietveld-comparable maps on an experimental five-phase dataset; this comparison is made on a different system and is context, not a standard.

**Alternatives.** The agreement for the dominant phases follows from the training ranges being set from the same samples (A-02) and from strong reflections that any regressor can use; the agreement is within one sample each. A shared structural model between the simulator and the reference (A-07) also cannot be excluded.

**Standard practice.** Quantify agreement with a parity plot and statistics over the map for each phase, with the reference's own uncertainty, and say which phases fall short (P-3, P-21, P-24, P-25). None of this is shown.

**Strongest reading.** For the dominant phases (SOFC YSZ and NiO; battery LCO weight fraction) the HQNN maps reproduce the Rietveld maps with a median relative difference of about 4–6 % (LSM 12 %). For the minor and metallic phases and for the scale factors the differences are larger, 16–67 % at the median for Al and Cu weight fractions and the Al scale factor, and the paper does not quantify agreement. "Strong agreement" is established for the dominant phases only, and "quantitative" has no stated accuracy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7–9; Sec. 3.2–3.3 pp. 8–11; C-006
- **Would settle it:** pixel-wise parity plots and statistics (bias, MAE, R²) for every phase, with the per-pixel Rietveld uncertainty, and the same statistics for a classical baseline
- **Summary:** dominant phases agree to about 4–6 % at the median; Al, Cu and several scale factors differ by 16–67 %; no agreement statistic is reported

### D-06: LCO and graphite errors "well below 5%" across the bulk electrodes

**Claim (verbatim).** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers." (Sec. 3.3, p. 9)

**Internal evidence.** Digitised from Fig. 8: LCO median 0.036, with 55 % of masked pixels under 5 % and 73 % under 10 %; graphite median 0.041 with 51 % under 5 % and 20 % over 30 % (mean 0.165). So the median is below 5 % but "well below" does not hold and about half of the pixels of each phase exceed 5 %. The visible error maps (colour scale 0–1) show speckle at 0.2–0.6 through the graphite layers. A defence is that "bulk" excludes interfaces; the layers are only a few pixels wide, so few pixels are interior, and the authors do not define "bulk".

**Literature.** None.

**Alternatives.** The speckle is consistent with counting noise in individual pixels; per-pixel Rietveld has its own noise.

**Standard practice.** Report the distribution, not an adjective (P-3, P-21).

**Strongest reading.** The median relative difference for LCO and graphite weight fractions is about 4 %, with roughly half of the pixels above 5 % and a fifth of the graphite pixels above 30 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 bottom row; Sec. 3.3 p. 9
- **Would settle it:** the distribution of the relative difference over the masked pixels for each phase
- **Summary:** medians of 3.6 % and 4.1 % hold, but about half the pixels exceed 5 % and a fifth of graphite pixels exceed 30 %

### D-07: Scale-factor maps "closely track" Rietveld

**Claim (verbatim).** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld" (Sec. 3.3, pp. 10–11)

**Internal evidence.** Fig. 9, digitised: the within-map correlation between HQNN and Rietveld pixel values is 0.98 (LCO) and 0.99 (Cu), but 0.80 (graphite) and 0.74 (Al). Median relative differences are 0.151 (LCO), 0.197 (graphite), 0.074 (Cu) and 0.674 (Al); the HQNN values are lower than Rietveld by 0.07, 0.14, 0.02 and 0.26 on the normalised scale (Rietveld means 0.45, 0.51, 0.39, 0.56). The Al panel of the HQNN row is visibly darker than the Rietveld row. The saturation of the Al predictions near 0.82 in Fig. 6 matches the kind of underestimate seen at high values. The normalisation is not defined, so a normalisation mismatch between the two rows cannot be excluded; the pattern is not a uniform offset (Cu agrees).

**Literature.** None.

**Alternatives.** (i) Normalisation differences; (ii) spotty, single-crystal-like reflections from the metal foils, which the training patterns do not contain (the title of the paper's own ref. [19] names "single-crystal artefacts" in XRD-CT data; I did not open it, so this is a hypothesis); (iii) network saturation at high scale values. The paper offers no test of any of them.

**Standard practice.** Define the normalisation and quote per-phase statistics (P-3, P-18).

**Strongest reading.** The spatial layout of the LCO and Cu scale factors is reproduced closely; for graphite and Al the maps agree in layout only loosely and the Al values are about half of the Rietveld values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Fig. 6; Sec. 3.3 pp. 10–11
- **Would settle it:** the definition of the normalised scale factor, and per-phase scatter plots of HQNN against Rietveld
- **Summary:** LCO and Cu scale factors track closely (r ≈ 0.98); graphite (r 0.80) and especially Al (r 0.74, HQNN about half of Rietveld) do not

### D-08: Scale-factor errors "mirror" weight fractions, with "slight edge deviations" at the metal foils

**Claim (verbatim).** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 9, bottom row: the Al panel is orange (0.6–0.8) along the whole foil, not just at its edges. Digitised median relative difference for the Al scale factor is 0.674, with 75 % of Al pixels above 0.3, against 0.286 for its weight fraction; for the graphite scale factor 0.197 with 38 % above 0.3 (weight fraction 0.041 and 0.20). So the scale-factor errors are larger than the weight-fraction errors, not a mirror, and not "slight" for Al or graphite. Cu (0.074) is a good result. The foils are only a few pixels wide, so "edge" covers almost every Al pixel; this makes the "slight" description untenable rather than excusing it.

**Literature.** None.

**Alternatives.** Partial-volume effects at the foils are a real cause (the authors' explanation); they do not make the deviation slight.

**Standard practice.** Describe the error distribution in numbers (P-3).

**Strongest reading.** Scale-factor agreement is good for Cu and fair for LCO, and poor for the Al foil and for the graphite layers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 bottom row (Al and graphite panels); Sec. 3.3 p. 11
- **Would settle it:** the distribution of the relative difference in the Al and graphite scale-factor maps
- **Summary:** Fig. 9's Al error map is orange along the whole foil (median 0.67); graphite has 38 % of pixels above 0.3, which is not "slight" or "good"

### D-09: "close quantitative alignment … across the entire cell cross-section" (weight fractions)

**Claim (verbatim).** "The corresponding relative error maps (Figure 8, bottom row) demonstrate close quantitative alignment between the HQNN predictions and conventional benchmark refinements across the entire cell cross-section." (Sec. 3.3, p. 9)

**Internal evidence.** Digitised from Fig. 8: LCO median 0.036; graphite 0.041 (20 % of pixels above 0.3); Cu 0.163 (30 % above 0.3); Al 0.286 (48 % above 0.3). The same figure shows the Al and Cu error maps lit with orange and yellow along the foils. "Close" is established for LCO and for the median of graphite; not for Al and Cu, and not "across the entire" cross-section.

**Literature.** None.

**Alternatives.** As D-07: low scattering volume and partial-volume effects at the foils; the paper says as much for "minor, localized" increases (p. 9–10), but the Al deviations are not minor.

**Standard practice.** As D-05.

**Strongest reading.** Weight fractions of LCO (and, at the median, graphite) agree closely with Rietveld; Al and Cu agree to about 16–29 % at the median.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8 bottom row; Sec. 3.3 p. 9
- **Would settle it:** the per-phase distributions of the relative difference
- **Summary:** LCO (median 3.6 %) agrees closely; Cu (16 %) and Al (29 %) do not, so "across the entire cell cross-section" is too strong

### D-10: Spiral jelly-roll layers resolved

**Check.** Fig. 8, middle row, shows the spiral with alternating LCO and graphite layers and the Al and Cu foils in the same places as the Rietveld row. A qualitative observation that Fig. 8 supports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 8 HQNN row reproduces the spiral layer layout of the Rietveld row

### D-11: "robust performance across all four phases … effectively captures multi-phase structural interference"

**Claim (verbatim).** "Nevertheless, the network maintains robust performance across all four phases simultaneously, confirming that the 18-dimensional quantum feature space effectively captures multi-phase structural interference." (Sec. 3.3, p. 10)

**Internal evidence.** Performance is not uniform across the four phases (D-09: medians 3.6 %, 4.1 %, 29 % and 16 % for weight fractions; D-07/D-08 for scale factors), so "robust ... across all four" is already too strong. The second half attributes the performance to the quantum feature space capturing "structural interference"; there is no analysis of what the features respond to, and no baseline.

**Literature.** C-009.

**Alternatives.** Any informative 18-number summary of a 64-bin pattern could support the same heads; phase peaks in these patterns are well separated in 2θ, so little interference is involved (visible in Fig. 4).

**Standard practice.** An ablation against equal-size classical features (P-27, P-8).

**Strongest reading.** The pipeline separates the four phases to the accuracy in D-09.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8–9; Fig. 4; C-009
- **Would settle it:** a classical 18-feature baseline and an analysis of feature sensitivity
- **Summary:** performance differs widely between the four phases, and no comparison attributes it to the quantum features capturing "interference"

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-09
- Registry changes made in this phase: none
