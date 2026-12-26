# Group C: Crack-tip profiles

Points and fit lines were read from the PDF's vector paths, with axes calibrated on the plotted ticks. delta is the x value where a least-squares line in (x, y^2) crosses zero.

| Panel (c, T) | Marked | Drawn line crosses at | Refit 0-3 mm | Refit 0-6 mm | Refit all points | Refit points beyond 4 mm |
|---|---|---|---|---|---|---|
| 9b (0 %, 15 min) | 0.05 | 0.71 | 0.12 | 0.14 | 0.09 | 1.3 |
| 9c (40 %, 15 min) | 1.10 | 1.11 | 0.07 | 0.42 | 0.79 | 1.2 |
| 13a (40 %, 150 min) | 0.77 | 0.99 | 0.20 | 0.54 | 0.98 | 2.1 |
| 13b (40 %, 950 min) | 0.21 | 0.68 | 0.07 | 0.21 | 0.71 | 2.3 |

(all in mm; every plotted marker used, including the one at the origin. Without the origin marker the 9c values are 0.58 over 0-6 mm and 0.91 over all points. The 0-3 mm fits of 9c and 13a rest on six points each.)

### C-01: fit lines and marked intercepts

**Claim (verbatim).** "The data of Figs. 9(b) and (c) were in good agreement with y2 ∝ x − δ , where δ > 0 denotes the x-coordinate of the extrapolated intersection with y2 = 0." (Sec. 3.1)

**Internal evidence.** In Fig. 9c the drawn line crosses zero at the marked 1.10 mm. In Figs. 9b, 13a and 13b it does not: it crosses at 0.71, 0.99 and 0.68 mm against marked values of 0.05, 0.77 and 0.21 mm. A fit to the first 10 mm of 9b gives 0.05 mm and a fit to the first 6 mm of 13b gives 0.21 mm, so the marked values can be recovered from the points and the drawn lines seem to come from different fits. The data of 9b and 9c are roughly straight in (x, y^2) over long stretches, which is what the sentence says, but not over one window that the paper states: the fitted delta changes by about a factor of ten with the range in 13b.

**Literature.** None needed.

**Alternatives.** Fit range, weighting of the dense macro points against the sparse video points, or a drawing error; the paper states no range or method (P-5).

**Standard practice.** State the fit range and weighting and show the line that gave the number (P-5, P-6, P-8).

**Strongest reading.** The profiles are roughly straight in (x, y^2) over part of their length, and Fig. 9c's line and marker agree; the intercept is defined only once a fit window is chosen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 9b, 13a, 13b
- **Would settle it:** the fit window, weighting and raw (x, y) data for every delta.
- **Summary:** The points roughly follow the shifted form, but three of four drawn lines miss the marked delta, which depends strongly on fit range.

### C-02: deviation grows with c and with shorter T

**Claim (verbatim).** "Analysis of the crack-tip profiles reveals that deviations from the scaling predicted by classical linear elastic fracture mechanics increase as the glycerol concentration increases or the setting time decreases." (Abstract)

**Internal evidence.** Fig. 9d: delta 0.08, 0.8, 1.2, 1.3, 1.3 mm at c = 0, 10, 20, 30, 40 %: a rise to 20 %, then flat within the error bars. Fig. 13c: 1.3, 0.77, 0.19, 0.19 mm at T = 15, 150, 450, 950 min (c = 40 % only). The error bars are not defined; three runs are stated for Fig. 13c.

**Literature.** None.

**Alternatives.** delta has units of length, so it grows with the scale of the spike: at c = 40 %, T = 15 min the half-width is about 9 mm against about 1.4 mm at T = 950 min. A dimensionless measure of shape tells a different story: the slope of log y^2 against log x (1 for a parabola) over 4 mm to the end is about 1.2 for 9c, 1.5 for 13a and 1.5 for 13b, so by that measure the young film is not further from a parabola than the old ones. The averaged delta also depends on the unstated fit window: fitted over 0-3 mm, the plotted profiles give 0.12 mm (c = 0), and 0.07, 0.20 and 0.07 mm (c = 40 %, T = 15, 150, 950 min), with no rise with c and no steady trend with T (single profiles, few points in two of them).

**Standard practice.** A stated window, a scale-free measure, and uncertainty including window choice (P-2, P-6).

**Strongest reading.** Under the authors' (unstated) fitting procedure, the mean intercept delta rises from c = 0 to about 20 % and is larger for younger films at 40 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 9c, 9d, 13a-c
- **Would settle it:** refits of all runs with one stated window scaled to spike length, reporting delta divided by width and a local exponent.
- **Summary:** delta shows the trend only in part; it saturates above 20 % and is not a scale-free or window-independent measure of deviation.

### C-03: parabolic profile at low c

**Claim (verbatim).** "Quantitative analysis of the crack-tip geometries revealed that, at low c … the crack profiles follow the classical linear-elastic scaling y ∝ √x." (Sec. 5)

**Internal evidence.** Fig. 9b: a free power law over x > 0.3 mm gives y^2 ∝ x^1.09; fits from the origin give delta 0.05-0.2 mm. Points lie increasingly above the line beyond about 11 mm.

**Literature.** The parabola is the textbook linear-elastic opening shape near a tip; no source was needed beyond the paper's Ref. 21 (not accessible).

**Alternatives.** Other mechanisms can give a near-parabolic outline over a limited range (see C-05).

**Standard practice.** One profile is shown (P-9).

**Strongest reading.** The c = 0 profile is close to parabolic over about the first 10 mm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-parabolic over about 10 mm in the one profile shown.

### C-04: parabolic profile at long T

**Claim (verbatim).** "at low c or long T , the crack profiles follow the classical linear-elastic scaling y ∝ √x." (Sec. 5)

**Internal evidence.** The only long-T profile plotted (Fig. 13b, c = 40 %, 950 min) is close to a parabola near the tip: intercept 0.07 mm over 0-3 mm and 0.21 mm (the marked value) over 0-6 mm, which holds 28 of the 32 points. Further out it opens faster (slope dy^2/dx 0.13 mm over 0-6 mm, about 0.30 mm over 6-10 mm). Fig. 13c gives delta = 0.19 mm at 450 and 950 min.

**Literature.** The parabola is the near-tip linear-elastic form, so departures far from the tip do not count against it.

**Alternatives.** Curvature further out from the finite spike length or from later viscous widening; neither is tested.

**Standard practice.** As for C-02.

**Strongest reading.** Near the tip (the first 6 mm or so) the long-T profile is close to a parabola; Sec. 4 words this as "approximately follows".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Near-parabolic over the first 6 mm of the one long-T profile shown, at c = 40 % only; it opens faster further out.

### C-05: elastic fracture dominates

**Claim (verbatim).** "This agreement suggests that elastic fracture plays a dominant role under these conditions." (Sec. 4)

**Internal evidence.** Only the outline shape. The fits run over 10-15 mm of final, saturated shapes; at c = 0 the spikes are about 60 mm long, at c = 40 % about 23 mm (Fig. 11).

**Literature.** The linear-elastic sqrt(x) opening is an asymptotic near-tip result for small strains under load; the paper does not argue that these wide, saturated openings meet those conditions.

**Alternatives.** Parabolic outlines also arise for smooth convex fronts in general, including viscous ones; a rounded tip of any origin is parabolic to leading order. No modulus, stress, crack speed law or unloading was measured (P-4, P-12).

**Standard practice.** An independent mechanical measurement or a load-dependence test.

**Strongest reading.** The outline at low c is compatible with an elastic crack.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, Figs. 9b, 13b
- **Would settle it:** interfacial rheology showing a solid film, plus a test that opening scales with load as elasticity predicts.
- **Summary:** A roughly parabolic outline does not by itself identify elastic fracture.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: C-03 and C-04 are the two halves of one concluding sentence.
