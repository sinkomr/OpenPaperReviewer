# Scrutiny, group B: Tensile stress

### B-01: Room-temperature stress 0.56 GPa

**Claim (verbatim).** "we obtain a tensile stress of σ = (0.56 ± 0.03) GPa at room temperature." (p. 3, Fig. 2b; conclusion)

**Internal evidence.** Eq. (2) in the high-stress limit gives f1 = (1/2l)·√(σ/ρ), a line through the origin. The archived fit of Fig. 2b is a line with a free intercept of −0.423 MHz (slope 135.75 m/s, hence 0.560 GPa); neither the text nor the caption says so. Recomputed from the archived points: through the origin σ = 0.457 GPa (residuals up to 0.32 MHz, so one σ does not fit). Length by length, σ = 4ρ(f1·l)² = 0.506, 0.440, 0.407, 0.386, 0.356, 0.341 GPa for 20 to 90 µm, or 0.498 to 0.309 GPa in Fig. S2b (the 70 and 90 µm values there come from Fig. S2a frequencies, which differ from the Fig. 2b ones by 0.7 % and 5 %). The stated full-model value of 0.55 is reproduced only with a free offset of −0.40 MHz; without it the full model gives 0.452 GPa.

**Literature.** Ref. 59 [C-004] finds stress that rises for shorter strings and extracts it per length. With σ depending on l, the slope of f1 against 1/l is not the mean of σ(l).

**Alternatives.** Could the lengths be wrong? A uniform extra length Δ would raise the 20 µm value to 0.56 GPa with Δ ≈ 1.2 µm, but would need Δ ≈ 31 µm at 90 µm (from 0.309 GPa; about 25 µm from the Fig. 2b value of 0.341). So no single Δ makes 0.56 GPa the value of the set. Bending stiffness is negligible (B-03).

**Standard practice.** A fit that follows the model, or a σ(l) analysis (P-15). Headline flag: the abstract quotes only the 13 K value (B-04), so this room-temperature number, repeated in the conclusion as the start of the rise, is not itself marked headline; the headline consequence is judged in B-04.

**Defence.** The paper says on p. 3 that the fit ignores length dependence and gives an average; a slope steeper than every length is not one (B-02), and the conclusion repeats 0.56 GPa without the caveat.

**Strongest reading.** At 293 K the strings carry length-dependent stress of about 0.3 to 0.5 GPa (nominal lengths, fundamental mode).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Eq. (2), Fig. S2b; Zenodo data; C-004
- **Would settle it:** Stress for each length from that length's own frequencies (with measured effective lengths), quoted as σ(l).
- **Summary:** The value needs a free negative intercept that the model lacks; every individual length gives less.

### B-02: Meaning as an average over lengths

**Claim (verbatim).** "the tensile stress obtained here is an average over all lengths, whereas the actual stress is larger for shorter strings and smaller for longer strings" (p. 3)

**Internal evidence.** Fig. S2b: at each of the six temperatures the dashed main-text value lies above all the points, for example 0.560 against a maximum of 0.498 GPa at 293 K and 0.814 against 0.752 GPa at 13 K. The 293 K per-length mean is 0.385 GPa.

**Literature.** None needed.

**Alternatives.** The supplement's answer, that single-mode estimates read low, is tested in B-07 and fails for the two lengths where it can be tested.

**Standard practice.** An average lies within the range of what is averaged.

**Strongest reading.** Stress is larger in shorter strings; 0.56 GPa is not an average of them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Would settle it:** A length-resolved table of σ with the mean computed from it.
- **Summary:** 0.56 GPa exceeds the stress of every length, including the shortest, so it is not their average.

### B-03: High-stress regime

**Check.** EIπ²/(Al²) = π²Eh²/(12 l²) = 0.0078 GPa at l = 20 µm with E = 188 GPa. This is far below even the lowest per-length stress of 0.31 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Summary:** Bending stiffness is two orders below the stress for any of the candidate stress values.

### B-04: Stress rises to 0.81 GPa

**Claim (verbatim).** "We observe a 45 % increase of the tensile stress from 0.56 GPa at room temperature to 0.81 GPa at 13 K." (p. 3, Fig. 3a; abstract: up to 0.81 GPa)

**Internal evidence.** Fig. 3a uses the same free-intercept fit as B-01. Fig. S2b at 13 K gives 0.752, 0.664, 0.633, 0.617, 0.602, 0.572 GPa (20 to 90 µm). The change from 293 to 13 K is 0.23 to 0.26 GPa for every length, matching the 0.254 GPa of Fig. 3a; the ratios are 1.51 to 1.85, not 1.45. Cooling raises the stress; that is solid.

**Literature.** Ref. 59 [C-004] supports length dependence.

**Alternatives.** An effective length about 4 % longer than nominal at 20 µm would bring that one length to 0.81 GPa; it was not measured, and the paper does not propose it. The stated lengths give at most 0.75 GPa. The rise σ(13 K)/σ(293 K) is a ratio of squared frequencies, so a length correction does not change it: no correction of this kind gives 45 %. Fit error bars (about 0.03 GPa) do not include this model choice.

**Standard practice.** P-13: the uncertainty should include the model choice, which moves σ by 0.06 to 0.25 GPa.

**Strongest reading.** Stress rises on cooling by about 0.25 GPa, to 0.57 to 0.75 GPa at the lowest cryostat temperature depending on length.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. S2b; Zenodo data
- **Would settle it:** σ(T) per length, with effective lengths measured.
- **Summary:** No length in the paper's data reaches 0.81 GPa; per-length rises are 51-85 %. The absolute increase of about 0.25 GPa holds.

### B-05: Most of the rise above 140 K

**Check.** (0.7655 − 0.5602)/(0.8144 − 0.5602) = 0.808; the 20 and 50 µm per-length values give 0.80, so the ratio does not depend on the fit choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. S2b
- **Summary:** Recomputed 81 % from Fig. 3a and about 80 % from per-length values.

### B-06: Cause of the stress rise

**Check.** Cooling raises the stress of every length by a similar amount while E shows no resolvable change. No ordinary alternative is evident; a cool-down and warm-up repeat would be a welcome, optional check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-b
- **Summary:** Differential contraction is the ordinary mechanism; E shows no resolvable change.

### B-07: Single-mode estimates and the step

**Claim (verbatim).** "the usage of only a single harmonic for the tensile stress determination is prone to error and underestimates the actual value, thus creating the apparent discontinuity from 50 µm to 70 µm." (S2)

**Internal evidence.** Fig. S2b at 293 K: 0.385 GPa at 50 µm (single mode) and 0.376 GPa at 70 µm (all modes), which is continuous; the one visible step is from 70 to 90 µm (0.376 to 0.309), both multi-mode. The other temperatures show no 50-70 step either. Using only n = 1 of the Fig. S2a data gives 0.361 GPa at 70 µm and 0.309 GPa at 90 µm, against multi-mode 0.376 and 0.309: 4 % low and equal. The n = 1 averages of Fig. 2b give 0.356 and 0.341 GPa.

**Literature.** Ref. 59 [C-004] fits many modes per length.

**Alternatives.** A bias in the single-mode values would need wrong h, ρ, E or l, which would bias the multi-mode values too.

**Standard practice.** A claimed bias should be shown on the lengths where both methods exist.

**Defence.** S2 calls these values rough estimates that likely underestimate. The 70 µm strings agree in direction, by 4 %, and a bias of that size could flatten the 50-70 µm part of the curve. It is not shown for shorter strings, and is far too small to lift them to 0.56 GPa. The stress conclusions are judged in B-01 and B-04, where the multi-mode values alone (0.376, 0.309 GPa) already disagree with 0.56, so this finding changes no conclusion by itself.

**Strongest reading.** Per-length stresses from one mode are reasonable estimates at the few-per-cent level; the gap to 0.56 GPa remains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S2, Fig. S2a-b; Zenodo data
- **Would settle it:** Higher modes for the shorter strings, or removal of the explanation.
- **Summary:** A single-mode underestimate is shown only as 0-4 % on the long strings; no clear 50-70 µm step is visible, and the gap to 0.56 GPa remains.

### B-08: Shorter strings, more stress

**Check.** The archived values fall monotonically with length at every temperature, as Ref. 59 [C-004] found for other materials.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2b; C-004
- **Summary:** Monotonic at all six temperatures and in line with Ref. 59.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
