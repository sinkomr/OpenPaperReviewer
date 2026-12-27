# Group D: High fields, magnetization and phase diagram

### D-01: site origin of the two lines at 26 T

**Check.** Fig. 6b shows two lines from 30 K to 1.6 K whose separation grows from about 1.7 to 2.5 MHz on cooling, as expected for inequivalent sites whose shifts follow the magnetization. No line splits or appears.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two lines persist to 30 K, far above any ordering.

### D-02: gap against field

**Check.** The Fig. 7b inset gives 7.1–9.5 K from 8 to 18 T and a rise to 28 K at 26 T; refits from marker positions here agree (8.4 K at 15.5 T, 10.0 K at 18 T, 28 K at 26 T). It is a statement about fit parameters (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted activation parameters behave as stated.

### D-03: saturation from 20 to 26 T

**Claim (verbatim).** "∆f reaches a constant value with field from 20 T to 26 T, indicating the fully polarized (FP) state." (Sec. VI)

**Internal evidence.** The normalized points are 0.91, 0.95, 0.98 and 1.01 at 20, 22, 24 and 26 T: a steady rise of about 10 %, with bars of ±0.04.

**Literature.** Co2+ compounds have a sizeable Van Vleck susceptibility that adds a linear term above saturation and must be subtracted [C-003]. The paper does not mention it.

**Alternatives.** The rise may be Van Vleck response, incomplete saturation of some powder orientations, or both.

**Standard practice.** Fit and remove the linear term, then define saturation (P-16).

**Strongest reading.** Δf approaches saturation above about 20 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; C-003
- **Would settle it:** magnetization to higher field with the linear term fitted.
- **Summary:** Δf still rises by about 10 % between 20 and 26 T.

### D-04: three slope changes

**Claim (verbatim).** "The field derivative of the low-temperature Knight shift Kn reveals changes in slope at approximately 10 T, 15.5 T, and 18 T." (Abstract)

**Internal evidence.** Fig. 8 plots the derivative of Δf = f − γH, not of Kn; the two differ by the factor 1/H inside the derivative. The curve is the derivative of an unspecified smooth interpolation through points 2–2.5 T apart, and Sec. VI calls it "only as a guide to the eye". A fit made here of one logistic step (four parameters, a single inflection at 11.8 T) to the 15 plotted points with the plotted ±0.04 bars gives χ² = 3.6 for 11 degrees of freedom, no point more than 1.3 bars away. The minimum at 15.5 T and the second maximum at 18 T are therefore not required by the data. The points themselves do show a change: the point-to-point slope of the normalized Δf falls to about 0.033 per T at 15.5–18 T and rises to about 0.076 per T at 18–20 T, as high as anywhere. With ±0.04 bars each such slope is uncertain by about 0.03 per T, so the step is suggestive, not established. The bars are not defined; χ² this far below 11 suggests they may be generous, and much smaller true errors would change this result.

**Literature.** None cited.

**Defence.** Sec. VI calls the curve a guide to the eye and the fields qualitative, and the raw points show the flattening and the step. The abstract states the features without that caveat and builds a transition on the 18 T one.

**Alternatives.** Interpolation wiggle between sparse points; powder averaging.

**Standard practice.** Dense field points or a direct magnetization measurement, and a derivative shown to be robust to the interpolation (P-6, P-12, P-4).

**Strongest reading.** Δf(H) is S-shaped with its steepest broad rise near 8–13 T; a flattening at 13.5–18 T and a step at 18–20 T are possible within the error bars.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Sec. VI
- **Would settle it:** pulsed-field magnetization of the powder, or Δf every 0.5 T from 13 to 20 T.
- **Summary:** A featureless step fits the points within their bars; only the broad maximum of the slope is established.

### D-05: the features as 1/3 and 2/3 of saturation

**Claim (verbatim).** "The first two features correspond to bulk magnetizations of 1/3 and 2/3 of the fully saturated moment, respectively" (Abstract)

**Internal evidence.** The points give Δf/Δf(26 T) = 0.38 ± 0.04 at 10 T and 0.68 ± 0.04 at 15.5 T. Any curve rising from 0 to 1 passes through 1/3 and 2/3, so the crossings of the dashed lines carry no information by themselves. The 15.5 T feature is not established (D-04). The normalization takes 26 T as saturation and applies no Van Vleck correction: if all of the 22–26 T slope were Van Vleck, the 2/3 crossing would move from about 15.4 T to about 14 T (estimate made here).

**Literature.** A plateau study of a Co triangular magnet determines Ms after removing the Van Vleck term [C-003].

**Alternatives.** Coincidence of a smooth curve with simple fractions.

**Standard practice.** Corrected saturation moment in μB and flat regions at the fractions (P-16).

**Strongest reading.** At 1.6 K, Δf is about 0.38 of its 26 T value at 10 T and about 0.68 at 15.5 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-003
- **Would settle it:** calibrated magnetization with the Van Vleck term removed.
- **Summary:** The values are roughly reached, but they mark no established feature and depend on the normalization.

### D-06: 1/3 and 2/3 magnetization plateaus

**Claim (verbatim).** "Furthermore, the magnetization inferred from the Knight shift reveals plateaus at approximately 1/3 and 2/3 of the saturated moment, which are consistent with the gapped excitations observed in the corresponding field regions." (Sec. I)

**Internal evidence.** A plateau is a range where M barely changes, so dM/dH drops towards zero. In Fig. 8, dM/dH has its largest value of the whole curve at about 10 T, where M is near 1/3. Near 2/3 it has a shallow minimum at about 63 % of that maximum (0.095 against 0.152), and the data do not require even that (D-04). Across 6–13.5 T, which Fig. 9 labels as the 1/3-plateau phase (AFM2), Δf rises from 0.14 to 0.60. Sec. VI calls the plateaus something that "needs to be verified by high-field magnetization measurements", yet also says the features "strongly suggest" them, and the introduction says they are revealed. It reads the 10 T maximum, "where a pronounced peak in dM/dH is also observed", as "indicating a field-induced stabilization of a fractional magnetization state" (Sec. VI); a peak of dM/dH is where M changes fastest.

**Literature.** A 1/3 plateau is expected theoretically for triangular antiferromagnets [C-005] and is observed as a finite flat range in Ba3CoSb2O9 [C-003]. Neither supports reading a maximum of dM/dH as a plateau.

**Defence.** The abstract and summary speak of features at the two fractions, not plateaus, and Sec. VI asks for high-field magnetization. That caveat concerns confirmation; it does not answer that the curve shown has its maximum where the 1/3 plateau is claimed, and the introduction states the plateaus outright. The contradiction applies to 1/3. For 2/3 the drawn curve has a shallow minimum that the points do not require (D-04), so that part is unsupported.

**Alternatives.** Powder averaging and thermal smearing can wash a real plateau out; then these data cannot show it.

**Standard practice.** Low-temperature magnetization with a minimum in dM/dH (P-16, P-7).

**Strongest reading.** M(H) is S-shaped. Plateaus are not excluded at lower temperature or in single crystals, and are not seen here.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 8; paper: Fig. 9; C-003
- **Would settle it:** magnetization of a single crystal below 0.5 K.
- **Summary:** At the claimed 1/3 plateau the paper's own dM/dH is at its maximum.

### D-07: transition to the polarized state at 18 T

**Claim (verbatim).** "the last one marks a quantum phase transition from the second ordered phase to the fully polarized state." (Abstract)

**Internal evidence.** The support is the derivative maximum at 18 T, not required by the data (D-04), and the upturn of the activation parameter above 18 T (D-02). No ordering temperature is given above 15.5 T, no low-temperature spectra show order at 18 T (Fig. 6a shows one line), and the gap does not close: it is about 9.5 K at 18 T. A straight line through the 20–26 T gaps (about 2.4 K/T) reaches zero near 15 T (estimate made here). Sec. V B says only that the transition is "suggested" and that the fields "are not determined".

**Alternatives.** A crossover into a polarized regime, smeared over powder orientations.

**Standard practice.** Order parameter followed to zero, or a critical signature in field (P-5).

**Strongest reading.** There is order-like behaviour at 15.5 T and a polarized regime by 20–26 T, so a boundary lies between; it is not located at 18 T and its nature is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, 7b, 8, 9; paper: Sec. V B
- **Would settle it:** 1/T1 and spectra below 0.5 K at 16–20 T in 0.5 T steps.
- **Summary:** A polarized regime exists at high field, but no transition is located at 18 T.

### D-08: phase diagram consistent with fluctuations

**Claim (verbatim).** "Notably, the phase diagram is fully consistent with the evolution of low-energy spin fluctuations: the 1/T1 T exhibits the strongest high-temperature spin fluctuations at about 11.5 T, consistent with the largest TN revealed by the NMR line splitting." (Sec. VI)

**Internal evidence.** 1/T1T does peak near 11.5 T (Figs. 7a, 9). The largest TN from line splitting in Fig. 9 is 4.0 K at 15.5 T, against 3.0 K at 11.5 T. The 1/T1 arrows of Fig. 5 put TN at 11.5 T (2.35 K) below those at 8, 13.5 and 15.5 T.

**Defence.** The TN values from 1/T1 in Fig. 9 are largest at 10–11.5 T (3.1 K), Sec. IV B says the dome is "not well established by our data", and neither the abstract nor the summary uses this comparison. The correction is to the sentence; no conclusion changes.

**Strongest reading.** Fluctuations are strongest near 11.5 T, where the 1/T1-based TN is also largest; the splitting-based TN is largest at 15.5 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5 and 9; paper: Sec. IV B
- **Would settle it:** one consistent set of TN values.
- **Summary:** The largest splitting TN is at 15.5 T, not 11.5 T.

### D-09: rarity of the 2/3 plateau

**Claim (verbatim).** "The 2/3 plateau is rarely observed in single-layer TLAFMs." (Sec. I)

**Internal evidence.** Citation only.

**Literature.** Ref. 15 reports a YbMgGaO4 magnetization anomaly and no survey of 2/3 plateaus [C-006]. Ref. 42 finds a 1/2 plateau in a multiple-spin exchange model [C-007]; its authors are also mis-cited.

**Alternatives.** The statement may well be true.

**Strongest reading.** Not shown by the sources given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** a review or survey of triangular-lattice magnetization data.
- **Summary:** Neither cited work addresses how often a 2/3 plateau occurs.

### D-10: plateaus of Rb2Co2(SeO3)3

**Claim (verbatim).** "This compound shows field-induced 1/3, 1/2, 2/3 and 5/6 plateau phases when the field is applied along the crystalline c axis39,43 ." (Sec. VI)

**Internal evidence.** Citation only.

**Literature.** Ref. 39 is an NMR study of Na2BaCo(PO4)2 [C-004]. The preprint matching ref. 43 reports these plateaus in K2Co2(SeO3)3, the potassium compound [C-008]. Neither mentions Rb2Co2(SeO3)3. Ref. 30 may be the intended source; it was not read [C-015].

**Strongest reading.** Such plateaus are reported in the K analogue.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-008
- **Would settle it:** a citation that reports these plateaus in the Rb compound.
- **Summary:** The cited works concern other compounds.

### D-11: no spin-gapped dimer ground state

**Check.** A 1/T1 maximum and line broadening near 2 K at 0.5 T (B-04) and a finite low-temperature Kn (about 0.6 %, which includes any orbital shift) are not what a spin-gapped singlet state gives. Zero field itself was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Static moments appear at 0.5 T, so there is no large singlet gap.

### D-12: a platform for field-induced physics

**Check.** The data show ordering-related anomalies and a large field evolution up to near saturation in an accessible field range, which is enough for the modest statement that the compound can be used to study such physics. The specific phases and transitions are judged separately.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The compound shows field-tunable magnetic behaviour within reach of experiment.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
