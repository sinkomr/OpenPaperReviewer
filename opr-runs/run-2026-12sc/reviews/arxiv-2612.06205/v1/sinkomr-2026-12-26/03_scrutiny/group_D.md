# Group D: single-shot classification

Ideal heterodyne recomputed for this group. Model of Eq. (D6): outcome z = s·alpha + noise, noise complex Gaussian with E|noise|^2 = nth+1. Classes with equal priors: |alpha| < 0.1, and 0.1 to 3.6. By symmetry the optimal rule is a threshold on |z|. The accuracy was computed with noncentral chi-square distributions and optimized over the threshold, for class B uniform over the area (the points of Fig. 14a have equal density inside and outside half the radius, where a radius-uniform draw would be about three times denser inside) and, for comparison, uniform in radius. The paper's curve was read from the raster embedded in Fig. 4c (±0.3 points).

| nth | Fig. 4c curve (%) | exact, uniform area (%) | exact, uniform radius (%) |
|---|---|---|---|
| ≈0 | 90.4 | 86.3 | 77.5 |
| 2.6 | 62 | 70.6 | 64.7 |
| 5.7 | 53 | 63.4 | 59.5 |
| 10 | 50.7 | 59.1 | 56.3 |
| 19 | 50.1 | 55.4 | 53.7 |

![Paper's heterodyne curve and recomputed curves](../figures/fig4c_heterodyne.png)

*Points read from the heterodyne curve of Fig. 4c of Prabhu et al., arXiv:2612.06205v1, redrawn, with the two recomputed curves overlaid.*

Neither reading reproduces the plotted 90.4% near nth = 0, which is above both. If the authors' data or units are such that 90.4% is right there (noise scaled by 0.6), the baseline rises and the margins and factors below shrink further (factors about 3 to 3.5), so the figures used here are the more favourable to the paper.

### D-01: shallower circuits win at high nth

**Check.** Fig. 4c: N = 5 is best below nth of about 1, N = 3 from a few to about 100, N = 2 above that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in the data

### D-02: no improvement beyond N = 5

**Check.** No data above N = 5 are shown, and at nth near 0 accuracy still rises from N = 4 (about 76%) to N = 5 (about 80%).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** showing the deeper-circuit data.
- **Summary:** the data behind the statement are not shown

### D-03: heterodyne degrades rapidly to chance

**Claim (verbatim).** "For sufficiently large nth , the heterodyne performance rapidly degrades to random guessing" (p. 9)

**Internal evidence.** Accuracy does tend to 50% at large nth, but only as 1/(nth+1), because the two classes differ in mean |z|^2 by a fixed amount. The plotted curve falls much faster: 50.1% at nth = 19, where a threshold on |z| gives 54–55% (table above). Matching it needs a noise variance of about 5–8 at nth = 2.6 and above 100 at nth = 10. The s = 2, 4, 8 curves fall equally fast. So do the SU(1,1) lines of Fig. 10, made by the same kind of calculation: 56.5% at n = 0.2 (noise variance 5 in signal units), where the Bayes value is about 67%. Up to nth of about 3 the curve is close to what a variance growing as (nth+1)^2 would give; this is a lead, not established.

**Literature.** None needed; this follows from the paper's model.

**Alternatives.** A different dataset could change the level but not the 1/(nth+1) tail. A non-optimal classifier could give the curve, but the paper calls its postprocessor optimal (p. 9, App. F3).

**Standard practice.** A baseline presented as ideal should equal the Bayes accuracy (P-25).

**Strongest reading.** Ideal heterodyne approaches chance at large nth, gradually, staying several points above it at nth of 10–20.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (D6), Fig. 4c, Fig. 14a
- **Would settle it:** the code and formula that produced the heterodyne curves.
- **Summary:** chance is reached only gradually; the plotted baseline lies well below what a threshold achieves

### D-04: 20 percentage points at nth of about 10

**Check.** The best circuit gives about 73% there. The exact baseline is 59% (area-uniform, as Fig. 14a), so the margin is about 14 points (17 for radius-uniform); 20 or more follows only from the plotted curve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Eq. (D6), Fig. 4c
- **Would settle it:** recomputed baseline.
- **Summary:** margin is about 14 points with the recomputed baseline

### D-05: statistically above chance up to nth = 1000

**Check.** At nth of about 1000 the points are about 51.6% (N = 1) and 50.0–51% (others), with error bars of about ±1.5. The best is about one error bar above 50% and is picked from five depths. At about 340 the excess is resolved. No test, shot number or meaning of the error bars is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** a test with a stated shot number at nth = 1000, with the depth fixed in advance.
- **Summary:** points at 1000 are consistent with 50% within their error bars

### D-06: same accuracy as heterodyne on a signal 5 times stronger

**Claim (verbatim).** "At nth ≈ 70, our N = 3 protocol achieves the same classification accuracy as ideal heterodyne measurement would for s = 5; in other words, our protocol is able to classify a signal 5× weaker with the same accuracy." (p. 9)

**Internal evidence.** N = 3 reads 66.8 ± 1.5% at nth = 73.6. No s = 5 curve is plotted. The exact s giving 66.8% is 3.9 for class B uniform over the area and 5.1 for uniform in radius. With the plotted (faulty) s = 1 curve, rescaled, one gets about 5. Fig. 14a is uniform over the area. A lower occupation at this setting (about 54, A-02) would raise the baseline and lower s to about 3.3.

**Literature.** None needed.

**Alternatives.** A radius-uniform class B would rescue the number, but the points drawn in Fig. 14a are uniform over the area.

**Standard practice.** State the dataset distribution and compute the baseline exactly (P-25, P-2).

**Strongest reading.** A clear advantage, equivalent to roughly 3–5 times in signal amplitude, about 4 for the dataset as drawn.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, A-02
- **Basis:** paper: Figs. 4c, 14a, Eq. (D6)
- **Would settle it:** the stated sampling of class B and a recomputed baseline.
- **Summary:** advantage holds; the factor is about 4 for an area-uniform dataset

### D-07: 8 times weaker at nth of about 300

**Check.** At nth = 343 the best point is about 56.2% (N = 2). Exact ideal heterodyne reaches that at s of 4.5 for the area-uniform data of Fig. 14a (5.5 if radius-uniform), not 8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Eq. (D6), Fig. 4c
- **Would settle it:** recomputed baseline.
- **Summary:** the factor is about 4.5 for the dataset as drawn, 5.5 at most

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06
- Registry changes made in this phase: none
