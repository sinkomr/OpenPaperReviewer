# Group C: Switching current and current–phase relation

Re-read: Sec. II.B (pp. 3–5); Fig. 3 rendered at 250 dpi; Fig. 1(d) at 250 dpi for comparison; Figs. S6–S8; Della Rocca et al. [23] (C-005) for the asymmetric-SQUID method; Spanton et al. [18] (C-003).

### C-01: asymmetric SQUID fixes the reference phase

**Claim (verbatim).** "The switching current of the reference junction greatly exceeds that of the SQPC, making the SQUID strongly asymmetric and keeping the phase across the reference junction approximately fixed." (p. 3)

**Internal evidence.** The reference I_SW is 1.5 µA (Fig. 1(f)) to 2.35 µA (Fig. S9(c)). The SQPC modulation is at most about 15 nA (Fig. 3(c)), so the ratio is about 100–150. The loop inductance is not given (P-5, AH-1). The flux-to-phase conversion is not described: the x-axes of Figs. 3 and 5 are in units of π, with no stated period calibration.

**Literature.** Della Rocca et al. establish the method in the limit I_0 ≫ I_{τi}: the SQUID's switching current tracks "I0 + I{τi}(ϕ + π/2)". They note that the reference switches before reaching I_c (in their case at s_0 ≈ 0.87), and that their loop inductance (≈10 pH) is "negligible compared to the Josephson inductances" [C-005]. Premature switching shifts the phase of the reference junction at switching away from π/2. For a CPR this gives an offset in φ, not a change of shape, provided the reference junction's switching phase does not depend on flux. The paper reports no flux dependence of the switching statistics (SI S4).

**Alternatives.** A loop inductance L converts the SQPC current into an extra phase 2πLI/Φ_0. For I ≈ 15 nA this is about 0.05 rad per nH, so distortion is negligible unless L is tens of nH. With PtSiGe kinetic inductance unknown, this cannot be excluded on the paper's figures, but it is unlikely to be large.

**Standard practice.** State the loop inductance and the asymmetry ratio (AH-1). The asymmetry is shown; the inductance is optional at this signal level.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), Fig. 3(c), Fig. S9; C-005

### C-02: skewness and amplitude decrease with increasing V_G

**Check.** Fig. 3(b) shows the blue trace (third plateau) with a strongly forward-skewed shape and ≈15 nA amplitude, the purple trace at ≈10 nA, and the green trace at ≈4–5 nA, closer to sinusoidal. Fig. 3(a) shows the same trend across the gate range. The observation holds as written; no skewness metric is given, so "decrease" is visual.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: switching-current plateaus match conductance plateaus

**Claim (verbatim).** "To quantify the gate dependence of the supercurrent, we extract ∆I∗SW as half the peak-to-dip amplitude … Three distinct plateaus emerge, closely matching the conductance plateaus measured in the normal state." (p. 3)

**Internal evidence.** Read at 250 dpi, Fig. 3(c) shows ΔI*_SW plateaus at ≈4.7 nA (V_G ≈ −0.505 to −0.48 V), ≈9.8 nA (≈ −0.545 to −0.52 V) and ≈15 nA (≈ −0.6 to −0.58 V). The rise from zero is at about −0.47 V. Fig. 1(d) has conductance plateaus at 1 (−0.50 to −0.475 V), 2 (−0.545 to −0.51 V) and ≈3 × 2e²/h (−0.6 to −0.57 V), with onset at ≈ −0.46 V. The plateau positions agree to within about 10 mV. The step heights are nearly equal (≈5 nA per mode), as expected for modes of similar transmission. The steps are far larger than the trace noise in Fig. 3(c), although no uncertainty per point is given (P-3, P-21). The V_REF setting during the SQUID measurement is not stated; its cross-capacitance could shift V_G by a few mV. A second cooldown of device A (Fig. S6(c)) shows steps near 5, 10 and 15 nA. Device C (Fig. S8(c)) shows one clear plateau at ≈5 nA. Device B (Fig. S7(c)) does not show clear plateaus (see F-02).

**Literature.** Correlated quantization of supercurrent and conductance has been reported in other SQPCs ([68], [69]; records checked, texts not opened). It is not needed to establish the observation.

**Alternatives.** Gate-dependent Fabry–Pérot or resonant features would give peaks, not flat steps aligned with the conductance plateaus. A gradual change of the induced gap would give a smooth rise. Neither matches Fig. 3(c).

**Standard practice.** Point uncertainties, raw (unsubtracted) data (P-14) and the V_REF setting would complete the demonstration. They are optional given the size of the steps.

**Strongest reading.** In device A, the flux-modulation amplitude of the SQUID switching current rises in three steps of ≈5 nA whose gate positions match the three normal-state conductance plateaus, and this is reproduced in a second cooldown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Fig. 1(d); Fig. S6(c)

### C-04: supercurrent controlled by opening successive modes

**Claim (verbatim).** "Therefore, the stepwise evolution of ∆I∗SW demonstrates that the supercurrent is controlled by opening and closing successive modes in the SQPC." (p. 4)

**Internal evidence.** C-03 holds. Steps in supercurrent at the positions of the conductance steps are the standard signature that each opened mode adds a supercurrent contribution.

**Literature.** This is the standard SQPC picture (Beenakker and van Houten [2], not opened; the multichannel sum is stated in Bergeret et al. [C-001]: "the supercurrent is simply given by the sum of the contributions from the individual channels").

**Alternatives.** See C-03. None of the ordinary alternatives produces equal steps aligned with the conductance plateaus.

**Standard practice.** Met for this interpretation.

**Strongest reading.** As written, for device A.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), Fig. 1(d); C-001

### C-05: forward skewness characteristic of highly transmitting channels

**Claim (verbatim).** "At base temperature, the observed forward skewness of the CPR is characteristic of highly transmitting channels." (pp. 3–4)

**Internal evidence.** Fig. 3(b) shows clearly forward-skewed CPRs on the second and third plateaus, with maxima shifted well past φ = π/2 within each period. The short-junction fits reproduce the shape with τ ≈ 0.75–0.85 (Fig. 3(d)).

**Literature.** In the short-junction theory the CPR is sinusoidal for τ ≪ 1 and becomes skewed as τ → 1 (Bergeret et al. [C-001], Eq. 3 and Fig. 1; Spanton et al. use the same reading, "small critical currents and skewed CPRs indicating few-mode junctions with high transmissions" [C-003]).

**Alternatives.** (i) Loop inductance can skew a measured modulation; unlikely here (C-01). (ii) A finite junction length relative to the coherence length (AH-2) also skews the CPR, and a ballistic long junction is skewed at a given τ. That changes the τ inferred, but a skewed CPR still requires ballistic, fairly transparent channels. (iii) Thermal smearing and premature switching reduce skewness, so they cannot produce it. None of these overturns the qualitative reading.

**Standard practice.** Discuss the short-junction condition (AH-2). This matters for the numbers (C-09, C-11), not for this qualitative claim.

**Strongest reading.** As written, qualitatively. The numerical transmission depends on the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-001; C-003

### C-06: fits reproduce the mode occupation independently

**Claim (verbatim).** "The unconstrained three-mode fits reproduce the mode occupation inferred independently from normal-state conductance quantization (Fig. 3(d)). Specifically, one mode contributes significantly on the first conductance plateau, two on the second, and three on the third." (p. 5)

**Internal evidence.** Fig. 3(d) shows one mode with τ > 0 on the first plateau, two on the second and three on the third, with noisy values near the onsets. The fit has at most three modes ("We consider three modes across the full gate-voltage range", p. 3) and "a gate-independent scaling factor for the oscillation amplitude". With one global current scale, each mode at τ ≈ 0.8 contributes a fixed amplitude. A stepwise amplitude of ≈5, 10 and 15 nA (C-03) therefore forces the fit to use one, two and three modes regardless of the skewness. The mode count from the fit thus repeats the amplitude steps of C-03, which already match the conductance; it is not a second, independent test. Shape alone cannot count modes here: N modes of equal transmission give the same CPR shape as one mode, scaled N times. No fit uncertainties, residuals or correlations between τ_n and the scale factor are reported (P-26, P-27, P-29). The fitted scale factor itself is not given, although it must be about 0.5 to reconcile ≈5 nA steps with τ ≈ 0.8 and 18 nA (D-02).

**Literature.** The short-junction model is standard [C-001]; Spanton et al. fit N and τ from CPR shape and amplitude together and note the difficulty of "distinguishing between the effects of elevated temperature and lowered transmission" [C-003].

**Alternatives.** A fit in which mode number and transmission trade off (e.g. two modes of lower τ vs one of higher τ, with a free scale) could describe the same data. With the scale factor global, this trade-off is suppressed by assumption, not by the data. The three-mode cap also excludes any fourth mode by construction.

**Standard practice.** P-25, P-26 and P-28: show that the mode count follows from the CPR shape alone (e.g. fits with a free scale per gate voltage, or with four modes allowed), with uncertainties. This is needed for the word "independently".

**Strongest reading.** Within a three-mode short-junction model with one global amplitude scale, the fitted occupation (one, two, three modes) is consistent with the conductance plateaus. The agreement largely reflects the amplitude steps already shown in C-03; it is not an independent confirmation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3 fit description; Fig. 3(c,d); C-003
- **Would settle it:** fits in which the amplitude scale is free at each gate voltage (or a fourth mode is allowed), showing that the CPR shape alone selects one, two and three modes, with uncertainties on τ_n.

### C-07: "without constraining the number"

**Claim (verbatim).** "This agreement was obtained without constraining the number, ordering, or gate-voltage dependence of the fitted transmissions." (p. 5)

**Internal evidence.** The ordering and the gate dependence are indeed free: the τ_n are fitted independently at each V_G and sorted by magnitude afterwards. The number is capped: "We consider three modes across the full gate-voltage range" (p. 3), so the fit cannot return more than three modes. The amplitude per mode is also tied by the gate-independent scale factor (C-06).

**Strongest reading.** The ordering and gate dependence of τ_n are unconstrained. The number of active modes is free only between zero and three.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 ("We consider three modes across the full gate-voltage range"); p. 5
- **Would settle it:** a fit allowing four or more modes.

### C-08: transmission increases within each plateau

**Claim (verbatim).** "Within each plateau, the effective transmission of the corresponding modes increases as the plateau develops." (p. 5)

**Internal evidence.** In Fig. 3(d), τ_1 on the first plateau is ≈75–78 % (V_G ≈ −0.50 to −0.485 V) and reaches ≈80–85 % at −0.53 to −0.51 V, where the second mode opens. τ_2 on the second plateau rises from ≈70 % to ≈80 %. τ_3 scatters between ≈70 and 80 % on the third. The within-plateau changes are a few percentage points, comparable to the point-to-point scatter. No uncertainties are given (P-29). The large changes occur at the risers.

**Alternatives.** Drift or noise in a fit with no reported uncertainty could produce trends of a few percent. A gate-dependent gap (B-04) absorbed into a fixed scale would also change the fitted τ slightly.

**Strongest reading.** The fitted transmissions stay high (≈0.7–0.85) on each plateau, with at most a weak upward trend that is not shown to exceed the fit uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** τ_n with fit uncertainties across each plateau.

### C-09: strong gate tunability of τ near the first-plateau onset

**Claim (verbatim).** "In addition, we demonstrate strong gate tunability of the effective transmission near the onset of the first conductance plateau." (Abstract)

**Internal evidence.** In Fig. 3(d), τ_1 rises from 0 to ≈75–80 % between V_G ≈ −0.47 and −0.485 V, over about 15 mV. This coincides with the ΔI*_SW rise from 0 to ≈5 nA (Fig. 3(c)) and with the normal-state riser (Fig. 1(d)). In this region the signal is small (≤5 nA) compared with the 16–128-ramp averaging of switching events whose spread is σ ≈ 10 nA (Fig. S9(d)). With 16 ramps the statistical error per point is ≈2.5 nA, so the CPR shape, and hence τ, is least well determined exactly where the claim is made. No uncertainties are given. The model fixes the amplitude scale (and so Δ) independent of gate, yet the paper itself reports Δ* ≈ 55 µeV near pinch-off and 76 µeV deeper in (B-04, p. 3). A ≈30 % smaller gap near onset would reduce the amplitude per mode, and the fixed-scale fit would attribute that reduction to a lower τ. Part of the fitted τ_1 rise may therefore be the gap rather than the transmission.

**Literature.** Spanton et al. found gate-tuned skewness near the onset of supercurrent in a few-mode nanowire junction [C-003]. A rise of a mode's transmission from 0 to near 1 across a QPC riser is the textbook expectation, so the qualitative behaviour is plausible.

**Alternatives.** (i) The gap changes with gate (above). (ii) Premature switching and thermal smearing affect small currents more than large ones, which would mimic a lower τ. (iii) Finite junction length (AH-2) changes the relation between skewness and τ. The paper does not test any of these.

**Standard practice.** P-25, P-28, P-29, AH-2: give uncertainties, test the effect of a gate-dependent Δ, and show the raw CPRs across the onset.

**Strongest reading.** Within a short-junction, fixed-gap, three-mode model, the fitted effective τ_1 rises from 0 to ≈0.8 over ≈15 mV near pinch-off, as expected for a QPC riser. How much of the rise is transmission rather than gap or switching effects is not established, and the values have no uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,d); p. 3 (Δ* ≈ 55 µeV vs 76 µeV; fit with gate-independent scale); Fig. S9(d)
- **Would settle it:** CPR fits across the onset with a gate-dependent gap taken from MAR at the same gate voltages, and with fit uncertainties on τ_1.

### C-10: continuous tuning of individual channel transmissions

**Claim (verbatim).** "Quantitative analysis of the CPR reveals continuous tuning of individual channel effective transmissions." (Sec. III, p. 6)

**Internal evidence.** The continuous tuning shown in Fig. 3(d) is concentrated at the risers (C-09). Within plateaus the changes are at the level of the scatter (C-08). Assigning transmission to individual channels relies on the model choices discussed in C-06. "Quantitative" is not matched by any uncertainty.

**Alternatives.** As in C-06 and C-09.

**Strongest reading.** Within the adopted model, the effective transmission of each newly opened mode rises continuously from zero to ≈0.8 at its riser. Separate, quantitative control of each channel's transmission within the plateaus is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** τ_n with uncertainties from fits that do not fix the amplitude scale and gap, across risers and plateaus.

### C-11: fitted transmissions are lower bounds

**Claim (verbatim).** "However, since the CPR shape can be affected by mechanisms beyond the intrinsic channel transmission, including thermal occupation of excited ABSs, the extracted values should be regarded as lower bounds on the actual channel transmissions." (p. 5)

**Internal evidence.** The argument holds for mechanisms that reduce skewness: thermal occupation and premature switching. It does not hold for finite junction length. A finite-length ballistic junction is more skewed than a short one at the same τ, so a short-junction fit would overestimate τ. The paper does not compare L = 400–500 nm with the coherence length (AH-2). An estimate with ξ = ħv_F/Δ gives ξ ≈ 0.9 µm for v_F = 10⁵ m/s and Δ = 76 µeV; v_F in the channel is not given. Loop inductance (C-01) could also add apparent skewness.

**Strongest reading.** Against thermal and switching effects alone, the fitted τ are lower bounds. With finite-length effects not excluded, they are model-dependent effective values, not bounds.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; device lengths p. 2 and p. 5
- **Would settle it:** an estimate of ξ in the channel (from v_F at the relevant density) compared with L, or CPR fits with a finite-length model.

### C-12: extends earlier SNS studies

**Claim (verbatim).** "This extends previous studies of SNS junctions, in which gate control primarily modulated the number of occupied modes." (p. 5)

**Internal evidence.** Asserted without evidence or citation.

**Literature.** Spanton et al. [18], cited by the paper in the introduction, report that "the CPR varied with gate voltage" in a few-mode InAs nanowire junction, with a single highly transmitting mode near the onset, and fit transmissions from CPR shape [C-003]. Gate-tuned transmission in few-mode SNS junctions was therefore studied before. What the present paper adds is the comparison of fitted transmissions with plateau-resolved mode counts in a QPC.

**Strongest reading.** The paper extends earlier SQPC work by resolving transmission per mode alongside the conductance-plateau mode count. Earlier SNS work did not only modulate the mode number.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** a comparison with [18] and other CPR studies of few-mode junctions, stating what is new.

## Group C summary

- Verdicts: 5 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (E-07, E-14), C-03 (D-01, F-02, F-05), C-04, C-05 (F-05), C-06 (C-08)
- Registry changes made in this phase: none
