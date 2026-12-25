# Group C: Unbiased thermal transport

### C-01: Initial Al-side temperature

**Claim (verbatim).** "Specifically, the Al-side rear temperature rose from an initial value of about 12.3 °C" (Results, p. 16)

**Internal evidence.** Fig. 4: both series start at 24 ± 1 °C. 12.3 is T_min of Eq. 1; the fitted curve at t=0 is 12.3+58.0/(1+e^{1.54}) = 22.5 °C.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Internal consistency (P-9).

**Strongest reading.** The run started near 24 °C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 17
- **Would settle it:** Correct the sentence.
- **Summary:** Fig. 4 shows a start near 24 °C; 12.3 is the fitted lower asymptote.

### C-02: Rear-side response differs between the two mountings

**Claim (verbatim).** "When the specimen was heated from the Si side and the rear-side temperature was monitored on the Al side, the rear-side response increased more rapidly and reached a higher temperature than in the opposite configuration." (Results, p. 16)

**Internal evidence.** At 210 s: 65.6 °C (Si-heated) against 50.7 °C (Al-heated), error bars about 1 K.

**Literature.** None needed.

**Alternatives.** The cause is judged in C-03; the observation concerns the recorded curves.

**Standard practice.** At least three trials per direction (p. 7).

**Strongest reading.** The two mountings gave different heating curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two recorded curves differ by about 15 K at 210 s.

### C-03: Apparent diffusivity 15% lower Al to Si

**Claim (verbatim).** "the apparent thermal diffusivity for heat flow from Al to Si is about 15% lower than that for heat flow from Si to Al" (Results, p. 17)

**Internal evidence.** 77.0/90.1 = 0.855 is arithmetic. A free refit of points read from Fig. 4 gives τ = 77.5 and 92 s, so the fit is reproducible; its meaning is the problem. For Si, κ ≈ 101 W/(m K) at 7e18 cm⁻³ [C-002], with density 2329 kg/m³ and c_p 705 J/(kg K) (recalled), gives α ≈ 6e-5 m²/s, so L²/α = (4.6e-4 m)²/6e-5 = 3.5 ms and a flash half-rise 0.139 L²/α ≈ 0.5 ms (method of [C-001]; the coefficient is recalled). The fitted τ is over 10^4 times longer. It is set by heater, plate heat capacity and interface resistances, so τ ∝ L²/D does not hold. τ is also a midpoint between fitted asymptotes (12.3 and 70.3 °C), one below ambient, not a half-rise from ambient; time to reach 40 °C is 71 s against 120 s. The ΔT fits of the same runs give 62.4/87.1 = 0.72, so the ratio depends on which time constant is chosen.

**Literature.** Parker's method derives diffusivity from the rear-face curve of an insulated specimen after a short pulse [C-001]; none of those conditions applies here.

**Alternatives.** Different contact resistance after flipping; different heater-plate coupling (the hot-plate temperature, rear T plus ΔT, is 101 °C against 89 °C at 210 s); different losses. Nothing in the paper excludes them.

**Standard practice.** Needs a transient model including plates and contacts, or a flash or thermoreflectance measurement (P-13).

**Strongest reading.** Under this clamping, the assembly heated faster in one mounting.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 5, p. 8-9; C-001; C-002
- **Would settle it:** Repeat with a symmetric reference die of the same size and contacts in both orientations, or measure by flash or thermoreflectance.
- **Summary:** τ of about 80 s reflects plates and contacts, not diffusion in a die whose diffusion time is milliseconds.

### C-04: Larger temperature drop Al to Si

**Check.** Fig. 5: 38.7 against 35.3 °C at 210 s, with error bars of about 1-2 K at those times. This is a statement about the plate readings only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plate-to-plate ΔT was larger in that mounting.

### C-05: Apparent conductivity 15% lower Al to Si

**Claim (verbatim).** "the apparent steady-state thermal conductivity for the Al-to-Si direction was estimated from Equation 4 to be approximately 36.3/42.6≈0.85 times that for the Si-to-Al direction" (Results, p. 18)

**Internal evidence.** The ratio is arithmetic (0.852) but Eq. 4 needs equal Q. Q is not measured. The cold plate rose to different levels: from Fig. 4 fits, 70.3-24.2 = 46.1 K (Si-heated) and 60.3-24.2 = 36.1 K (Al-heated). If cold-plate losses are linear and equal in both mountings, Q differs by 1.28 and the conductance ratio becomes (36.1/42.6)/(46.1/36.3) = 0.67, not 0.85. That assumption is mine, so 0.67 is an indication, not a result. Separately, R_die = L/(κA) = 4.6e-4/(101 × 22.8e-6) = 0.20 K/W [C-002], so 40 K across the die would need about 200 W; unless the heater delivered that, ΔT is almost all contact resistance (dry, tweezer-clamped, p. 7). Fig. S2 gives 19.5 and 15.5 K for a hotter run, under half of Fig. 5, so plate ΔT is not reproducible between campaigns at the level of the effect.

**Literature.** Rectification is detected as a small change on a large background and needs a method built for that [C-003].

**Alternatives.** Contact resistance changing on flip and remount; unequal heater input; unequal losses. The paper names contacts (p. 19) but tests none.

**Standard practice.** A heat-flux meter or measured heater power and losses, and a symmetric control (P-4, P-15).

**Strongest reading.** The assembly ΔT differed between mountings.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, S2, p. 7, 19; C-002
- **Would settle it:** Measure Q with flux meters in both directions and repeat with a symmetric reference specimen.
- **Summary:** Heat flow is never measured and the data suggest it differed; plate ΔT is dominated by contacts.

### C-06: Heating conditions unchanged on flipping

**Claim (verbatim).** "Because the specimen geometry and applied heating conditions were unchanged when the specimen was flipped" (Results, p. 18)

**Internal evidence.** A constant electrical power is stated (p. 8) but not given. Hot-plate temperature, reconstructed as rear T plus ΔT (Figs. 4, 5), is 73 against 64 °C at 90 s and 101 against 89 °C at 210 s. A lower conductance specimen path should make the hot plate run hotter, yet the mounting with the larger ΔT ran colder. The reconstruction assumes Figs. 4 and 5 come from the same runs, as p. 9 says.

**Literature.** None.

**Alternatives.** Unequal contact of the heater or plates after remounting; different losses.

**Standard practice.** Log heater voltage and current and give them (P-5).

**Strongest reading.** The nominal heater setting was unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, p. 8-9
- **Would settle it:** Report heater power and hot-plate temperature for every trial.
- **Summary:** Constant heater power is stated but the plate temperatures show the thermal conditions were not the same.

### C-07: Slower approach to steady state

**Claim (verbatim).** "This difference indicated that the system approached steady state more slowly when heat flowed from Al toward Si, another indication of lower thermal conductivity in this direction." (Results, p. 18-19)

**Internal evidence.** t0 = 87.1 and 62.4 s. The slower approach is in the fits; the Si-heated data stop at 210 s, about 3.4 t0. In Fig. S2 the order is reversed: read from the figure, Al to Si reaches 90% of its plateau at about 165 s and Si to Al at about 205 s, while the ΔT order is unchanged. A lumped time constant is heat capacity times resistance of plates, contacts and losses.

**Literature.** None.

**Alternatives.** Same as C-05.

**Standard practice.** Not an independent line (P-11): same runs.

**Strongest reading.** The fitted assembly time constant was longer in one mounting.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5 and S2
- **Would settle it:** As C-05.
- **Summary:** The time constant belongs to the whole assembly and is not independent evidence.

### C-08: Reproducible steady-state response

**Claim (verbatim).** "The error bars, taken as the standard deviations from repeated trials, remained relatively small over the entire time range, confirming that the steady-state temperature response was reproducible." (Results, p. 19)

**Internal evidence.** Error bars of 1-2 K support repeatability within a series. Fig. S2 (hotter range) gives 19.5 and 15.5 °C against 42.6 and 36.3 °C in Fig. 5: a factor of 2.2-2.3 in the opposite direction to what a higher hot-side temperature alone would give. The paper does not mention it. Also the number of specimens is not stated.

**Literature.** None.

**Alternatives.** Different specimen, clamp or heater setting; none is stated.

**Standard practice.** State specimens, trials and conditions per series (P-7).

**Strongest reading.** Repeatable within one series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5 and S2, p. 20, 32
- **Would settle it:** Explain the two series and report between-mounting scatter over several specimens.
- **Summary:** Within-series scatter is small; between Fig. 5 and Fig. S2 the ΔT differs by more than a factor of two.

### C-09: Higher-temperature runs show a similar reduction

**Check.** Plateaus 19.5 and 15.5 °C give 0.79. The sentence reports an apparent reduction of the same sign; its cause and the absolute disagreement with Fig. 5 are judged in C-05 and C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S2 does show a larger ΔT for Al to Si, ratio about 0.8.

### C-10: Contacts may contribute

**Claim (verbatim).** "Therefore, the observed ~15% directional asymmetry in apparent thermal conductivity and diffusivity may reflect contributions from both the intrinsic thermal response of the heterostructure and the external thermal contacts." (Results, p. 19)

**Internal evidence.** The caveat is correct about contacts. It presumes an intrinsic part that no measurement isolates.

**Literature.** None.

**Alternatives.** The whole asymmetry may be contacts.

**Standard practice.** A reversal of heat flow without disturbing the interfaces, which p. 19 itself proposes.

**Strongest reading.** Contacts can contribute to the asymmetry, possibly all of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 19
- **Would settle it:** Reverse the heat flow without remounting.
- **Summary:** Contacts may well contribute, but no intrinsic contribution has been shown.

### C-11: Agreement of D and κ reductions

**Claim (verbatim).** "The comparable ~15% directional differences in apparent thermal diffusivity and thermal conductivity are consistent with the relationship" (Results, p. 19)

**Internal evidence.** Both come from the same heating runs (p. 9). κ=Dρc is an identity of a material; here neither number is a material property (C-03, C-05), and the alternative time constant gives 0.72, not 0.85.

**Literature.** None.

**Alternatives.** A common cause (contacts) moves both.

**Standard practice.** Independent measurements (P-11).

**Strongest reading.** Both apparent ratios came out near 0.85.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, 19
- **Would settle it:** Independent measurement of D and κ.
- **Summary:** Two numbers from the same contact-limited runs are not a consistency check.

### C-12: Partial thermal rectification of the heterostructure

**Claim (verbatim).** "Without electrical bias, the heterostructure exhibited partial thermal rectification" (Abstract, p. 2; Conclusions, p. 25)

**Internal evidence.** The evidence is C-03 and C-05, neither of which stands. The paper states that contacts may contribute (p. 19), but the conclusions (p. 25) say the measurements 'demonstrated clear thermal rectification', so the limitation is not carried through.

**Literature.** Rectification values of 1.21 to 1.43 in cited macroscopic devices [C-009, C-010] come from specifically designed asymmetric bodies; a 3 µm Al and 300 nm Mo film on 0.46 mm Si adds very little resistance that could depend on direction. Estimate: film resistance (Al κ of 237, recalled) 3e-6/(237 × 22.8e-6) ≈ 6e-4 K/W and a metal-Si boundary at G ~ 1e8 W/(m² K) (typical, recalled) 1/(1e8 × 22.8e-6) ≈ 4e-4 K/W, against 0.2 K/W for the die.

**Alternatives.** Remounted contact resistance; unequal heater input; unequal losses. None excluded.

**Standard practice.** Symmetric control, measured heat flux, reversal without remounting (P-4, P-15).

**Strongest reading.** The assembly behaved differently in the two mountings.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5, p. 7, 19, 25; C-002
- **Would settle it:** A symmetric control die in the same apparatus showing no asymmetry, and the asymmetry surviving reversal without remounting with measured Q.
- **Summary:** No measurement separates the specimen from its remounted contacts.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-12
- Registry changes made in this phase: none
