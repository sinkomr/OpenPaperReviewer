# Group C

### C-01: Slope method

**Check.** Eqs. (1) and (S2) are the standard finite-temperature scaling relations; α is the log-log slope of |∂ρ/∂V_G| at the crossing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard analysis, correctly written.

### C-02: Power-law range

**Claim (verbatim).** "The resulting slopes follow a power-law temperature dependence over a finite range, roughly between 30 and 300 mK" (SM p. 8)

**Internal evidence.** Fig. S2(c): points at about 40 to 60 mK lie below the fitted line, and above about 0.25 K they level off. Fig. S3(c): the same, with a power law from about 60 to 200 mK. Fig. 3(c) inset follows a line from 35 mK to about 0.5 K. The demonstrated window is therefore a factor of about 4 in T for two of the three examples, not the factor of 10 stated. Per-point fit ranges for the other values in Fig. 3 are not given.

**Literature.** Sondhi et al. [C-009] give the single-variable scaling form, and note that power laws should cover several decades while published ones spanned at most two, most fewer. A short window is therefore common in this field, and it limits what the value of α can decide.

**Alternatives.** The low-T departure may be saturation of the electron temperature or an anomalous metal (B-02); the high-T departure is expected outside the critical regime. With a short window, α depends on which points are included.

**Standard practice.** P-10, P-2: state the fit window for each point and show the change in α when it is varied.

**Strongest reading.** Power laws over roughly 60 to 250 mK, and up to 35 mK to 0.5 K for the V_FG = −0.71 V example.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S2(c), S3(c), 3(c) inset; p. 8; C-009
- **Would settle it:** A table of fit windows and α values, with α refit over shifted windows, and slopes for all 17 device-1 points.
- **Summary:** Two of the shown examples depart from the power law below about 60 mK and above about 0.25 K.

### C-03: Scaling collapse

**Check.** The collapses in Figs. S2(d), S3(d) and the Fig. 3(d) inset use only 60–220, 60–150 and 70–210 mK. Temperatures separate visibly on the upper branch of S2(d) and in the Fig. 3(d) inset. A collapse over a factor 2.5 to 3.7 in T is a weak test (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3(d), S2(d), S3(d)
- **Would settle it:** Collapse of all isotherms used in the fit, with a residual measure.
- **Summary:** Approximate collapse over a narrower window than the isotherms span.

### C-04: Uncertainties as fit errors

**Check.** This is a statement of what the error bars are, and Figs. S2(c) and S3(c) match it. It leaves out the choice of V_G,C and fit window, so the bars are lower limits (P-2); see Methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The statement is accurate as to what is quoted.

### C-05: Classical-percolation regime

**Check.** Device 1 has α = 0.74 to 0.75 with ρ_C ≈ 6.1 to 6.35 at V_TG = 0.45, 0 and −0.2 V (Fig. 3(a,b)). Device 2 at V_TG = 0 gives α = 0.66 ± 0.04 and ρ_C = 4.4 (Fig. S4(a,b)), about 2 error bars below 3/4. The value 3/4 assumes z = 1, as the text says. Marked not headline in the registry; the abstract's trend is judged in D-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3(a,b), S4(a,b)
- **Would settle it:** z from an independent finite-size or field-scaling measurement, and α on more devices.
- **Summary:** Holds in device 1; device 2 at the same gate voltage is lower.

### C-06: Decrease along the frame-gate family

**Claim (verbatim).** "As VTG is decreased, both α and ρC start to decrease, though the change is more pronounced for α" (p. 3)

**Internal evidence.** Fig. 3(a,b), from the vector markers: ρ_C = 6.06, 6.33, 6.24, 6.33, 6.15, 5.61 as V_TG goes from 0.45 to −1.5 V, lower only at the last point. α falls from 0.74 to 0.51 ± 0.07, mostly in the last three points; the end points differ by about 2.5 combined error bars. In device 2 (Fig. S4(a,b)) ρ_C falls from 4.4 to 3.65, while α is 0.66 ± 0.04 at 0 V and 0.74 ± 0.05 at −1.25 V, a difference of about 1.3 combined error bars.

**Literature.** No outside source bears on it.

**Alternatives.** Point-to-point scatter, fit-window choice and device disorder could produce the device 1 slope; the device 2 pair differs from it in sign.

**Standard practice.** P-8, P-9: two points in device 2 differing by 0.08 ± 0.065 neither confirm nor refute the trend.

**Strongest reading.** In device 1, α drops toward the most negative V_TG and ρ_C drops a little at the last point; device 2 confirms the direction for ρ_C only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3(a,b), S4(a,b)
- **Would settle it:** Frame-gate crossings at several V_TG between −0.8 and −1.8 V on both devices.
- **Summary:** Seen in device 1; device 2 confirms it for ρ_C, and its two α values are inconclusive.

### C-07: Approach to quantum percolation by frame gate

**Claim (verbatim).** "α approaches the numerically estimated quantum-percolation value α ≈ 0.43 [45, 46], suggesting a change in the effective critical behavior as the system approaches the triple point" (p. 3)

**Internal evidence.** The claim rests on one point, α = 0.51 ± 0.07 at V_TG = −1.5 V, about 1.1 error bars above 0.43. The corresponding device 2 point (−1.25 V) is 0.74.

**Literature.** Lee et al. [C-006] give ν = 2.4 ± 0.2 and z = 1 for a quantum-Hall percolation model (α ≈ 0.42); Dubi et al. [C-007] apply such a model in part to the SIT. A later calculation for non-interacting network models gives ν = 2.593 [C-010] (α = 0.39).

**Alternatives.** A smooth crossover, or a short fit window, gives intermediate α without any change of universality class.

**Standard practice.** P-12: the reference value belongs to a model with broken time-reversal symmetry, while these data are at zero field.

**Strongest reading.** α in device 1 is lower at the most negative V_TG than near zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a), S4(a); C-006; C-010
- **Would settle it:** Additional frame-gate points closer to the triple point, on both devices.
- **Summary:** One point, not repeated in device 2, carries the approach.

### C-08: Both parameters near the triple point

**Claim (verbatim).** "Around the triple point, both critical parameters approach theoretically significant values, with ρC ≈ ρQ and α close to the quantum-percolation estimate" (p. 3)

**Internal evidence.** Fig. 3(c,d): ρ_C = 1.07 at V_FG = −0.71 V, where α = 0.50 ± 0.04 (1.75 error bars above 0.43). α = 0.43 occurs at −0.69 and −0.65 V, where ρ_C = 0.68 and 0.56. Both quantities change monotonically: ρ_C from 2.25 to 0.38 and α from 0.63 to 0.09. A monotonic sweep from above to below a reference value must cross it.

**Literature.** The dirty-boson argument [C-002] is for a universal critical resistance; the reference α is from percolation models [C-006].

**Alternatives.** Coincidental crossing of two reference values at nearby but different gate voltages in a crossover regime.

**Standard practice.** P-7: a special point would show as a plateau, an extremum or a simultaneous match that is stable against the choice of trajectory.

**Strongest reading.** Along the top-gate family, ρ_C passes through ρ_Q near V_FG = −0.71 V, where α is 0.5; α is 0.43 slightly to the metallic side, where ρ_C is below ρ_Q.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c,d)
- **Would settle it:** Dense sampling of α and ρ_C around the triple point along both gate directions with window-dependent uncertainties.
- **Summary:** The two reference values are met at different gate voltages on monotonic curves.

### C-09: α = 0.50 ± 0.04

**Check.** The Fig. 3(c) inset follows the fitted line from about 35 mK to about 0.5 K. The bar is a fit error (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Data follow the quoted power law.

### C-10: Decrease toward the metal

**Check.** Fig. 3(c,d): α and ρ_C fall as V_FG rises, from (0.63, 2.25) to (0.09, 0.38); two α values at −0.5 V are not explained. Device 2 shows the same over three points (Fig. S4(c,d)). The fall from −0.80 to −0.71 V is at SIT settings and ρ_C changes by a factor of 6 overall, much more than the excitation effect of A-04. The SMT values themselves carry that caveat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The direction of both trends is seen in two devices.

### C-11: Loss of the crossing

**Check.** No data beyond V_FG = −0.35 V are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** ρ(V_TG) isotherms at V_FG > −0.35 V.
- **Summary:** Asserted without data.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: C-05 marked not headline
