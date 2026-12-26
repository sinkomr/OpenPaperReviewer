# Phase 3: Group F: Bubbling

### F-01: Plateau then rapid growth

**Claim (verbatim).** "a stable plateau, wherein bubbles seemingly neither shrunk nor grew (A/A0 ∼ 1), followed by (2) rapid, explosive bubble growth after a critical bubbling temperature TB" (p.12, Fig. 12)

**Internal evidence.** Both curves in Fig. 12 show this shape, after an initial drop of about 5 %. Error bars come from three regions of one sample; number of ramps is not stated (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 12.

### F-02: Bubbling temperatures 90-95 and 110 °C

**Claim (verbatim).** "For C-PVB, TB ∼ 90 − 95°C whereas the final bubble size reached A/A0 ≈ 1.52. Meanwhile, for S-PVB, TB ∼ 110°C, and the final bubble size was a mere A/A0 ≈ 1.13." (p.12)

**Internal evidence.** In Fig. 12 the S-PVB ratio is at its minimum near 104-107 °C and starts rising near 110 °C, as quoted. The C-PVB ratio stays on its plateau (0.96-0.98) up to about 98 °C and rises clearly from about 100 °C, somewhat above the quoted 90-95 °C. The C-PVB end value reads about 1.57, not 1.52; 1.13 for S agrees. No criterion for TB is given, so the C-PVB onset depends on how it is read.

**Standard practice.** Define TB (P-4).

**Strongest reading.** S-PVB starts growing near 110 °C and C-PVB roughly 10 K lower, near 100 °C; end ratios about 1.57 and 1.13.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Would settle it:** Stated onset criterion applied to the plotted data.
- **Summary:** S-PVB values agree; C-PVB onset reads a few kelvin higher and its end ratio 1.57 rather than 1.52.

### F-03: Higher onset and smaller bubbles in S-PVB

**Claim (verbatim).** "bubbles grew at a higher TB and reached a smaller size in S-PVB compared to C-PVB." (p.12, Fig. 12)

**Internal evidence.** Clear in Fig. 12 at identical ramps. The "final" size is the value where the ramp stops near 123 °C with both curves still rising, so it is not a saturated size. One specimen per material as far as stated (P-7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for one identical ramp.

### F-04: Both in melt state before bubbling

**Claim (verbatim).** "the PVB polymers had already transitioned to the melt state prior to reaching the bubbling temperature TB" (p.12)

**Internal evidence.** Near 100 °C and ramp times of minutes to an hour, the master curves put both at or below the terminal crossover. The estimate depends on the shift factors and the chosen timescale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the master curves.

### F-05: Growth rate κ ∼ KD/ΓG

**Claim (verbatim).** "Assuming elastic cavitation under mass diffusion at atmospheric conditions, the bubble growth rate is κ ∼ KD/ΓG" (p.12)

**Internal evidence.** No derivation or units are given, and no data in the paper test it.

**Literature.** The abstract of [50] (C-003) gives a critical supersaturation of 5G/2 and growth that follows a diffusion-controlled relation; it states no rate proportional to 1/G. [51] (C-004, full text) derives an interfacial cavitation pressure, a threshold, not a growth rate. arXiv:2412.04617 (C-014) models RB41 bubbles with water and air, thermal expansion and a time-dependent modulus G(t,T).

**Alternatives.** Threshold control (bubble cannot expand until G falls below a value set by gas pressure) and air resorption give different dependences on D and G. In C-014, dry PVB bubbles shrink on heating, so air counteracts water.

**Standard practice.** Dimensional derivation with the assumptions of elasticity, though the text calls the polymers melts at TB (P-10).

**Strongest reading.** Growth should be faster where water diffuses faster and the material is softer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-014; paper: p.12
- **Would settle it:** A derivation of the law, or a test at different conditioning humidity.
- **Summary:** The scaling law is neither derived nor found in the cited sources as far as opened.

### F-06: Diffusion and softness principally responsible

**Claim (verbatim).** "we readily demonstrate that C-PVB’s faster diffusion of water and comparatively softer rheology are principally responsible for the differences in bubble dynamics with respect to S-PVB." (p.13)

**Internal evidence.** ψ ≈ 1.3/0.44 ≈ 3 follows from F-05 plus untested assumptions: equal solubility (supported near 10 % by Fig. 9), equal heat of solution and activation energy for S-PVB, and a modulus ratio constant in temperature. No measurement separates these from other causes.

**Alternatives.** Air resorption, interfacial adhesion, surface roughness and initial bubble geometry, or different water content at equal activity (about 10 % more in S).

**Standard practice.** A variation that changes one factor (P-3).

**Strongest reading.** Both measured differences act in the direction of the observed delay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.12-13
- **Would settle it:** Bubbling of both sheets dry and at matched water content.
- **Summary:** Direction is plausible; "demonstrate ... principally responsible" is not shown.

### F-07: Predicted shift of about 15 K

**Claim (verbatim).** "Accordingly, we have ∆TB ∼ ∆TβR × βR /βD ∼ 15 K, which agrees quite well with the experimental observation." (p.13)

**Internal evidence.** With ΔTβR = 5 K (Tr* = Tg+40 = 83 °C for S against Tg+50 = 78 °C for C), 5 × 1.3/0.44 = 14.8 K. Multiplying a temperature offset by a ratio of rates is not a physical relation: a rate ratio ψ converts into a temperature offset as ln ψ/(d ln κ/dT). The formula gives zero shift if ΔTβR = 0 whatever ψ is. With βR = Me ratio = 1.84 (C-02) it would give 21 K. A rough reviewer estimate, using d log G/dT ≈ −0.05 to −0.08 per K (order read from C-014) and Ed = 20-42 kJ/mol, gives 5-8 K for the rate part, about 10-13 K with the 5 K rheological offset (assumes additivity; may count the modulus twice).

**Alternatives.** Numerical coincidence of an ad hoc product.

**Standard practice.** Derivation from κ(T) with Ed (P-10).

**Strongest reading.** Rheology and diffusion differences are of a size that could give a shift of order 10 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp.8, 12-13
- **Would settle it:** Solve κS(T+ΔT) = κC(T) with measured Ed and G(T).
- **Summary:** The number matches but the formula is not a derivation.

### F-08: Bubbling curves superimpose after the shift

**Claim (verbatim).** "the top inset in fig. 12 demonstrates how the bubbling dynamics elegantly superimpose when C-PVB’s response is shifted by ∆TB ." (p.13, Fig. 12 top inset)

**Internal evidence.** The top inset does not plot shifted temperature: its abscissa is "G [Pa]", logarithmic from 1e7 to 1e1. Neither the caption ("horizontally translated by an amount ΔTB") nor the main text defines G at this point. p.9 says a relaxation modulus G(t) is given in the SI, which was not available and may define it; a modulus abscissa is still not the temperature translation the text describes. The values reach tens of pascals, far below the measured moduli (≥1e4 Pa), so they must be computed or extrapolated; C-014 (same group) plots a relaxation modulus G(t,T) along such a ramp. A reviewer check on the main panel does support a 15 K offset: C-PVB at 105, 108.5 °C (1.05, 1.15) matches S-PVB at 120, 123 °C (1.07, 1.13). The overlap can be tested only for A/A0 ≤ 1.13.

**Alternatives.** Curves that are flat and then rise will overlap after any onset-matching shift.

**Standard practice.** Show the shifted temperature plot and define G (P-4, P-6).

**Strongest reading.** A shift near 15 K aligns the early rise of the two curves, up to A/A0 ≈ 1.13.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12 and caption
- **Would settle it:** A/A0 against T − ΔTB, and the definition and computation of G.
- **Summary:** The inset shows something other than the described shift.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
