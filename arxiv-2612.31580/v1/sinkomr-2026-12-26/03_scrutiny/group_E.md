# Group E: Endurance

### E-01: no measurable decay

**Claim (verbatim).** "Across 4.8 × 10^9 optical pulses, the recovered vortex contrast shows no measurable decay" (Abstract)

**Internal evidence.** Fig. 5e and SI Note 5: all three statistics have slopes consistent with zero. Pulse count checks: 399.3 min × 60 × 2 × 10^5 = 4.79 × 10^9. The intervals are −6.5 to +4.0% (clipped Atot), −10.6 to +6.5% (floor-debiased) and −10.2 to +4.5% (Mtot). The first point is already after about 10^8 pulses and no unpumped value is given. Mtot here is about 0.50%, against 2.0–2.6% in Fig. 4; the estimators differ and the difference is not explained.

**Literature.** None needed.

**Alternatives.** Tilt exchanges weight between variants (handled by combining them); counting noise.

**Standard practice.** Before and after unpumped images (P-3); more than one region (P-9).

**Strongest reading.** In one field, no trend larger than about 10% between the first and last intervals. "Recovered" presumes the suppression discussed in E-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; SI Note 5
- **Summary:** No trend is detected, within about 10%, in the one field studied.

### E-02: drift bounded within a few percent

**Claim (verbatim).** "Bounding net contrast drift within a few percent across nearly five billion optical shots" (p. 12)

**Internal evidence.** The narrow interval [−6.5%, +4.0%] is for the clipped amplitude Atot, a sum of max(P/Sn − 1, 0) that keeps a noise floor which cannot decay (the single-frame off-axis floor Cbg = 796 is subtracted only in the second statistic). A constant floor dilutes a fractional slope. The debiased statistics give [−10.6, +6.5] and [−10.2, +4.5] (SI Note 5). Calculation: slope ± s.e. of −0.43 ± 0.89% per 10^9 pulses × 4.79 = −2.1 ± 4.3% net.

**Defence.** The quoted interval is the one for the statistic plotted in Fig. 5e, and all three slopes are consistent with zero (p = 0.34–0.64; SI Note 5). The data do not show a drift larger than a few percent; they only bound it less tightly, at about 10%. The wording needs that correction, and "no measurable decay" (E-01) and the headline conclusions stand.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote the noise-corrected statistic (P-2).

**Strongest reading.** Loss larger than about 10% is excluded at 95%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 5; p. 16
- **Would settle it:** quoting the debiased interval in the text and Fig. 5e.
- **Summary:** No drift is detected, but the noise-corrected intervals bound it only to about 10%.

### E-03: the series as suppression and recovery cycling

**Claim (verbatim).** "Our endurance series benchmarks cyclic ultrafast suppression and recovery of the vortex state under moderate above-bandgap driving." (p. 12)

**Internal evidence.** The series is at 0.20 mJ/cm² and only at t = −2.5 ps. No positive-delay image at this fluence is shown. Suppression is measured only at 0.75 mJ/cm² at +20 ps (Fig. 3). The Methods list the fluence as giving 0.38–3.8 × 10^19 cm^-3, about a quarter of that at 0.75.

**Literature.** None supplied for quenching at this fluence.

**Alternatives.** At 0.20 mJ/cm² the order may be only weakly modulated, so the series would test stability under illumination and mild excitation, not repeated melting.

**Standard practice.** Show the effect whose repetition is being counted (P-3).

**Strongest reading.** The pattern persists through 4.8 × 10^9 pulses of 0.20 mJ/cm² pumping.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; SI Note 5
- **Would settle it:** a +20 ps image at 0.20 mJ/cm² of the same field.
- **Summary:** No suppression is shown at the fluence of the endurance run.

### E-04: gigashot stability of polar-vortex order in freestanding membranes

**Claim (verbatim).** "establishing gigashot stability of polar-vortex order in freestanding oxide membranes" (Abstract)

**Internal evidence.** One run, one field, one three-bilayer membrane on 20 nm Si3N4, one fluence. No unpumped image before or after. The Methods (p. 13) say that "freestanding" means Si3N4-supported, so the support is stated; the single field and missing reference are what narrow the claim. The contrast is visible only in a bend-contour band (29% of the interior).

**Literature.** None needed.

**Alternatives.** Damage during the first 10^8 pulses, or during any earlier pumping of the same membrane, would not appear as a trend.

**Standard practice.** Replicate regions; pristine reference (P-3, P-9).

**Strongest reading.** Vortex fringe contrast in one field of one Si3N4-supported membrane showed no trend over 4.8 × 10^9 pulses at 0.20 mJ/cm².

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Methods p. 13
- **Would settle it:** unpumped images before and after on the same field, repeated on a second membrane.
- **Summary:** Shown for one field of one supported membrane at one fluence, without a pristine reference.

### E-05: wall inside the shot-noise band throughout

**Claim (verbatim).** "remaining confined within the shaded 90% stationary shot-noise band throughout" (p. 11–12)

**Internal evidence.** In Fig. 5d the dotted #15–20 contour runs at x ≈ 437 nm for y ≈ 230–290 nm, to the right of the shaded band over much of that stretch (band edge ≈ 390–440 nm, read at 600 dpi, ±10 nm). SI Note 5 gives its median offsets from the earlier blocks as 35.5 and 34.5 nm, against a noise-only pairwise median of 16.2 nm and a stated ~33 nm resolution.

![Fig. 5d wall contours](../figures/fig5d.png)

*Follow the dotted black contour between y = 230 and 300 nm and compare it with the violet band. From Fig. 5d of Chen et al., arXiv:2612.31580v1; cropped and downscaled.*

**Defence.** A 90% band allows part of a contour to fall outside, and the paper attributes the late curvature to counting statistics and bend-contour relaxation (p. 12). But the sentence says "throughout", the excursion covers a long stretch of the wall (re-checked at 900 dpi), and its median offset is about twice the noise median.

**Literature.** None needed.

**Alternatives.** Bend-contour relaxation (the paper's explanation), tilt, or real wall motion.

**Standard practice.** Text matches the figure (P-8).

**Strongest reading.** The wall agrees within 4.3 nm up to about 200 min and departs in the last block by about 35 nm, cause unresolved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d; SI Note 5
- **Would settle it:** the band and contour plotted with coordinates, and a test of the late-block shift against tilt.
- **Summary:** The late-run contour leaves the plotted band and is offset twice the noise median.

### E-06: 0.12 nm net drift

**Claim (verbatim).** "across an ~886-nm field of view with 0.12-nm net drift" (p. 10)

**Internal evidence.** All 319 alignment shifts came out below 0.4 of a 4-binned pixel, giving integer shifts of exactly zero. Elsewhere on this instrument the paper reports 21.9 nm between two delays (p. 15) and integer shifts up to (+40, −297) pixels, about 65 nm, between fluence stacks (p. 16). The recovery test quoted (≤0.03 nm) uses synthetic shifts.

**Literature.** None needed.

**Alternatives (speculation).** Cross-correlation of weak, gain-normalized frames can lock onto detector fixed pattern, which does not move, and return zero shift whatever the specimen does. The specimen may also have been this stable. The data shown do not decide.

**Standard practice.** Drift from a specimen fiducial (P-5).

**Strongest reading.** The bend contours in Fig. 5a–c show no large shift between blocks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Methods p. 16; SI Note 5
- **Would settle it:** position of a specimen feature tracked through the 20 group averages.
- **Summary:** Sub-ångström drift is inferred from correlation that fixed detector pattern could dominate.

### E-07: variants unchanged in the three blocks

**Check.** Fig. 5a–c, f: both variants present, periods near 9.7 nm and angle 87.2 ± 0.4° constant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a–c, f
- **Summary:** Both variants keep their periods and angle through the run.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
