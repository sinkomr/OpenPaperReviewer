# Group A: Samples and the ZGV measurements

### A-01: Sample description

**Check.** Described in Sec. 2.2 (p. 4). Thickness is a nominal value; the analysis uses a micrometer value per specimen. A 70 % reduction to 1 mm implies about 3.3 mm starting thickness, plausible for a cold-rolled strip. Nothing to dispute.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain description of the material, internally consistent.

### A-02: Chemically identical FH and RX samples

**Check.** Rests on the supplier statement and Table 1. The listed elements sum to 99.928 wt %; 0.072 wt % (presumably C, N and others) is unlisted, and no separate analysis of FH and RX material is shown. Because both states come from one cold-rolled batch, identical chemistry is the expected case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Expected for one batch; no independent analysis shown and 0.07 wt % of the composition is unlisted.

### A-03: Silicon control reproduces the published ZGV curve

**Check.** Fig. 4b overlays a calculation for (100) silicon on the measured map and the curve follows the measured maxima (four-fold angular shape, f·h ≈ 4.04–4.07 MHz mm). Fig. 4a shows what a too-short line does (plateau-like curve), so the control also demonstrates the failure it is meant to exclude. The agreement is shown visually only, with no residual. The cited source [29] was opened in this run (C-006, arXiv version, full text): it shows the silicon wafer's angular ZGV curve and that the transverse-group-velocity contributions leave the measurement point after a time that "depends both on the length of the line source and the wave's group velocity", which is the mechanism behind Fig. 4a. The control tests angular selectivity and frequency scale on a known crystal; it does not test the steel-specific thickness or absolute-frequency uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4a,b shows the failure mode and the corrected measurement agreeing with a silicon calculation; the cited source (opened) describes the same silicon curve and the line-length and time-window dependence.

### A-04: No line-length or time-window dependence in steel

**Internal evidence.** The statement is made in words (p. 5). Fig. 4c,d show smooth, sinusoid-like peak tracks without the plateaus of Fig. 4a, which is indirect evidence that the line is long enough. No comparison of peak positions across time windows is shown for steel.

**Literature.** The artefact is described in the cited work [29] (C-006, opened at full text in Phase 7: the TGV contributions "disappear completely after about 40 µs, while the expected eight ZGV resonances ... perdure", and their escape time depends on the line length).

**Alternatives.** A weak residual window dependence, below the visible level, cannot be excluded from the figure.

**Standard practice.** Showing the stability (a second time window overlaid, P-24) is routine and cheap; P-11.

**Strongest reading.** The steel curves show no sign of the line-length artefact seen in Fig. 4a; independence of the time window is stated, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; Sec. 2.3 p. 5
- **Would settle it:** Overlay peak tracks from two time windows for one FH and one RX sample.
- **Summary:** Smooth tracks in Fig. 4c,d are indirect evidence; the time-window independence itself is asserted without a figure.

### A-05: RX repeatability

**Check.** Fig. 5b (read at 400 dpi): the three as-received RX curves coincide to about ±0.002 MHz mm (≈ 0.1 %) over 0–180°. Three independent samples; the same set gives the Fig. 9 error bars. The word "excellent" fits a scatter of 0.1 % against an angular modulation of 0.5 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three RX curves agree to ≈ 0.1 % (Fig. 5b).

### A-06: FH sample-to-sample scatter, "a few permille"

**Check.** Fig. 5a (re-read at native image resolution in Phase 7, 40 angles): samples 1, 3, 4 agree to 0.07 % on average (at most 0.11 %); sample 2 lies below their mean by 0.18–0.29 % (mean 0.22 %, 0.005–0.008 MHz mm), the largest gap near α ≈ 135°. "A few permille" is correct. The thickness-error explanation is hedged ("may explain") and untested; a deviation of 0.2–0.3 % in f·h would need a thickness error of 2–3 µm, within a stated specimen-to-specimen thickness variation of "a few micrometers". The scatter of sample 2 (0.2–0.3 %) is about the size of the RX offset the paper interprets (0.3 %) and a third of the 0.8 % recovery shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Three of four FH samples agree to ≈ 0.1 %; sample 2 lies 0.2–0.3 % below (read), which the paper calls a few permille and attributes, tentatively, to thickness.

### A-07: Annealing shifts FH curves up with unchanged angular shape

**Check.** Fig. 5a (read): after any treatment, f·h ≈ 2.783–2.788 at 0° and 2.790–2.794 at 90°, against 2.762–2.768 and 2.770–2.775 as received; shift +0.020 to +0.025 MHz mm, i.e. +0.7 to +0.9 % (±0.1 %). The shape (0.012 MHz mm modulation) is unchanged within the scatter. The same sign and size appear for two samples (3 and 4), and c_L shifts the same way (Fig. 11, ≈ 5953 to ≈ 6018 m/s, +1.1 %). Only two FH discs were annealed, so the replication is n = 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two annealed FH samples show a reproducible +0.7–0.9 % shift in f·h with unchanged shape; c_L moves the same way.

### A-08: All treatments give nearly identical curves

**Check.** Fig. 5a: the curves for 400 °C 10 min, 400 °C then +450 °C 10 min, and then +500 °C 10 s (sample 3) coincide to ≈ 0.002 MHz mm, and sample 4 (400 °C 10 min) matches. The observation is accurate. It also means the effect saturates after the first 400 °C step; progressive removal of dislocations with temperature and time would normally show a continuing trend (the paper does not discuss this; see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5a shows the three anneals give identical curves to ≈ 0.07 %; the saturation is not discussed in the paper.

### A-09: RX control shows no significant change

**Check.** Fig. 5b (400 dpi crop): the annealed RX curve lies below the as-received curve of the same disc by ≈ 0.1–0.15 % at α ≈ 80–115° and by up to ≈ 0.25 % (0.007 MHz mm) at α ≈ 130–150° (0.18 % against the mean of the other two RX curves), and coincides at 0–45° (Phase 7 re-read at native image resolution; the first read gave up to 0.15 %); the change has the opposite sign to the FH shift (+0.8 %) and is a factor 3–8 smaller. "No significant change" is a fair reading against the 0.8 % FH shift, but at n = 1 and a repeatability of 0.1 % the 0.25 % dip at some angles is not nothing. The control is useful: it excludes annealing artefacts (oxide layer, thickness change, putty, setup drift) as the cause of the FH shift, since the RX disc went through the same treatment. It does not distinguish dislocation removal from other FH-specific processes (D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One RX disc annealed shows a 0.1–0.25 % change of opposite sign, against +0.8 % for FH; excludes generic annealing artefacts.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05, A-07, A-09
- Registry changes made in this phase: none
