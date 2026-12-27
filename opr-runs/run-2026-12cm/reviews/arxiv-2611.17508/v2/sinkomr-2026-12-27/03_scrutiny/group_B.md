# Scrutiny, group B: Pair diffusivities

### B-01: Flat diffusivity across temperature

**Claim (verbatim).** "The single-sphere diffusivity inside the pair stays between 0.093 and 0.098 µm2 s−1 , whereas the Stokes–Einstein value for water rises from 0.126 to 0.361 µm2 s−1" (Abstract; Table 1, Fig. 4b)

**Internal evidence.** Table 1 gives 0.093–0.098 at all five temperatures. kT/(3πησ) at 23 °C with η = 0.933 mPa s and σ = 1.95 µm gives 0.238 µm²/s, matching the table.

**Literature.** No outside source is needed.

**Alternatives.** The flat value could come from a fluid temperature that did not follow the set point, which the Discussion allows; this changes the meaning of the temperatures, not the reported numbers.

**Standard practice.** The Methods do not say how a single-sphere value is obtained from the pair (P-6).

**Strongest reading.** The centroid-derived diffusivity is nearly the same in the five nominal baths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 4b
- **Summary:** The table gives these values and the Stokes–Einstein numbers recompute; the temperatures are bath set points and the quantity's definition is not given.

### B-02: Ordering of the two components

**Check.** All six rows give D⊥/D∥ ≈ 1.5–1.6 with errors of a few per cent. Batchelor supplies the two-sphere relative diffusivities [C-008, abstract].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; C-008
- **Summary:** Every row has D⊥ exceeding D∥ by many standard deviations, as expected for two-sphere hydrodynamics.

### B-03: Same D∥(h) in all baths

**Check.** Fig. 4a shows a common rise above 300 nm. Below it, values scatter between about 0.060 and 0.095 µm²/s with different orderings, and at 1 µm they spread over 0.11–0.15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** The profiles with error bars and a test against a common curve.
- **Summary:** All baths rise from about 300 nm to 1 µm, but below that the points scatter over 0.06–0.095 without a common trend.

### B-04: Ratios read as hydrodynamic hindrance

**Claim (verbatim).** "The measured D∥ and D⊥ are about 45 % and 70 % of that value, the hydrodynamic hindrance of the pair at gaps of a few hundred nanometres" (Results, p. 2)

**Internal evidence.** 0.086–0.089/0.194 = 0.44–0.46 and 0.127–0.140/0.194 = 0.65–0.72.

**Literature.** Crocker reports blinking-tweezers pair diffusion agreeing with low-Reynolds-number theory and Stokes–Einstein [C-007, abstract].

**Alternatives.** The ratios are averages over all gaps; projection, tracker smoothing and image overlap (Fig. S3) can also shape them.

**Standard practice.** A comparison with two-sphere theory without a fitted scale is not made (P-15); the fitted scales are 0.45–0.66 (Table S5).

**Strongest reading.** Both relative components are reduced relative to twice the single value, the parallel one more, as hydrodynamics predicts in sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-007
- **Would settle it:** Data against exact two-sphere mobilities with the pixel scale and temperature independently calibrated.
- **Summary:** The ratios recompute, but no unscaled two-sphere comparison shows that all of the reduction is pair hydrodynamics.

### B-05: Retracked pair diffusivities

**Check.** 0.098 against 0.093 and 0.082 against 0.089. The records contain different release sets (607 videos, 149 files), so this is agreement of averages.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 gives differences of 0.005 and 0.007 µm²/s between the two records.

### B-06: Pair as source of position dependence

**Check.** Fig. 4a rises from about 0.07 to 0.12–0.15 µm²/s, consistent in sign with [C-008]. Image overlap could distort small-gap values (Fig. S3) but is not needed to produce a rise that hydrodynamics requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-008
- **Summary:** D∥ roughly doubles from small to micrometre gaps, in the direction two-sphere hydrodynamics predicts.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
