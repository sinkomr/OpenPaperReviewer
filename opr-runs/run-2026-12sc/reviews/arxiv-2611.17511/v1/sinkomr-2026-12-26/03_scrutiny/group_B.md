# Scrutiny: group B, Area dependence of the measured quantities

### B-01: tau_e rises in HAR sets

**Claim (verbatim).** "it increases with area in every HAR set" (Fig. 3 caption)

**Internal evidence.** HAR A rises from 1.25e-3 to 8e-3, B from 1.2e-3 to 9e-3, C from 6.8e-3 to 2.5e-2. All three rise overall, with replicate junctions mostly agreeing to within about 30 %. Above about 0.4 um2 A and B are flat and C's largest point is lower.

**Literature.** Not needed.

**Alternatives.** A noise floor in I2 at small area: HAR I2 is about 1e-11 A at 0.05 um2 (Fig. S4a), below the fluctuation of the trace in Fig. 2b. A positive offset would raise small-area tau_e, so it would not create the rise.

**Standard practice.** The bias window and noise floor should be stated (P-3).

**Strongest reading.** tau_e rises with area up to about 0.4 um2 in each HAR set; this is what the statement says in substance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All three HAR sets rise with area over most of the range.

### B-02: Order-of-magnitude rise in all HAR sets

**Claim (verbatim).** "increasing by an order of magnitude across the area range studied in all HAR datasets" (p5)

**Check.** Read from Fig. 3b: HAR A rises 6.4 times, B 7.5 times, C 3.7 times (each +/-15 %). 'An order of magnitude in all' is not what the figure shows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Quote the factor for each set.
- **Summary:** HAR C rises less than fourfold.

### B-03: Square junctions non-monotonic

**Claim (verbatim).** "the square junctions are non-monotonic with peak near" (Fig. 3 caption)

**Internal evidence.** All four Square Set A exposures rise then fall by factors of 5 to 15 (Fig. 3e); Square Set B shows the same with a peak near 0.4 um2 (Fig. S2a). The decrease for large junctions follows about A^-1 to A^-1.3. The 15 Torr·min series has no 0.153 um2 point, so its peak position is loose.

**Literature.** Not needed.

**Alternatives.** Noise at the smallest area affects only the rising side of the 240 Torr·min series.

**Standard practice.** Replicates and two batches are shown.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in four exposures and a second batch.

### B-04: HAR C collinear

**Claim (verbatim).** "data from HAR C are co-linear, even though the set spans junctions" (p5)

**Check.** HAR C has a step from 1.05e-2 to 2.2e-2 between neighbouring areas near 0.11 um2 and falls at 0.45 um2. The points follow a rising trend, not one line. Which l, w each point has is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** List HAR C dimensions beside each point.
- **Summary:** There is a factor-two jump in the series.

### B-05: Inversion set by both dimensions

**Claim (verbatim).** "The trend inverts once both the width and length of the junction exceed a critical length scale" (Abstract)

**Internal evidence.** Inversion is seen only in square junctions, where area and both sides change together. The HAR A and B sets have a short side of 0.2 or 0.3 um, below lth = 0.34 um, and are different batches with a different oxidation exposure and at most 0.62 um2. They also stop rising above about 0.4 um2 (Fig. 3b), which the single-region model does not predict.

**Literature.** No source is cited.

**Alternatives.** An area (or grain-count) threshold that differs between batches: Square Set B inverts near 0.4 to 0.5 um2, about where HAR A and B flatten. HAR C varies both sides, but its dimensions per point are not given.

**Standard practice.** A one-batch set crossing w and l independently about lth would separate side length from area (P-5).

**Authors' best reply.** HAR junctions with a 0.2 or 0.3 um side keep rising to about 0.4 um2, well past the area (0.15 um2) at which Square A turns over. That favours side length over area, but across batches whose thresholds differ by a factor of three in area (Square A against B), so it does not decide.

**Strongest reading.** In the two square batches tau_e peaks at an area of 0.15 or about 0.45 um2 and falls for larger squares. That both dimensions, not area, set this is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,e, Fig. S2, Table S1
- **Would settle it:** Same-wafer junctions with fixed area and varied aspect ratio, and with one side below and one above lth.
- **Summary:** Only squares invert, and geometry is confounded with batch and area range.

### B-06: lth depends on process

**Claim (verbatim).** "Square Set A inverts at" (p5-7)

**Internal evidence.** Fig. 3e peaks at 0.15 um2 and Fig. S2a near 0.4 to 0.5 um2. With six areas per series the positions are good to a factor of about 1.5, less than the difference between batches. The 340 nm value is a model fit.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two batches peak at visibly different areas.

### B-07: lth independent of exposure

**Claim (verbatim).** "is also independent of the oxidation exposure" (p7)

**Internal evidence.** The fit has a single lth for all exposures (p33), so independence is imposed there. The raw peaks in Fig. 3e agree within the coarse area steps.

**Strongest reading.** No exposure dependence is resolved within a factor of about two in area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p10, p33
- **Would settle it:** Fit lth per exposure and quote intervals.
- **Summary:** Imposed by the fit; the data only bound it loosely.

### B-08: I2 saturates

**Claim (verbatim).** "to a constant value as Ajj increases (Fig. S4)" (p7)

**Internal evidence.** The paper says I2 saturates to a constant above Ath. In Fig. S4a (400 dpi) I2 falls from 0.348 to 1.712 um2 in all four exposures: 4.3e-9 to 3.7e-9 A, 2.1e-9 to 1.33e-9, 6.3e-10 to 3.4e-10, 2.1e-10 to 1.2e-10 (+/-10 %). The falls are 14 to 46 %. Elsewhere the paper says 'constant or slowly varying' (p7).

**Literature.** Not needed.

**Alternatives.** Parallel channels only add: the two-region model, with a fixed Region I plus growing Region II, gives I2 that cannot decrease. My re-implementation gives I2 rising by under 3 % over this range. So a fall needs something outside the model: a voltage-window or environment effect, supercurrent-related structure, or different oxide in large junctions.

**Standard practice.** The departure should be stated and explained.

**Strongest reading.** I2 stops rising above about 0.35 um2 and then falls.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4a
- **Would settle it:** Raw I-V of the large junctions at a fixed bias, and a model term that can lower I2.
- **Summary:** I2 decreases with area above the threshold, which the model cannot produce.

### B-09: Sidewall overlap irrelevant

**Claim (verbatim).** "does not affect" (p7)

**Internal evidence.** HAR A, B and C all contain sidewalls, with l of 0.2 to 0.3 um for A and B and various for C; a similar trend among them does not isolate the edge contribution. HAR C lies 2 to 5 times above A and B at the same area with nearly the same exposure.

**Alternatives.** An edge term scaling with l would rise with area in C and be fixed in A and B at fixed l; no decomposition into face and edge area is shown.

**Strongest reading.** All three HAR batches rise with area.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p7, Fig. 3b
- **Would settle it:** Fit I2 against face area and edge length separately.
- **Summary:** No comparison varies the edge fraction alone.

### B-10: Ne below threshold

**Claim (verbatim).** "is flat or increases sub-linearly for" (p7)

**Internal evidence.** Square Set A stays near 40 to 80 below 0.15 um2; HAR A/B rise as about A^0.5; HAR C as about A^0.3. Exposures overlap within a batch (Fig. 3f).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3c,f.

### B-11: Effectively constant Ne

**Claim (verbatim).** "have increasing" (p7)

**Internal evidence.** The sentence says small squares and all HAR devices have effectively constant Ne. HAR A and B rise from about 230 to 800 (Fig. 3c), a factor of 3.5; the caption itself calls this strongly sublinear.

**Strongest reading.** Ne grows more slowly than area, and is roughly constant only below about 0.15 um2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Replace with 'sublinear'.
- **Summary:** HAR Ne rises by a factor of 3.5.

### B-12: Ne power law

**Claim (verbatim).** "Fitting log(Ne ) versus log(Ajj ) for square" (p7)

**Internal evidence.** 3.3e3 A^2.07 gives 370, 3300 and 1.0e4 at 0.348, 1.0 and 1.71 um2, matching most points. The 15 Torr·min points at 1.0 and 1.71 um2 (about 9e3 and 3e3) are far off, and the paper does not say whether they enter or how the 3 % amplitude uncertainty was obtained.

**Strongest reading.** Ne of most large squares rises about as A^2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** State the points fitted.
- **Summary:** Data selection and uncertainty of the fit are not stated.

### B-13: Small-junction collapse

**Claim (verbatim).** "collapse to a common exposureinvariant line" (p7; Fig. 3c,f insets)

**Internal evidence.** The HAR inset is tight. In the square inset points sit about 25 % below and 35 % above the 47-channel line (for example 1.9e-2 at 90 uS against 2.5e-2 on the line), so 47 +/- 4 understates the spread.

**Alternatives.** A line through the origin restates constant Ne.

**Strongest reading.** tau_e grows roughly in proportion to Gn for Gn < 100 uS, tightly for HAR A/B and with about 30 % scatter for squares.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f inset
- **Would settle it:** Give the residual scatter and fit intercept.
- **Summary:** The square-junction collapse is loose.

### B-14: Invisible to Gn

**Claim (verbatim).** "The effect is largely invisible to the normal-state conductance used to target the inductance" (Abstract)

**Internal evidence.** Gn stays proportional to area (Fig. 3a,d) while tau_e changes by an order of magnitude.

**Literature.** Consistent with the small share of channels that set <tau2>.

**Alternatives.** None needed.

**Standard practice.** Met.

**Strongest reading.** As written. (The paper's own model has Gn/A rising by up to a third over the range, which 'largely' covers.)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear Gn alongside strongly varying tau_e.

## Group B summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: none
