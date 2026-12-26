# Phase 3: Group B, Experimental edge measurements

### B-01: Rightward preference when weakly confined

**Claim (verbatim).** "Interestingly, we find that in the less confined geometries E. coli preferentially swim to the right, from the perspective of the approaching bacterium (1b) after aligning with the edges" (Results, p.5, Fig. 2a)

**Internal evidence.** Counts recovered from Fig. 2: C = 0.4, P_R = 0.537, Wilson 95% interval 0.49-0.58, exact binomial p = 0.12; C = 0.8, P_R = 0.580, 0.55-0.61, p = 6e-8. These intervals assume independent events and so are lower bounds on the real uncertainty.

**Alternatives.** Sampling noise at C = 0.4 is not excluded. No per-wall or per-video breakdown rules out residual flow (P-3).

**Standard practice.** Replicates and intervals (P-2, P-8) are needed here because the effect is a few per cent.

**Strongest reading.** A modest rightward majority in the 106 µm channel; a same-sign, unresolved one at 206 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b
- **Would settle it:** Replicate experiments with per-experiment P_R at L = 206 and 106 µm.
- **Summary:** Clear at C = 0.8 (676 of 1166); at C = 0.4 (246 of 458) not distinguishable from one half.

### B-02: No clear preference at C = 1.6

**Check.** Recovered counts give P_R = 0.523, interval 0.50-0.55, p = 0.09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** 719 of 1374 (0.523) is compatible with one half.

### B-03: Reversal in the narrowest channel

**Claim (verbatim).** "However, in the most confined geometry, the preference of the edge-swimming direction reverses to the left, which is opposite to the intrinsic chiral swimming direction of E. coli near the flat surfaces" (Results, p.5, Fig. 2a)

**Internal evidence.** At L = 25 µm, P_R = 309/706 = 0.438 (interval 0.40-0.48 if events are independent; p = 0.001). A design effect of 2.9 from repeat events would remove 95% significance. Only one width shows a reversal. Removing events with |θin| > 60° (395 of 706) gives P_R = 177/311 = 0.57, rightward. With a 70° cut, P_R = 0.50.

**Alternatives.** Near-grazing events can be cells already moving along the wall that leave and re-enter the 5 µm zone, or angles measured after alignment has begun (0.2 s is about 5.6 µm of travel). Linking errors (A-04). Nothing shown excludes these. They may also be genuine arrivals: the cut is a sensitivity test, not proof of artefact. A simulation re-implemented for this review keeps its reversal under the same 60° cut (P_R = 0.37), so the cut does not remove a model-type reversal.

**Standard practice.** Replicates and a robustness test of the event definition (P-5, P-8).

**Strongest reading.** A pooled majority of qualifying events at 25 µm go left.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b; paper: p.3, 15 (event definition)
- **Would settle it:** Re-analyse with a stricter event definition (arrival from well outside the zone, θin measured before entry) across independent experiments.
- **Summary:** A pooled leftward majority (397 of 706) exists at one width, but without replicates and carried by near-grazing events whose selection is not validated.

### B-04: Bimodal incoming angles

**Check.** Fig. 2b and the recovered counts show two maxima at every width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Both peaks are visible at all four widths.

### B-05: Positive peak nearly disappears

**Check.** Maximum positive-side densities from Fig. 2b are 0.0105, 0.0094, 0.0076 and 0.0084 per degree for C = 0.4 to 3.6. At C = 3.6 the 60-70° and 70-80° bins hold 59 and 56 of 706 events. The positive peak moves outward; it does not nearly disappear. The negative maximum at C = 3.6 is near −65° to −75°. The total positive share does fall (B-06), and the feature at +30-40° seen at C = 0.4 (0.0105) drops to 0.0021 in that bin at C = 3.6; because the paragraph's conclusion rests on the falling share, correcting the sentence leaves it standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Correct the statement, or show which data it describes.
- **Summary:** At 25 µm a clear positive peak remains at 60-80°, about as high as at the other widths.

### B-06: Positive angles become rarer

**Check.** Recovered positive shares are 0.528, 0.549, 0.459, 0.390. The trend holds from C = 0.8 upward.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** State the shares with intervals.
- **Summary:** The positive share is 0.53, 0.55, 0.46, 0.39: falling from C = 0.8 on, not at the first step.

### B-07: Arrival angle sets direction

**Check.** Fig. 2c shows near-unit fractions at large |θin|. Where θin is measured inside the zone (B-03), angle and outcome are partly the same measurement, which would sharpen the agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Direction follows the sign of θin away from θin ≈ 0.

### B-08: Range of transition midpoints

**Check.** Caption values are −6.8, −14.2, −26.9, −21.8°. The range should read about −7° to −27°; "approximately" covers most of the 2° difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption
- **Would settle it:** Correct the range.
- **Summary:** The caption's own values reach −26.9°.

### B-09: Mapping independent of confinement

**Check.** θc runs from −6.8° to −26.9° and Δθ from 9.8° to 21.6°, not weak variation. Fits weighted by the recovered counts give θc = −8, −19, −21, −15°, with 95% profile intervals that do not overlap between C = 0.4 and 1.6. The use made of the claim survives: applying the C = 0.4 mapping to the C = 3.6 angles gives P_R = 0.41 (observed 0.44), so the reversal comes from the angle distribution.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption
- **Would settle it:** Fit with binomial weights, give intervals, and reword.
- **Summary:** θc varies fourfold and Δθ twofold; applying one width's mapping to another still gives the reversal, so conclusions survive.

### B-10: Width from rotational diffusion

**Check.** Time in the zone ε/v = 5/25 = 0.2 s, so the rms angle is sqrt(2 × 0.02 s⁻¹ × 0.2 s) = 0.089 rad = 5.1°. A Gaussian of 5.1° corresponds to a tanh width Δθ ≈ 5.1/0.907 = 5.7°. In quadrature this is (5.7/9.8)² = 34% of the width variance at C = 0.4 and 7% at C = 3.6. The text also names trajectory curvature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5 formula; Fig. 2 caption
- **Would settle it:** Quantify each contribution in simulation with a radius distribution.
- **Summary:** Rotational diffusion gives about 5° against observed widths of 10-22°; it is a minor share.

### B-11: Shift from residual curvature

**Check.** arctan(5/45) = 6.3°. It matches C = 0.4 only; the other widths are 2-4 times larger, and the estimate has no width dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6; Fig. 2 caption
- **Would settle it:** Measure curvature inside the zone per width.
- **Summary:** The estimate is 6°, fixed; observed shifts are 7-27° and vary with width.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05, B-09
- Registry changes made in this phase: none
